"""Closed V1 task result: exact four-function argument plus runtime checks. HL3."""

from fractions import Fraction
import hashlib
import json
from pathlib import Path
import sys

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT.parent))
from comparar_resultados import comprobar_codigo
from pruebas_v import EntradaOraculo
from circuito_senales_v import CircuitoSenalesV
from latch_v import LatchV
from v1 import V1


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    saved_path = ROOT/'resultados_v1.json'
    saved = json.loads(saved_path.read_text(encoding='utf-8'))
    comprobar_codigo(saved)
    if saved['datos_sha256'] != sha(ROOT/'data_v1.json'):
        raise ValueError('Repetir V1: las entradas no corresponden al informe')
    tables = {(tuple(c['entrada']['tabla'])): c for c in saved['casos']}
    if set(tables) != {(0, 0), (0, 1), (1, 0), (1, 1)}:
        raise ValueError('Se necesitan las cuatro funciones binarias, sin duplicados')
    if len(saved['casos']) != 4:
        raise ValueError('El informe debe contener exactamente cuatro casos')
    algebra, checks = [], []
    for table in sorted(tables):
        f0, f1 = table
        # Exact real coefficients of the final control pair; no global register.
        s0 = Fraction((-1)**f0+(-1)**f1, 2)
        s1 = Fraction((-1)**f0-(-1)**f1, 2)
        assert s0*s0+s1*s1 == 1
        expected = f0 ^ f1
        assert (s0 == 0) == bool(expected) and (s1 == 0) == (not expected)
        algebra.append({'tabla': table, 's0_exacto': str(s0), 's1_exacto': str(s1),
                        'q0': expected, 'certeza_algebraica_q0': True})
        actual = tables[table]['ejecucion_v']
        assert actual['status'] == 'MEDIDO' and actual['bits_q0_lsb'][0] == expected
        assert actual['realizacion']['capturas'] == 1
        for t0 in (0., .25, .5, .999999):
            clocks = []
            circuit = CircuitoSenalesV()
            machine = V1(realizacion=LatchV(circuit),
                         reloj=lambda value=t0: clocks.append(value) or value)
            machine.execute(EntradaOraculo(list(table)))
            assert clocks == [] and machine.estado_observado() == ('@', '@')
            try:
                machine.read()
            except RuntimeError:
                pass
            else:
                raise AssertionError('Lectura previa permitida')
            result = machine.capture_t0()
            assert result[0] == expected
            assert machine.capture_t0() == result and clocks == [t0]
            audit = machine.auditoria_realizacion()
            assert audit['capturas'] == 1
            assert audit['circuito']['tabla_amplitudes_conjuntas'] is False
            checks.append({'tabla': table, 't0_de_ensayo': t0, 'q0': result[0],
                           'una_captura': True})
    complexity_path = ROOT/'analisis_complejidad_v1.json'
    complexity = json.loads(complexity_path.read_text(encoding='utf-8'))
    comprobar_codigo(complexity)
    if complexity['resultado_v_sha256'] != sha(saved_path):
        raise ValueError('Repetir el analisis de coste para los resultados actuales')
    comparison_path = ROOT/'comparacion_maquinas.json'
    comparison = json.loads(comparison_path.read_text(encoding='utf-8'))
    if comparison['comparador_codigo_sha256'] != sha(ROOT/'comparar_resultados.py'):
        raise ValueError('Repetir la comparacion posterior con el programa actual')
    references = [c for c in comparison['casos'] if c['maquina'] == 'V1']
    if len(references) != 4 or any(c['resultado_v_sha256'] != sha(saved_path)
            or not c['referencia_q_consultada'] or abs(c['probabilidad_q']-1) > 1e-12
            for c in references):
        raise ValueError('Falta la comparacion posterior de los cuatro casos V1 actuales')
    report = {'tipo': 'RESULTADO_ASENTADO_V1',
              'resultado': 'q0=f(0) XOR f(1) para las cuatro funciones binarias',
              'alcance': 'Misma respuesta al problema de Deutsch para V1 y la referencia Q1 ideal; '
                         'no equivalencia de todas las salidas, distribuciones ni hardware.',
              'argumento_exacto': algebra, 'ensayos_reloj_controlado': checks,
              'casos_reales_previos': 4, 'tabla_amplitudes_global': False,
              'tiempo': 'O(1) por ejecucion del protocolo fijo de dos unidades',
              'memoria': 'O(1) por ejecucion del protocolo fijo de dos unidades',
              'fase_leida_antes_de_medir': False,
              'Q_consultado_dentro_de_estas_ejecuciones_V': False,
              'evidencias_sha256': {p.name: sha(p) for p in
                  (saved_path, complexity_path, comparison_path, ROOT/'data_v1.json')},
              'codigo_sha256': {**saved['codigo_sha256'], Path(__file__).name: sha(Path(__file__))}}
    (ROOT/'resultado_asentado_v1.json').write_text(json.dumps(report, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
    print('V1 asentado: argumento exacto para las cuatro funciones, 16 ensayos de disparo, '
          'cuatro capturas reales previas y comparacion Q1 posterior vigente')


if __name__ == '__main__':
    main()
