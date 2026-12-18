"""Execute conventional V software against external fixed answers. No Q engine. HL3."""

import ast
from datetime import datetime, timezone
from fractions import Fraction
import hashlib
import json
import math
from pathlib import Path
import sys
import time

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent))
from comparador_temporal_v import ReferenciaPeriodica
from ejecucion_v import ejecutar
from latch_v import LatchV
from v2_compuesta import crear_circuito as crear_v2
from v3_diferida import CircuitoV3Diferido, crear_circuito as crear_v3
from v_relacional import V2Relacional, V3Relacional


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def classical_decoder(path):
    """Load only the existing pure classical function, not its Q module/imports."""
    tree = ast.parse(path.read_text(encoding='utf-8-sig'))
    functions = [node for node in tree.body if isinstance(node, ast.FunctionDef)
                 and node.name == 'factors_from_readout']
    if len(functions) != 1:
        raise ValueError('No se encuentra un unico posprocesador clasico instalado')
    module = ast.Module(body=functions, type_ignores=[])
    namespace = {'Fraction': Fraction, 'math': math}
    exec(compile(module, str(path), 'exec'), namespace)
    return namespace['factors_from_readout']


def run_case(kind, entry):
    # Only operational input is supplied. Expected answers stay in the caller.
    operational = json.loads(json.dumps(entry))
    circuit = crear_v2(operational) if kind == 'V2' else crear_v3(operational)
    latch = LatchV(circuit)
    machine = (V2Relacional(operational['n'], operational['a'], realizacion=latch)
               if kind == 'V2' else V3Relacional(operational['protocolo'], realizacion=latch))
    result = ejecutar(machine)
    if result['status'] == 'MEDIDO' and kind == 'V2':
        result['valor_control'] = machine.valor_control()
    return result


def no_q_engine():
    forbidden = ('qiskit', 'numpy', 'scipy', 'q2_v2', 'q3')
    if any(name.split('.')[0] in forbidden for name in sys.modules):
        raise AssertionError('Se ha cargado un motor Q o un modulo de simulacion')


