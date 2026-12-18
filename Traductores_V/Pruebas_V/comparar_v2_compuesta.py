"""Compare stored composed-V2 readouts after execution, never feed Q to V. HL3."""

from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import sys

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from comparar_resultados import comprobar_codigo


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    path = ROOT/'resultados_v2_compuesta.json'
    saved = json.loads(path.read_text(encoding='utf-8'))
    if saved['tipo'] != 'EJECUCION_V2_COMPUESTA':
        raise ValueError('El informe no corresponde a la composicion')
    comprobar_codigo(saved)
    for filename, expected in saved['evidencias_sha256'].items():
        if sha(ROOT/filename) != expected:
            raise ValueError('Las entradas han cambiado despues de ejecutar V')
    # Q is imported only after the V report exists and its provenance is checked.
    reference_folder = ROOT.parents[2]/'DEMUESTRA/comparacion'
    sys.path.insert(0, str(ROOT.parent))
    sys.path.insert(0, str(reference_folder))
    rows = []
    for case in saved['casos']:
        n, a = case['entrada']['n'], case['entrada']['a']
        if case['estado'] != 'MEDIDO':
            rows.append({'id': case['id'], 'n': n, 'a': a,
                         'estado_V': case['estado'],
                         'comparacion': 'NO_REALIZADA_SIN_CAPTURA_V2',
                         'Q_consultado': False})
            print(case['id'], ': sin captura completa; Q2 no se consulta')
            continue
        import q2_v2
        probabilities = q2_v2.q2_distribution(n, a)
        measured = case['valor_control']
        rows.append({'id': case['id'], 'n': n, 'a': a, 'estado_V': 'MEDIDO',
                     'Q_consultado': True, 'valor_control_V': measured,
                     'probabilidad_en_modelo_Q2': float(probabilities[measured]),
                     'referencia': 'MODELO_Q2_LOCAL_NO_HARDWARE',
                     'tipo_comparacion': 'probabilidad Q2 de una lectura V ya guardada',
                     'equivalencia_demostrada': False})
        print(case['id'], ': lectura V =', measured,
              '; probabilidad en Q2 =', float(probabilities[measured]))
    report = {'tipo': 'COMPARACION_POSTERIOR_V2_COMPUESTA',
              'fecha_utc': datetime.now(timezone.utc).isoformat(), 'casos': rows,
              'resultado_V_previo_a_importar_Q': True,
              'evidencias_sha256': {path.name: sha(path)},
              'codigo_sha256': {Path(__file__).name: sha(Path(__file__))},
              'referencia': {'archivo': 'DEMUESTRA/comparacion/q2_v2.py',
                             'sha256': sha(reference_folder/'q2_v2.py')},
              'alcance': 'Compara lecturas individuales, no distribuciones ni orden temporal. '
                         'No certifica equivalencia ni refuta otras realizaciones de V.'}
    (ROOT/'comparacion_v2_compuesta.json').write_text(
        json.dumps(report, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
