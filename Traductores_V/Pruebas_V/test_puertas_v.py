"""Measure actual conventional gate executions, not a detector fixture."""

import hashlib
import itertools
import json
from pathlib import Path
import sys

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent))
from circuito_logico_v import CircuitoLogicoV, OperacionVPendiente
from latch_v import LatchV
from v_relacional import MaquinaVTemporal, PreparacionV


def main():
    rows = []
    for gate, arity in [('not', 1), ('cnot', 2), ('toffoli', 3), ('or_xor', 3),
                        ('swap', 2), ('and', 2), ('xor', 2), ('or', 2)]:
        for initial in itertools.product((0, 1), repeat=arity):
            circuit = CircuitoLogicoV()
            latch = LatchV(circuit)
            # or_xor is the plate's OR-XOR construction, expanded into existing gates.
            operations = ([('cnot', 0, 2), ('cnot', 1, 2), ('toffoli', 0, 1, 2)]
                          if gate == 'or_xor' else [(gate, *range(arity))])
            if gate == 'or':
                # The shared plan compiler has no destructive OR opcode. Exercise
                # the conventional component directly, with the same latch.
                latch.preparar(PreparacionV(arity, initial, (('or', 0, 1),)))
                machine = None
            else:
                machine = MaquinaVTemporal(arity, operations, inicial=initial, realizacion=latch)
                machine.execute()
            for reader in (circuit.leer_captura, latch.leer_captura):
                try:
                    reader()
                except RuntimeError:
                    pass
                else:
                    raise AssertionError('Se permitio leer antes de t0')
            if machine is None:
                import time
                t0 = time.monotonic()
                actual = latch.disparar(t0)
            else:
                actual = machine.capture_t0()
                t0 = machine.instante_medida()
                assert machine.capture_t0() == actual
            expected = list(initial)
            if gate == 'not':
                expected[0] = 1 - initial[0]
            elif gate in ('toffoli', 'or_xor'):
                expected[2] = initial[2] ^ ((initial[0] & initial[1]) if gate == 'toffoli' else (initial[0] | initial[1]))
            elif gate == 'swap':
                expected = list(reversed(initial))
            elif gate in ('cnot', 'xor'):
                expected[1] = initial[0] ^ initial[1]
            elif gate == 'and':
                expected[1] = initial[0] & initial[1]
            else:
                expected[1] = initial[0] | initial[1]
            assert actual == tuple(expected), (gate, initial, actual)
            capture = latch.leer_captura()
            assert capture == circuit.leer_captura()
            rows.append({'puerta': gate, 'entrada_fijada': initial, 'salida_medida': actual,
                         't0': t0, 'internos_capturados': capture.internos,
                         'coincide_tabla_logica': True})
    for gate in ('h', 'fase', 'cz'):
        circuit = CircuitoLogicoV()
        try:
            circuit.preparar(PreparacionV(2, (0, 0), ((gate, 0, 1),)))
        except OperacionVPendiente:
            pass
        else:
            raise AssertionError('Se sustituyo una operacion no implementada')
    report = {'alcance': 'puertas convencionales con entradas expresamente fijadas; no V1/V2/V3 completas',
              'casos_medidos': len(rows), 'casos': rows,
              'fuentes_desconocidas_comprobadas': False,
              'referencia_q_consultada': False,
              'codigo_sha256': {p.name: hashlib.sha256(p.read_bytes()).hexdigest()
                                for p in (Path(__file__), ROOT.parent / 'circuito_logico_v.py', ROOT.parent / 'latch_v.py')}}
    (ROOT / 'resultados_puertas_v.json').write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(len(rows), 'casos medidos; lectura previa bloqueada; ninguna referencia Q')


if __name__ == '__main__':
    main()
