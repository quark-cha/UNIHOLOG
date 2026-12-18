"""Evaluate saved task outputs externally; never execute or feed answers to V. HL3."""

from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import sys
import time

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent
from comparar_resultados import comprobar_codigo
from ejecutar_tareas_conocidas_v import classical_decoder


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def evaluate_readout(n, a, measured, processor):
    dim = 1 << (2*n.bit_length())
    if type(measured) is not int or not 0 <= measured < dim:
        raise ValueError('Lectura fuera del registro de control')
    start = time.perf_counter()
    result = processor(n, a, measured, dim)
    seconds = time.perf_counter()-start
    if result is not None:
        factors = result['factors']
        if len(factors) != 2 or any(type(f) is not int or not 1 < f < n for f in factors) or factors[0]*factors[1] != n:
            raise ValueError('El posprocesador devolvio factores invalidos')
    return {'valor_control': measured, 'dimension_control': dim,
            'tarea': 'OBTENER_DOS_FACTORES_NO_TRIVIALES',
            'estado_tarea': 'FACTORES_VERIFICADOS' if result is not None else 'SIN_FACTORES_CON_ESTE_POSPROCESADO',
            'resultado': result, 'segundos_posprocesado_clasico': seconds}


def main():
    filenames = ('resultados_v2.json', 'resultados_v2_compuesta.json', 'resultados_v3.json')
    saved = {name: json.loads((ROOT/name).read_text(encoding='utf-8')) for name in filenames}
    for report in saved.values():
        comprobar_codigo(report)
    ordinary, composed, v3 = (saved[name] for name in filenames)
    for kind, report in (('v2', ordinary), ('v3', v3)):
        path = ROOT/('data_'+kind+'.json')
        data = json.loads(path.read_text(encoding='utf-8'))
        if report['datos_sha256'] != sha(path) or [row['entrada'] for row in report['casos']] != data['casos']:
            raise ValueError('Resultados no corresponden a los datos originales de '+kind)
    # Load only the common classical decoder, never the Q simulation module.
    reference_path = ROOT.parents[2]/'DEMUESTRA/comparacion/q2_v2.py'
    decoder = classical_decoder(reference_path)
    rows = []
    for filename, report in ((filenames[0], ordinary), (filenames[1], composed)):
        for case in report['casos']:
            output = case.get('ejecucion_v', case)
            state = output.get('status', output.get('estado'))
            entry = case['entrada']
            row = {'informe_V': filename, 'id': case['id'], 'entrada': entry, 'estado_V': state}
            if state != 'MEDIDO':
                row['estado_tarea'] = 'NO_EVALUADA_SIN_CAPTURA'
            else:
                task = evaluate_readout(entry['n'], entry['a'], output['valor_control'], decoder)
                prep = output.get('preparacion_seconds', output.get('segundos_preparacion'))
                capture = output.get('medida_seconds', output.get('segundos_captura_y_propagacion'))
                task.update({'segundos_preparacion_V': prep, 'segundos_captura_V': capture,
                             'segundos_V_y_posprocesado': prep+capture+task['segundos_posprocesado_clasico']})
                row.update(task)
                print(filename, case['id'], 'lectura', task['valor_control'], task['estado_tarea'], task['resultado'])
            rows.append(row)
    v3_rows = []
    for case in v3['casos']:
        entry, output = case['entrada'], case['ejecucion_v']
        spec = entry['protocolo']
        expected_gates = [{'name': 'h', 'qubits': [0]}, {'name': 'h', 'qubits': [1]},
                          {'name': 'cz', 'qubits': [0, 1]},
                          {'name': 'rz', 'qubits': [2], 'angle': 1.5707963267948966}]
        installed = (spec['qubits'] == 3 and spec['preparation'] == 'zero'
                     and spec['bit_order'] == 'q0_lsb' and spec['gates'] == expected_gates)
        bits = output.get('bits_q0_lsb')
        supported = installed and output['status'] == 'MEDIDO' and len(bits) == 3 and bits[2] == 0
        v3_rows.append({'id': case['id'], 'protocolo_H_H_CZ_RZ_instalado': installed,
                        'bits_V': bits, 'compatible_con_soporte_Q3_ideal': supported,
                        'criterio': 'H en 0 y 1 permite sus cuatro pares; CZ y RZ terminales no cambian soporte; bit 2 permanece cero',
                        'tarea_adicional_definida': False,
                        'alcance': 'Compatibilidad de una lectura, no equivalencia de distribuciones, tarea general ni escalado'})
    report = {
        'tipo': 'COMPARACION_EXTERNA_TAREAS_V2_V3', 'fecha_utc': datetime.now(timezone.utc).isoformat(),
        'V2': rows, 'V3': v3_rows,
        'resumen': {'lecturas_V2_evaluadas': sum('resultado' in row for row in rows),
                    'lecturas_V2_con_factores': sum(row.get('resultado') is not None for row in rows),
                    'capturas_V3_compatibles_con_soporte': sum(row['compatible_con_soporte_Q3_ideal'] for row in v3_rows)},
        'posprocesado': 'Misma funcion factors_from_readout que Q2: aproximacion racional, hasta ocho multiplos del denominador, comprobacion modular y gcd. No usa periodo verdadero suministrado.',
        'limites': 'Una lectura sin factores no refuta otras ejecuciones ni todas las realizaciones V. Un factor recuperado tampoco acredita por si solo equivalencia Q o ventaja temporal.',
        'tiempos': 'Tiempos V guardados mas posprocesado externo. No son mediciones de hardware Q ni una prueba asintotica; no se comparan segundos de V contra simulacion Q como si fueran hardware Q.',
        'nuevas_capturas_V': 0, 'reintentos_hasta_acierto': False,
        'distribuciones_Q_calculadas': False, 'periodo_verdadero_inyectado': False,
        'codigo_sha256': {p.name: sha(p) for p in (Path(__file__), ROOT/'ejecutar_tareas_conocidas_v.py')},
        'evidencias_sha256': {name: sha(ROOT/name) for name in (*filenames, 'data_v2.json', 'data_v3.json')},
        'referencia': {'archivo': 'DEMUESTRA/comparacion/q2_v2.py', 'sha256': sha(reference_path)}
    }
    (ROOT/'comparacion_tareas_v.json').write_text(json.dumps(report, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
    print('Tareas:', json.dumps(report['resumen']))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