def main():
    no_q_engine()
    path = ROOT/'data_tareas_conocidas_v.json'
    data = json.loads(path.read_text(encoding='utf-8'))
    if data['capturas_por_caso'] != 1:
        raise ValueError('Este ensayo fija exactamente una captura por caso')
    reference = ROOT.parents[2]/'DEMUESTRA/comparacion/q2_v2.py'
    decoder = classical_decoder(reference)
    v2, v3, scaling = [], [], []
    for case in data['V2']:
        output = run_case('V2', case['entrada'])
        task, post_seconds = None, None
        if output['status'] == 'MEDIDO':
            n, a = case['entrada']['n'], case['entrada']['a']
            start = time.perf_counter()
            task = decoder(n, a, output['valor_control'], 1 << (2*n.bit_length()))
            post_seconds = time.perf_counter()-start
        success = task is not None and task['factors'] == case['factores_esperados']
        row = {'id': case['id'], 'entrada': case['entrada'], 'ejecucion_V': output,
               'factores_de_referencia': case['factores_esperados'], 'resultado_clasico': task,
               'coincide_tarea': success, 'segundos_posprocesado_clasico': post_seconds}
        v2.append(row)
        print('V2', case['id'], output['status'], 'lectura', output.get('valor_control'),
              'factores', task, 'coincide', success, flush=True)
    for case in data['V3']:
        output = run_case('V3', case['entrada'])
        admitted = case['salidas_admitidas_q0_lsb']
        success = output['status'] == 'MEDIDO' and output['bits_q0_lsb'] in admitted
        v3.append({'id': case['id'], 'entrada': case['entrada'], 'ejecucion_V': output,
                   'salidas_de_referencia': admitted, 'referencia': case['referencia'],
                   'tipo_criterio': 'SALIDA_UNICA' if len(admitted) == 1 else 'PERTENENCIA_A_SALIDAS_ADMITIDAS',
                   'coincide_resultado': success})
        print('V3', case['id'], output['status'], output.get('bits_q0_lsb'), 'coincide', success, flush=True)
    for n in data['escalado_V3']:
        gates = [gate for i in range(n) for gate in
                 ({'name': 'h', 'qubits': [i]}, {'name': 'h', 'qubits': [i]})]
        spec = {'qubits': n, 'preparation': 'zero', 'bit_order': 'q0_lsb', 'gates': gates}
        refs = {i: ReferenciaPeriodica(math.tau*(i+1), 0) for i in range(n)}
        circuit = CircuitoV3Diferido(referencias=refs)
        output = ejecutar(V3Relacional(spec, realizacion=LatchV(circuit)))
        success = output['status'] == 'MEDIDO' and output['bits_q0_lsb'] == [0]*n
        audit = output.get('realizacion', {}).get('circuito', {})
        scaling.append({'unidades': n, 'puertas': len(gates), 'ejecucion_V': output,
                        'salida_cero_verificada': success,
                        'pares_locales_guardados': len(audit.get('senales_capturadas', []))})
        print('Escalado V3', n, 'unidades;', len(gates), 'puertas; coincide', success, flush=True)
    no_q_engine()
    files = [Path(__file__), *(ROOT.parent/name for name in
             ('v2_compuesta.py', 'vf.py', 'fourier_captura_v.py', 'v3_diferida.py',
              'circuito_senales_v.py', 'comparador_temporal_v.py', 'operaciones_senales.py',
              'propagacion_conocidos.py', 'latch_v.py', 'v_relacional.py', 'ejecucion_v.py', 'protocolo_q3.py'))]
    report = {
        'tipo': 'EJECUCION_DIRECTA_V_TAREAS_CONOCIDAS', 'fecha_utc': datetime.now(timezone.utc).isoformat(),
        'V2': v2, 'V3': v3, 'escalado_V3': scaling,
        'resumen': {'casos_V2': len(v2), 'V2_tarea_resuelta': sum(row['coincide_tarea'] for row in v2),
                    'casos_V3': len(v3), 'V3_resultados_coincidentes': sum(row['coincide_resultado'] for row in v3),
                    'escalas_V3': len(scaling), 'escalas_correctas': sum(row['salida_cero_verificada'] for row in scaling)},
        'orden': {
            'V2': 'El plan instalado contiene 2*b*b+6*b puertas, b=bit_length(N). Esta cuenta cuadratica no acredita por si sola exito ni orden total de factorizacion.',
            'V3_familia_HH': 'Dos H por unidad, dos canales por unidad, recorrido de puertas, fuentes y nodos. O(n) tiempo y memoria con aritmetica de precision fija, solo para esta familia.',
            'comparacion_orden_Q_V': 'No acreditada para tareas generales. No hay medidas de hardware Q. No se deduce orden asintotico de cocientes de pocos tiempos ni de la simulacion de Q.'},
        'politica': 'Una captura por caso predeclarado; no seleccionar instantes ni repetir hasta acertar; ninguna respuesta de referencia se pasa a la maquina.',
        'motor_Q_ejecutado': False, 'simulacion_Q_ejecutada': False,
        'ejecucion': 'Software convencional V instalado, con un disparo exterior t=t0. No se usa hardware Q.',
        'referencias': 'Identidades de puertas y factores declarados en datos externos; no se presentan como mediciones de una Q fisica.',
        'posprocesador_clasico': {'archivo': 'DEMUESTRA/comparacion/q2_v2.py', 'sha256': sha(reference),
                                 'metodo': 'Solo se carga por AST la funcion clasica factors_from_readout; no se importa ni ejecuta su modulo Q.'},
        'codigo_sha256': {p.name: sha(p) for p in files},
        'evidencias_sha256': {p.name: sha(p) for p in (path, ROOT/'data_v2_compuesta.json', ROOT/'data_v3_lectura.json')}
    }
    target = ROOT/'resultados_tareas_conocidas_v.json'
    target.write_text(json.dumps(report, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
    print('Balance:', json.dumps(report['resumen']), flush=True)
    # Scientific disagreement is recorded, not turned into a tool crash.
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
