"""Audit the bounded work of the installed V1, not a Q simulation or benchmark. HL3."""

import ast
import hashlib
import json
from pathlib import Path
import sys

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent))
from pruebas_v import EntradaOraculo
from v1 import V1


def main():
    result_path = ROOT/'resultados_v1.json'
    results = json.loads(result_path.read_text(encoding='utf-8'))
    if results.get('circuito') != 'circuito_senales_v:crear_circuito':
        raise ValueError('Esta cota se refiere al circuito de senales instalado, no a otro plugin')
    data = ROOT/'data_v1.json'
    if results['datos_sha256'] != hashlib.sha256(data.read_bytes()).hexdigest():
        raise ValueError('Las entradas han cambiado desde la ejecucion')
    for name, digest in results['codigo_sha256'].items():
        path = ROOT/name if name == 'pruebas_v.py' else ROOT.parent/name
        if hashlib.sha256(path.read_bytes()).hexdigest() != digest:
            raise ValueError('El codigo ha cambiado desde la ejecucion: ' + name)
    records = []
    for case in results['casos']:
        output = case['ejecucion_v']
        if output['status'] != 'MEDIDO':
            raise ValueError('Falta una ejecucion completa: ' + case['id'])
        # Inspect declared wiring, never unknown values from a prepared circuit.
        machine = V1()
        machine.execute(EntradaOraculo(case['entrada']['tabla']))
        plan = machine.preparacion()
        gates = plan.operaciones
        audit = output['realizacion']['circuito']
        if (plan.unidades != 2 or not 3 <= len(gates) <= 5
                or sum(op[0] == 'h' for op in gates) != 3
                or any(op[0] not in ('h', 'not', 'cnot') for op in gates)):
            raise ValueError('El circuito ya no corresponde al V1 analizado')
        if (len(audit['senales_capturadas']) != 2
                or audit['nodos_relacion_resueltos'] != 3
                or audit['tabla_amplitudes_conjuntas']
                or audit['relaciones_finales']):
            raise ValueError('Los recursos registrados no corresponden al analisis')
        records.append({'caso': case['id'], 'unidades': plan.unidades,
                        'puertas': len(gates), 'puertas_H': 3,
                        'puertas_oraculo': len(gates)-3,
                        'senales_complejas_locales': 2*plan.unidades,
                        'comparaciones_de_lectura': plan.unidades,
                        'nodos_relacion_final': audit['nodos_relacion_resueltos'],
                        'capturas_por_ejecucion': output['realizacion']['capturas']})
    active = ['v1.py', 'v_relacional.py', 'operaciones_senales.py', 'circuito_senales_v.py',
              'comparador_temporal_v.py', 'propagacion_conocidos.py', 'latch_v.py', 'ejecucion_v.py']
    for name in active:
        tree = ast.parse((ROOT.parent/name).read_text(encoding='utf-8'))
        for node in ast.walk(tree):
            imports = ([a.name for a in node.names] if isinstance(node, ast.Import)
                       else [node.module or ''] if isinstance(node, ast.ImportFrom) else [])
            if any(n.split('.')[0] in ('qiskit', 'numpy', 'random', 'secrets') for n in imports):
                raise ValueError('Dependencia ajena a la ruta acotada: ' + name)
    report = {
        'tipo': 'ANALISIS_ESTRUCTURAL_V1_NO_BENCHMARK',
        'alcance': 'V1 de dos unidades, cuatro funciones binarias de Deutsch y circuito instalado',
        'supuestos_de_coste': ['aritmetica de precision fija',
            'oraculo compilado desde dos bits mediante EntradaOraculo',
            'coste algoritmico, no garantia de latencia del sistema operativo'],
        'casos': records,
        'cota_preparacion': 'numero acotado de recorridos de n unidades y g puertas; n=2 y g<=5',
        'cota_captura': 'una referencia, dos comparadores y tres nodos de relacion; sin reintentos',
        'tiempo_por_ejecucion': 'O(1) para este protocolo de tamano fijo',
        'memoria_trabajo_por_ejecucion': 'O(1) para este protocolo de tamano fijo',
        'R_ejecuciones': 'O(R) tiempo; O(1) trabajo por ejecucion y O(R) si se guardan todos los informes',
        'enumera_estados_2_n': False,
        'registro_global_de_amplitudes': False,
        'referencia_q_ejecutada_en_este_analisis': False,
        'precision': 'La ausencia de una tabla exponencial no bastaria sola: la cota usa los bucles y operaciones del codigo.',
        'limite': 'No prueba escalado de V2/V3 ni una extension a n unidades de V1 que este programa no implementa.',
        'resultado_v_sha256': hashlib.sha256(result_path.read_bytes()).hexdigest(),
        'codigo_sha256': {name: hashlib.sha256((ROOT.parent/name).read_bytes()).hexdigest() for name in active}}
    report['codigo_sha256'][Path(__file__).name] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    path = ROOT/'analisis_complejidad_v1.json'
    path.write_text(json.dumps(report, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
    print('V1: 2 unidades, 3-5 puertas, 4 senales locales, 3 nodos finales. O(1) por ejecucion; O(R) para R casos.')


if __name__ == '__main__':
    main()
