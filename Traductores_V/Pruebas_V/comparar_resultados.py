"""Compare saved V outputs only afterwards, with separate local Q references."""

import hashlib
import importlib
import json
from pathlib import Path
import sys

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent


def comprobar_codigo(report):
    hashes = report.get('codigo_sha256')
    if not isinstance(hashes, dict) or not hashes:
        raise ValueError('El informe no contiene huellas de codigo; repetir su prueba')
    for name, expected in hashes.items():
        path = ROOT/name if (ROOT/name).is_file() else ROOT.parent/name
        if name == 'v.py':
            path = ROOT.parent/'MaquinasV/par_h_cnot/v.py'
        if not path.is_file() or hashlib.sha256(path.read_bytes()).hexdigest() != expected:
            raise ValueError('El informe no corresponde al codigo actual; repetir su prueba: ' + name)
    for name, expected in report.get('evidencias_sha256', {}).items():
        path = ROOT/name
        if not path.is_file() or hashlib.sha256(path.read_bytes()).hexdigest() != expected:
            raise ValueError('La evidencia ha cambiado despues de ejecutar V: ' + name)


def compare():
    rows = []
    for kind in ('v1', 'v2', 'v3'):
        path = ROOT / ('resultados_' + kind + '.json')
        report = json.loads(path.read_text(encoding='utf-8'))
        data_path = ROOT / ('data_' + kind + '.json')
        inputs = json.loads(data_path.read_text(encoding='utf-8'))
        comprobar_codigo(report)
        if (report.get('formato') != 'ES52_PRUEBA_V_1'
                or report.get('maquina') != kind.upper()
                or report['datos_sha256'] != hashlib.sha256(data_path.read_bytes()).hexdigest()
                or [r['entrada'] for r in report['casos']] != inputs['casos']):
            raise ValueError('El informe no corresponde a sus entradas: ' + path.name)
        for case in report['casos']:
            output = case['ejecucion_v']
            row = {'maquina': report['maquina'], 'id': case['id'],
                   'resultado_v_sha256': hashlib.sha256(path.read_bytes()).hexdigest(),
                   'entrada': case['entrada'], 'estado_v': output['status'],
                   'bits_v_q0_lsb': output.get('bits_q0_lsb'),
                   't0_v': output.get('t0'),
                   'referencia_q_consultada': False}
            if output['status'] != 'MEDIDO':
                row['comparacion'] = 'NO_REALIZADA_SIN_MEDIDA_V'
                row['motivo'] = output.get('motivo')
            else:
                # All V runs are already saved. This branch cannot feed Q to V.
                try:
                    sys.path.insert(0, str(ROOT.parents[2] / 'DEMUESTRA' / 'comparacion'))
                    if kind == 'v1':
                        reference = importlib.import_module('q1_v1')
                        distribution = reference.q1_probabilities(reference.Oracle(case['entrada']['tabla']))
                        measured = output['bits_q0_lsb'][0]
                    elif kind == 'v2':
                        reference = importlib.import_module('q2_v2')
                        distribution = reference.q2_distribution(case['entrada']['n'], case['entrada']['a'])
                        measured = output['valor_control']
                    else:
                        reference = importlib.import_module('q3')
                        distribution = reference.probabilities(case['entrada']['protocolo'])
                        measured = sum(bit << i for i, bit in enumerate(output['bits_q0_lsb']))
                    row.update({'referencia_q_consultada': True,
                                'referencia': 'MODELO_Q_LOCAL_NO_HARDWARE',
                                'referencia_codigo_sha256': hashlib.sha256(Path(reference.__file__).read_bytes()).hexdigest(),
                                'comparacion': 'PROBABILIDAD_DE_LA_LECTURA_V_EN_REFERENCIA_Q',
                                'valor_comparado': measured,
                                'probabilidad_q': float(distribution[measured])})
                except Exception as error:
                    row.update({'comparacion': 'ERROR_HERRAMIENTA_REFERENCIA_Q',
                                'motivo': str(error)})
            rows.append(row)
    additional = []
    propagation = ROOT/'resultados_propagacion_colapso.json'
    if propagation.exists():
        evidence = json.loads(propagation.read_text(encoding='utf-8'))
        if evidence.get('tipo') != 'PROPAGACION_DE_UNA_CAPTURA':
            raise ValueError('El informe de propagacion tiene otro formato')
        comprobar_codigo(evidence)
        program = ROOT.parent/'MaquinasV/par_h_cnot/v.py'
        if evidence['codigo_sha256']['v.py'] != hashlib.sha256(program.read_bytes()).hexdigest():
            raise ValueError('El programa H-CNOT cambio desde su ejecucion')
        extra = {'circuito': 'H_CNOT_EXISTENTE',
                 'resultado_v_sha256': hashlib.sha256(propagation.read_bytes()).hexdigest(),
                 'bits_v_q0_lsb': evidence['ejecucion_programa_existente']['bits'],
                 'referencia_q_consultada': False}
        try:
            from qiskit import QuantumCircuit
            from qiskit.quantum_info import Statevector
            qasm = ROOT.parent/'MaquinasQ/par_h_cnot.q'
            circuit = QuantumCircuit.from_qasm_file(str(qasm)).remove_final_measurements(inplace=False)
            probabilities = Statevector.from_instruction(circuit).probabilities()
            word = sum(v << i for i, v in enumerate(extra['bits_v_q0_lsb']))
            extra.update({'referencia_q_consultada': True,
                          'referencia': 'MODELO_Q_LOCAL_NO_HARDWARE',
                          'comparacion': 'PROBABILIDAD_DE_LA_LECTURA_V_EN_REFERENCIA_Q',
                          'probabilidad_q': float(probabilities[word]),
                          'qasm_sha256': hashlib.sha256(qasm.read_bytes()).hexdigest()})
        except Exception as error:
            extra.update({'comparacion': 'ERROR_HERRAMIENTA_REFERENCIA_Q', 'motivo': str(error)})
        additional.append(extra)
    v3_evidence = ROOT/'verificacion_v3.json'
    if v3_evidence.exists():
        evidence = json.loads(v3_evidence.read_text(encoding='utf-8'))
        comprobar_codigo(evidence)
        data_path = ROOT/'data_v3.json'
        if evidence.get('datos_sha256') != hashlib.sha256(data_path.read_bytes()).hexdigest():
            raise ValueError('El ensayo adicional V3 no corresponde a su entrada actual')
        trial = evidence['ensayo_reloj_real_con_referencias_declaradas']
        if trial['status'] == 'MEDIDO':
            extra = {'circuito': 'V3_REFERENCIAS_DECLARADAS_NO_VALIDADAS',
                     'resultado_v_sha256': hashlib.sha256(v3_evidence.read_bytes()).hexdigest(),
                     'bits_v_q0_lsb': trial['bits_q0_lsb'],
                     't0_v': trial['t0'], 'uniformidad_independencia_verificadas': False,
                     'referencia_q_consultada': False}
            try:
                sys.path.insert(0, str(ROOT.parents[2]/'DEMUESTRA/comparacion'))
                reference = importlib.import_module('q3')
                protocol = json.loads(data_path.read_text(encoding='utf-8'))['casos'][0]['protocolo']
                distribution = reference.probabilities(protocol)
                word = sum(bit << i for i, bit in enumerate(extra['bits_v_q0_lsb']))
                extra.update({'referencia_q_consultada': True,
                              'referencia': 'MODELO_Q_LOCAL_NO_HARDWARE',
                              'comparacion': 'PROBABILIDAD_DE_LA_LECTURA_V_EN_REFERENCIA_Q',
                              'probabilidad_q': float(distribution[word]),
                              'referencia_codigo_sha256': hashlib.sha256(Path(reference.__file__).read_bytes()).hexdigest()})
            except Exception as error:
                extra.update({'comparacion': 'ERROR_HERRAMIENTA_REFERENCIA_Q', 'motivo': str(error)})
            additional.append(extra)
    result = {'formato': 'ES52_COMPARACION_POSTERIOR_1', 'casos': rows,
              'comparador_codigo_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              'circuitos_adicionales': additional,
              'resumen': {'casos': len(rows),
                          'medidas_v': sum(r['estado_v'] == 'MEDIDO' for r in rows),
                          'comparaciones_realizadas': sum(r['comparacion'] == 'PROBABILIDAD_DE_LA_LECTURA_V_EN_REFERENCIA_Q' for r in rows)},
              'alcance': 'Los pendientes son del programa instalado, no refutaciones del proyecto. '
                        'Una lectura no establece equivalencia de distribuciones ni orden temporal.'}
    path = ROOT / 'comparacion_maquinas.json'
    if path.exists():
        previous = json.loads(path.read_text(encoding='utf-8'))
        if previous.get('formato') != result['formato']:
            raise ValueError('El destino contiene otro documento; no se modifica')
    path.write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(json.dumps(result['resumen'], ensure_ascii=False))
    return result


if __name__ == '__main__':
    compare()
