"""Execute the composed V2 with declared readout and a real outer clock. HL3."""

from datetime import datetime, timezone
import hashlib
import json
import math
from pathlib import Path
import sys
import time

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent))
from latch_v import LatchV
from v2_compuesta import CircuitoV2Compuesto, referencias_de_perfil
from v_relacional import ReglaVPendiente, V2Relacional
from comparar_resultados import comprobar_codigo


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    precondition_path = ROOT/'precondicion_vf.json'
    precondition = json.loads(precondition_path.read_text(encoding='utf-8'))
    if (precondition.get('tipo') != 'PRECONDICION_VF'
            or precondition.get('estado') != 'PROTOCOLO_VF_DISPARO_VERIFICADO'):
        raise ValueError('Verifica la precondicion independiente de Vf antes de componer V2')
    comprobar_codigo(precondition)
    profile_path = ROOT/'data_v2_compuesta.json'
    profile = json.loads(profile_path.read_text(encoding='utf-8'))
    if profile['datos_originales'] != 'data_v2.json':
        raise ValueError('Se conservan los casos originales de V2')
    if profile['formula_omega'] != '2*pi*sqrt(radicando)':
        raise ValueError('Formula de referencia no implementada')
    roots = profile['radicandos']
    if (not isinstance(roots, list) or len(set(roots)) != len(roots)
            or any(type(v) is not int or v < 1 for v in roots)
            or type(profile['eta']) not in (int, float) or not math.isfinite(profile['eta'])):
        raise ValueError('Perfil de referencias invalido')
    data_path = ROOT/profile['datos_originales']
    data = json.loads(data_path.read_text(encoding='utf-8'))
    rows = []
    for case in data['casos']:
        n, a = case['n'], case['a']
        b, m = n.bit_length(), 2 * n.bit_length()
        if len(roots) < m:
            raise ValueError('Faltan referencias declaradas para el caso ' + case['id'])
        refs = referencias_de_perfil(n, profile)
        machine = V2Relacional(n, a,
            realizacion=LatchV(CircuitoV2Compuesto(referencias=refs)))
        start = time.perf_counter()
        machine.execute()
        preparation_seconds = time.perf_counter() - start
        assert machine.estado_observado() == ('@',) * (3 * b)
        try:
            machine.read()
        except RuntimeError:
            pass
        else:
            raise AssertionError('Se entrego salida antes de medir')
        start = time.perf_counter()
        try:
            bits = machine.capture_t0()
        except ReglaVPendiente as error:
            rows.append({'id': case['id'], 'entrada': case, 'estado': error.estado,
                         'motivo': str(error), 'diagnostico': error.diagnostico,
                         't0_disparo_sin_captura_completa': machine.instante_medida(),
                         'reloj': 'time.monotonic', 'segundos_preparacion': preparation_seconds,
                         'segundos_intento_propagacion': time.perf_counter() - start,
                         'salida_inventada': False})
            print(case['id'], ':', error.estado, '; relaciones conservadas, sin salida ficticia')
            continue
        capture_seconds = time.perf_counter() - start
        assert machine.capture_t0() == bits
        audit = machine.auditoria_realizacion()['circuito']
        source_word = sum(value << i for i, value in enumerate(audit['bits_fuente'][b:]))
        work_word = sum(value << i for i, value in enumerate(bits[:b]))
        assert work_word == pow(a, source_word, n)
        assert audit['t0'] == audit['t0_Vf'] == machine.instante_medida()
        rows.append({'id': case['id'], 'entrada': case, 'estado': 'MEDIDO',
                     't0': machine.instante_medida(), 'reloj': 'time.monotonic',
                     'bits_q0_lsb': bits, 'valor_control': machine.valor_control(),
                     'valor_trabajo': work_word,
                     'segundos_preparacion': preparation_seconds,
                     'segundos_captura_y_propagacion': capture_seconds,
                     'auditoria': audit})
        print(case['id'], ': MEDIDO; control =', machine.valor_control(),
              '; trabajo =', work_word)
    files = [Path(__file__), ROOT/'test_v2_compuesta.py',
             *(ROOT.parent/name for name in ('v2_compuesta.py', 'vf.py',
               'fourier_captura_v.py', 'comparador_temporal_v.py', 'latch_v.py',
               'operaciones_senales.py', 'propagacion_conocidos.py', 'v_relacional.py'))]
    report = {'tipo': 'EJECUCION_V2_COMPUESTA', 'fecha_utc': datetime.now(timezone.utc).isoformat(),
              'casos': rows, 'perfil': profile,
              'capturas_completas': sum(row['estado'] == 'MEDIDO' for row in rows),
              'comparacion_Q_realizada': False,
              'circuito_predeterminado_test_v2': 'v2_compuesta:crear_circuito',
              'estadisticas_en_ejecucion': False,
              'comparacion_externa_condiciona_la_ejecucion': False,
              'equivalencia_Q2_verificada': False,
              'alcance': 'Ejecucion determinista: Vf recibe Q_vbits conectados, fija sus '
                         'valores en t0, resuelve el grafo una vez, aplica Fourier a esos '
                         'valores y propaga al comparador. No presupone equivalencia con Q2; '
                         'no evalua una superposicion conjunta mediante amplitudes globales.',
              'precondicion': {'informe': precondition_path.name,
                              'estado': precondition['estado'],
                              'dominio': 'Q_vbits conectados, disparo en Vf y propagacion de valores condicionados'},
              'evidencias_sha256': {p.name: sha(p) for p in (precondition_path, profile_path, data_path)},
              'codigo_sha256': {p.name: sha(p) for p in files}}
    (ROOT/'resultados_v2_compuesta.json').write_text(
        json.dumps(report, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
