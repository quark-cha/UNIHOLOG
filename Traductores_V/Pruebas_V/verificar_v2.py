"""Audit the actual V2 wiring and test its modular components, not Q. HL3."""

import hashlib
import json
from pathlib import Path
import sys

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent))
from circuito_senales_v import CircuitoSenalesV
from ejecucion_v import ejecutar
from latch_v import LatchV
from v_relacional import MaquinaVTemporal, V2Relacional


def main():
    data = json.loads((ROOT / 'data_v2.json').read_text(encoding='utf-8'))
    rows = []
    for case in data['casos']:
        n, a = case['n'], case['a']
        b = n.bit_length()
        machine = V2Relacional(n, a)
        machine.execute()
        plan = machine.preparacion()
        modular = [op for op in plan.operaciones if op[0] == 'multiplicacion_modular_controlada']
        assert plan.unidades == 3*b
        assert len(modular) == 2*b
        assert len(plan.operaciones) == 2*b*b + 6*b
        assert plan.inicial == (1,) + (0,) * (3*b-1)
        assert machine.estado_observado() == ('@',) * (3*b)
        for bit, operation in enumerate(modular):
            assert operation == ('multiplicacion_modular_controlada', b+bit,
                                 tuple(range(b)), pow(a, 1 << bit, n), n)
        captures = 0
        # Small truth-table tests of each declared block, not a runtime state bank.
        for operation in modular:
            multiplier = operation[3]
            local_op = ('multiplicacion_modular_controlada', b, tuple(range(b)), multiplier, n)
            for control in (0, 1):
                for word in range(1 << b):
                    initial = tuple((word >> i) & 1 for i in range(b)) + (control,)
                    component = CircuitoSenalesV()
                    instance = MaquinaVTemporal(b+1, [local_op], inicial=initial,
                                               realizacion=LatchV(component))
                    instance.execute()
                    assert instance.estado_observado() == ('@',) * (b+1)
                    result = instance.capture_t0()
                    expected = word*multiplier % n if control and word < n else word
                    assert sum(result[i] << i for i in range(b)) == expected
                    assert result[b] == control
                    assert instance.capture_t0() == result
                    captures += 1
        # Test the composed modular chain too, with declared fixed input patterns.
        m = 2*b
        patterns = sorted({0, 1, 2, 3, 1 << (m-1), (1 << m)-1})
        for exponent in patterns:
            initial = (1,) + (0,) * (b-1) + tuple((exponent >> i) & 1 for i in range(m))
            instance = MaquinaVTemporal(3*b, modular, inicial=initial,
                                       realizacion=LatchV(CircuitoSenalesV()))
            instance.execute()
            result = instance.capture_t0()
            assert sum(result[i] << i for i in range(b)) == pow(a, exponent, n)
            assert result[b:] == initial[b:]
        full = ejecutar(V2Relacional(n, a, realizacion=LatchV(CircuitoSenalesV())))
        assert full['status'] == 'CONEXION_SENALES_PENDIENTE'
        assert full['diagnostico_conexion']['indice_operacion_base_0'] == 2*b
        assert full['t0'] is None and full['bits_q0_lsb'] is None
        assert full['preparacion_seconds'] >= 0
        rows.append({'id': case['id'], 'bits_modulo': b, 'unidades': 3*b,
                     'bloques_modulares': len(modular), 'puertas_plan': len(plan.operaciones),
                     'capturas_componentes_con_entradas_fijadas': captures,
                     'cadenas_modulares_con_entradas_fijadas': len(patterns),
                     'ejecucion_completa': full})
    scaling = []
    for b in (2, 3, 4, 8, 16, 32, 64):
        machine = V2Relacional((1 << b)-1, 2)
        machine.execute()
        plan = machine.preparacion()
        assert plan.unidades == 3*b and len(plan.operaciones) == 2*b*b+6*b
        scaling.append({'bits_modulo': b, 'unidades': plan.unidades,
                        'puertas_plan': len(plan.operaciones)})
    paths = [Path(__file__), ROOT/'data_v2.json', ROOT.parent/'v_relacional.py',
             ROOT.parent/'circuito_senales_v.py', ROOT.parent/'operaciones_senales.py',
             ROOT.parent/'propagacion_conocidos.py', ROOT.parent/'ejecucion_v.py']
    report = {'tipo': 'VERIFICACION_V2_COMPONENTES_Y_CABLEADO', 'casos': rows,
              'escalado_preparacion_de_conexiones': scaling,
              'cota_numero_conexiones': '2*b*b+6*b, con b=bit_length(N)',
              'cota_ejecucion_completa_demostrada': False,
              'referencia_q_consultada': False, 'tabla_estados_en_v': False,
              'alcance': 'Pruebas de componentes con entradas fijadas, no capturas del protocolo completo. '
                         'La cota de conexiones no prueba el tiempo de un acoplamiento aun no implementado.',
              'codigo_sha256': {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}}
    (ROOT/'verificacion_v2.json').write_text(json.dumps(report, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
    print('V2: bloques verificados:', sum(r['capturas_componentes_con_entradas_fijadas'] for r in rows),
          '; cadenas:', sum(r['cadenas_modulares_con_entradas_fijadas'] for r in rows),
          '; cota de conexiones verificada en', len(scaling), 'tamanos')


if __name__ == '__main__':
    main()
