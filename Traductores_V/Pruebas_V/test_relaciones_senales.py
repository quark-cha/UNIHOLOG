"""Verify formulas on unknown variables, without reading a prepared machine. HL3."""

import hashlib
import json
from pathlib import Path
import sys

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent))
from operaciones_senales import Bloque, _algebra_simbolica


def main():
    algebra = _algebra_simbolica()
    s0, s1 = algebra.symbols('s0 s1')
    phi = algebra.Symbol('phi', real=True)
    pair = (s0, s1)
    joint = algebra.symbols('s00 s01 s10 s11')
    checked = []

    def verify(name, actual, expected):
        if len(actual) != len(expected) or any(algebra.simplify(a - b) != 0
                                               for a, b in zip(actual, expected)):
            raise AssertionError(name)
        checked.append(name)

    h = Bloque('h', (0,))
    hp = h.transformar_par(*pair, simbolico=True)
    verify('H_suma_diferencia', hp,
           ((s0+s1)/algebra.sqrt(2), (s0-s1)/algebra.sqrt(2)))
    verify('H_H_identidad', h.transformar_par(*hp, simbolico=True), pair)
    for gate in ('fase', 'rx', 'rz'):
        first = Bloque(gate, (0,), phi).transformar_par(*pair, simbolico=True)
        restored = Bloque(gate, (0,), -phi).transformar_par(*first, simbolico=True)
        verify(gate + '_inversa', restored, pair)
    for gate in ('cnot', 'cz', 'swap'):
        block = Bloque(gate, (0, 1))
        first = block.transformar_conexion_doble(*joint, simbolico=True)
        verify(gate + '_doble_identidad',
               block.transformar_conexion_doble(*first, simbolico=True), joint)
    first = Bloque('cp', (0, 1), phi).transformar_conexion_doble(*joint, simbolico=True)
    verify('CP_inversa', Bloque('cp', (0, 1), -phi).transformar_conexion_doble(*first, simbolico=True), joint)
    verify('CP_pi_es_CZ', Bloque('cp', (0, 1), algebra.pi).transformar_conexion_doble(*joint, simbolico=True),
           Bloque('cz', (0, 1)).transformar_conexion_doble(*joint, simbolico=True))
    # Original numeric mode remains available for separate pre-execution tests.
    for initial in ((0., 1.), (1., 0.), (.3, -.7)):
        restored = h.transformar_par(*h.transformar_par(*initial))
        if any(abs(a-b) > 1e-12 for a, b in zip(restored, initial)):
            raise AssertionError('Regresion numerica H')
    report = {'tipo': 'VERIFICACION_ALGEBRAICA_NO_MEDICION',
              'variables_sin_valor_asignado': [str(v) for v in (*pair, phi, *joint)],
              'identidades_verificadas': checked,
              'relacion_H': [str(v) for v in hp],
              'relacion_CNOT': [str(v) for v in Bloque('cnot', (0, 1)).transformar_conexion_doble(*joint, simbolico=True)],
              'casos_regresion_numerica_H': 3, 'medidas_v': 0,
              'referencia_q_consultada': False,
              'alcance': 'relaciones locales de bloques; no circuito conjunto V1/V2/V3 ejecutado',
              'codigo_sha256': {p.name: hashlib.sha256(p.read_bytes()).hexdigest()
                                for p in (Path(__file__), ROOT.parent / 'operaciones_senales.py')}}
    (ROOT / 'resultados_relaciones_senales.json').write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(len(checked), 'identidades verificadas con variables sin valor asignado; 3 regresiones numericas H correctas')


if __name__ == '__main__':
    main()
