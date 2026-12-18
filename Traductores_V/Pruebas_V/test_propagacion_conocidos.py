"""Tests of logical deductions, separate from V measurement experiments. HL3."""

import hashlib
import itertools
import json
from pathlib import Path
import sys

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent))
from propagacion_conocidos import propagar_conocidos, PuertaSinReglaDePropagacion
from circuito_logico_v import CircuitoLogicoV, OperacionVPendiente
from v_relacional import PreparacionV


def truth(gate, values):
    result = list(values)
    if gate == 'not':
        result[0] = 1 - values[0]
    elif gate == 'swap':
        result.reverse()
    elif gate in ('toffoli', 'or_xor'):
        result[2] ^= (values[0] & values[1]) if gate == 'toffoli' else (values[0] | values[1])
    elif gate in ('cnot', 'xor'):
        result[1] ^= values[0]
    elif gate == 'and':
        result[1] &= values[0]
    elif gate == 'or':
        result[1] |= values[0]
    return result


def main():
    rows = []
    for gate, size in [('not', 1), ('swap', 2), ('cnot', 2), ('xor', 2),
                       ('and', 2), ('or', 2), ('toffoli', 3), ('or_xor', 3)]:
        for initial in itertools.product((0, 1, None), repeat=size):
            plan = PreparacionV(size, initial, ((gate, *range(size)),))
            result = propagar_conocidos(plan)
            # Small truth tables belong to this test only, never the V circuit.
            possible = [truth(gate, values) for values in itertools.product((0, 1), repeat=size)
                        if all(a is None or a == b for a, b in zip(initial, values))]
            expected = tuple(next(iter(column)) if len(column) == 1 else None
                             for column in (set(values[i] for values in possible) for i in range(size)))
            assert result.salidas_conocidas == expected, (gate, initial, result.salidas_conocidas, expected)
            rows.append({'puerta': gate, 'entradas_declaradas': initial,
                         'salidas_deducidas': result.salidas_conocidas})
    relations = [
        ('doble_NOT', PreparacionV(1, (None,), (('not', 0), ('not', 0))), (None,)),
        ('doble_CNOT', PreparacionV(2, (None, 1), (('cnot', 0, 1), ('cnot', 0, 1))), (None, 1)),
        ('A_XOR_noA', PreparacionV(2, (None, 0), (('cnot', 0, 1), ('not', 1), ('xor', 0, 1))), (None, 1)),
        ('A_AND_noA', PreparacionV(2, (None, 0), (('cnot', 0, 1), ('not', 1), ('and', 0, 1))), (None, 0)),
        ('A_OR_noA', PreparacionV(2, (None, 0), (('cnot', 0, 1), ('not', 1), ('or', 0, 1))), (None, 1)),
        ('fuentes_distintas', PreparacionV(2, (None, None), (('xor', 0, 1),)), (None, None)),
    ]
    for name, plan, expected in relations:
        assert propagar_conocidos(plan).salidas_conocidas == expected, name
    many = propagar_conocidos(PreparacionV(1, (None,), (('not', 0),) * 10000))
    assert many.salidas_conocidas == (None,) and len(many.nodos) < 10
    invalid = [PreparacionV(1, (True,), ()), PreparacionV(1, (2,), ()),
               PreparacionV(1, ('@',), ()), PreparacionV(2, (0,), ()),
               PreparacionV(2, (None, None), (('cnot', 0, 0),))]
    for plan in invalid:
        try:
            propagar_conocidos(plan)
        except ValueError:
            pass
        else:
            raise AssertionError('Se acepto una declaracion invalida')
    try:
        propagar_conocidos(PreparacionV(1, (0,), (('h', 0),)))
    except PuertaSinReglaDePropagacion:
        pass
    else:
        raise AssertionError('H se trato como un operador binario')
    circuit = CircuitoLogicoV()
    try:
        circuit.prepara_coherencia(PreparacionV(2, (None, 0), (('and', 0, 1),)))
    except OperacionVPendiente:
        pass
    else:
        raise AssertionError('Se asigno un bit a una fuente desconocida no conectada')
    assert circuit.conocimiento_deducido().salidas_conocidas == (None, 0)
    try:
        circuit.leer_captura()
    except RuntimeError:
        pass
    else:
        raise AssertionError('Una deduccion se presento como una captura')
    report = {'tipo': 'COMPROBACION_DE_PROPAGACION_NO_MEDICION',
              'patrones_comprobados': len(rows), 'patrones': rows,
              'relaciones_compuestas_comprobadas': [name for name, _, _ in relations],
              'declaraciones_invalidas_rechazadas': len(invalid),
              'doble_NOT_10000_operaciones': 'CONSERVA_DESCONOCIDO_SIN_EXPANSION',
              'integracion': 'DEDUCCION_DISPONIBLE_SIN_CAPTURA_NI_ASIGNACION_A_FUENTE',
              'medidas_v': 0, 'referencia_q_consultada': False,
              'codigo_sha256': {p.name: hashlib.sha256(p.read_bytes()).hexdigest()
                                for p in (Path(__file__), ROOT.parent / 'propagacion_conocidos.py', ROOT.parent / 'circuito_logico_v.py')}}
    (ROOT / 'resultados_propagacion_conocidos.json').write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(len(rows), 'patrones y', len(relations), 'relaciones compuestas verificados; sin lectura ni asignacion de desconocidos')


if __name__ == '__main__':
    main()
