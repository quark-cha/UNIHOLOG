"""Pre-execution comparator checks and real connected one-unit circuits. HL3."""

import hashlib
import json
import math
from pathlib import Path
import sys

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent))
from comparador_temporal_v import ReferenciaPeriodica, comparar_senales
from circuito_senales_v import CircuitoSenalesV, ConexionSenalesPendiente
from latch_v import LatchV
from v_relacional import MaquinaVTemporal


def main():
    comparisons = [(1, 0, 0., 0, 1.), (1, 0, .999, 0, 1.),
                   (0, 1, 0., 1, 0.), (0, 1, .999, 1, 0.),
                   (1, 1, .25, 0, .5), (1, 1, .5, 1, .5),
                   (1, 1, .75, 1, .5), (3e200, 4e200, .35, 0, .36),
                   (3e-200, 4e-200, .75, 1, .36)]
    for a, b, r, expected, w_expected in comparisons:
        bit, w = comparar_senales(a, b, r)
        assert bit == expected and abs(w-w_expected) < 1e-12
    invalid = [(0, 0, .5), (1, 1, -1.), (1, 1, 1.),
               (1, 1, float('nan')), (complex(float('inf'), 0), 1, .5)]
    for args in invalid:
        try:
            comparar_senales(*args)
        except ValueError:
            pass
        else:
            raise AssertionError('Comparacion invalida aceptada')
    reference = ReferenciaPeriodica(2*math.pi, math.pi)
    assert abs(reference.valor(.25)-.75) < 1e-12
    snapshots = []
    for phase in (0., math.pi/2, math.pi, 3*math.pi/2):
        for t0 in (.25, .75):
            circuit = CircuitoSenalesV()
            latch = LatchV(circuit)
            calls = []
            machine = MaquinaVTemporal(1, [('h', 0), ('fase', 0, phase), ('h', 0)],
                                      inicial=(0,), realizacion=latch,
                                      reloj=lambda t=t0: calls.append(t) or t)
            machine.execute()
            assert calls == []
            for method in (circuit.leer_captura, circuit.auditoria, latch.leer_captura, machine.read):
                try:
                    method()
                except RuntimeError:
                    pass
                else:
                    raise AssertionError('Lectura disponible antes de t0')
            actual = machine.capture_t0()
            assert machine.capture_t0() == actual and calls == [t0]
            audit = machine.auditoria_realizacion()['circuito']
            signal = audit['senales_capturadas'][0]
            assert abs(signal['w'] - math.cos(phase/2)**2) < 1e-12
            assert actual[0] == (0 if signal['r'] < signal['w'] else 1)
            snapshots.append({'fase_de_control': phase, 't0_de_ensayo': t0,
                              'bits': actual, 'w_capturado': signal['w'], 'r_capturado': signal['r']})
    # Actual monotonic trigger, no supplied t0 and no answer fixture.
    real = MaquinaVTemporal(1, [('h', 0)], inicial=(0,),
                           realizacion=LatchV(CircuitoSenalesV()))
    real.execute()
    measured = real.capture_t0()
    audit = real.auditoria_realizacion()['circuito']
    signal = audit['senales_capturadas'][0]
    assert measured[0] == (0 if signal['r'] < signal['w'] else 1)
    pending = MaquinaVTemporal(2, [('h', 0), ('h', 1), ('cz', 0, 1)],
                              inicial=(0, 0), realizacion=LatchV(CircuitoSenalesV()))
    pending.execute()
    try:
        pending.capture_t0()
    except ConexionSenalesPendiente:
        pass
    else:
        raise AssertionError('Se reutilizo una referencia para dos fuentes no fijadas')
    paths = (Path(__file__), ROOT.parent/'comparador_temporal_v.py',
             ROOT.parent/'circuito_senales_v.py', ROOT.parent/'latch_v.py',
             ROOT.parent/'operaciones_senales.py')
    report = {'tipo': 'COMPARADOR_CONECTADO', 'reglas_comparador': len(comparisons),
              'entradas_invalidas_rechazadas': len(invalid),
              'capturas_con_reloj_de_ensayo': snapshots,
              'captura_con_reloj_real': {'bits': measured, 'auditoria': audit},
              'referencia_q_consultada': False,
              'uniformidad_independencia_verificadas': False,
              'codigo_sha256': {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}}
    (ROOT/'resultados_comparador_temporal.json').write_text(json.dumps(report, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
    print('Comparador: 9 reglas, 5 rechazos, 8 capturas de ensayo y 1 captura con reloj real; correcto')


if __name__ == '__main__':
    main()
