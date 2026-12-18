"""Terminal phase relations, one latch and declared readout ports. No Q. HL3."""

import cmath
import hashlib
import json
import math
from pathlib import Path
import sys

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent))
from circuito_senales_v import CircuitoSenalesV, ConexionSenalesPendiente
from comparador_temporal_v import ReferenciaPeriodica
from ejecucion_v import ejecutar
from latch_v import LatchV
from v_relacional import MaquinaVTemporal, V3Relacional


class ReferenciaEnsayo:
    """Declared component-test input; not a production reference or a Q answer."""
    def __init__(self, value):
        self.value, self.calls = value, []

    def valor(self, t0):
        self.calls.append(t0)
        return self.value


def must_fail(method, exception):
    try:
        method()
    except exception:
        return
    raise AssertionError('No se rechazo la operacion invalida')


def main():
    source = ROOT/'data_v3.json'
    data = json.loads(source.read_text(encoding='utf-8'))
    protocol = data['casos'][0]['protocolo']
    controlled = []
    for b0 in (0, 1):
        for b1 in (0, 1):
            r0 = ReferenciaEnsayo(.25 if b0 == 0 else .75)
            r1 = ReferenciaEnsayo(.25 if b1 == 0 else .75)
            circuit = CircuitoSenalesV(referencias={0: r0, 1: r1, 2: r0})
            clock = []
            instance = V3Relacional(protocol, realizacion=LatchV(circuit),
                                   reloj=lambda: clock.append(17.) or 17.)
            instance.execute()
            assert not r0.calls and not r1.calls and not clock
            for method in (instance.read, circuit.leer_captura, circuit.auditoria):
                must_fail(method, RuntimeError)
            result = instance.capture_t0()
            assert result == (b0, b1, 0)
            audit = instance.auditoria_realizacion()['circuito']
            phase = complex(*audit['fase_rama_capturada'])
            assert abs(phase - (-1)**(b0*b1)*cmath.exp(-1j*math.pi/4)) < 1e-12
            assert len(audit['fases_diagonales_finales']) == 2
            assert instance.capture_t0() == result
            assert clock == [17.] and r0.calls == [17.] and r1.calls == [17.]
            controlled.append({'referencias_de_ensayo': [r0.value, r1.value],
                               'bits': result, 't0_de_ensayo': 17.,
                               'fase_rama_capturada': audit['fase_rama_capturada']})
    # A controlled phase is retained on the resolved outputs, not the source bits.
    r0 = ReferenciaEnsayo(.75)
    circuit = CircuitoSenalesV(referencia=r0)
    instance = MaquinaVTemporal(2, [('h', 0), ('cnot', 0, 1), ('cz', 0, 1)],
                               inicial=(0, 0), realizacion=LatchV(circuit), reloj=lambda: 5.)
    instance.execute()
    assert instance.capture_t0() == (1, 1)
    audit = instance.auditoria_realizacion()['circuito']
    assert audit['bits_fuente_en_t0'] == [1, 0] and audit['fase_rama_capturada'] == [-1., 0.]
    assert r0.calls == [5.]
    # Terminal CP also preserves its angle and branch factor.
    circuit = CircuitoSenalesV()
    instance = MaquinaVTemporal(2, [('cp', 0, 1, math.pi/3)], inicial=(1, 1),
                               realizacion=LatchV(circuit))
    instance.execute()
    assert instance.capture_t0() == (1, 1)
    phase = complex(*instance.auditoria_realizacion()['circuito']['fase_rama_capturada'])
    assert abs(phase-cmath.exp(1j*math.pi/3)) < 1e-12
    # Never discard a phase before an interfering gate.
    interferes = MaquinaVTemporal(2, [('h', 0), ('h', 1), ('cz', 0, 1), ('h', 0)],
                                  inicial=(0, 0), realizacion=LatchV(CircuitoSenalesV()))
    must_fail(interferes.execute, ConexionSenalesPendiente)
    same = ReferenciaEnsayo(.25)
    reused = V3Relacional(protocol, realizacion=LatchV(CircuitoSenalesV(referencias={0: same, 1: same})))
    reused.execute()
    must_fail(reused.capture_t0, ConexionSenalesPendiente)
    assert same.calls == []
    default = ejecutar(V3Relacional(protocol, realizacion=LatchV(CircuitoSenalesV())))
    assert default['status'] == 'CONEXION_SENALES_PENDIENTE' and default['etapa'] == 'medida'
    assert default['bits_q0_lsb'] is None
    scaling = []
    for n in (2, 8, 32, 128):
        refs = {i: ReferenciaEnsayo(.25 if i % 2 == 0 else .75) for i in range(n)}
        operations = [('h', i) for i in range(n)] + [('cz', i, i+1) for i in range(n-1)]
        instance = MaquinaVTemporal(n, operations, inicial=(0,)*n,
            realizacion=LatchV(CircuitoSenalesV(referencias=refs)), reloj=lambda: 9.)
        instance.execute()
        assert all(not r.calls for r in refs.values())
        result = instance.capture_t0()
        assert result == tuple(i % 2 for i in range(n))
        audit = instance.auditoria_realizacion()['circuito']
        assert len(audit['senales_capturadas']) == n
        assert len(audit['fases_diagonales_finales']) == n-1
        assert audit['referencias_consultadas'] == n
        assert all(r.calls == [9.] for r in refs.values())
        scaling.append({'unidades': n, 'pares_locales': n,
                        'fases_finales': n-1, 'referencias_consultadas': n,
                        'nodos_relacion': audit['nodos_relacion_resueltos']})
    # Explicit deterministic periodic calibrations for a real-clock readout trial.
    # Distinct references do NOT establish statistical independence or coherence.
    r0, r1 = ReferenciaPeriodica(2*math.pi, 0), ReferenciaPeriodica(2*math.pi*math.sqrt(2), 0)
    trial = ejecutar(V3Relacional(protocol, realizacion=LatchV(
        CircuitoSenalesV(referencias={0: r0, 1: r1, 2: r0}))))
    assert trial['status'] == 'MEDIDO' and trial['bits_q0_lsb'][2] == 0
    paths = [Path(__file__), source, ROOT.parent/'circuito_senales_v.py',
             ROOT.parent/'comparador_temporal_v.py', ROOT.parent/'v_relacional.py',
             ROOT.parent/'latch_v.py', ROOT.parent/'ejecucion_v.py']
    report = {'tipo': 'VERIFICACION_V3_FASES_TERMINALES',
              'datos_sha256': hashlib.sha256(source.read_bytes()).hexdigest(),
              'ensayos_referencias_controladas': controlled,
              'fase_despues_de_relacion_binaria_verificada': True,
              'cp_terminal_verificada': True,
              'fase_no_omitida_antes_de_H': True,
              'referencia_reutilizada_rechazada_sin_leer': True,
              'escalado_familia_H_y_CZ_terminal': scaling,
              'componente_sin_referencias_no_es_ejecutor_predeterminado': default,
              'ensayo_reloj_real_con_referencias_declaradas': trial,
              'calibracion_ensayo': {'omega_0': r0.omega, 'eta_0': r0.eta,
                                     'omega_1': r1.omega, 'eta_1': r1.eta},
              'uniformidad_independencia_verificadas': False,
              'coherencia_completa_certificada': False,
              'referencia_q_consultada': False,
              'alcance': 'Las referencias controladas son entradas de ensayo, no respuestas Q. '
                         'La lectura con reloj real usa calibraciones declaradas, no un banco validado como independiente.',
              'codigo_sha256': {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}}
    (ROOT/'verificacion_v3.json').write_text(json.dumps(report, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
    print('V3: cuatro ramas, fases CZ/CP conservadas, captura unica; familia hasta 128 unidades; ensayo real:',
          trial['bits_q0_lsb'], '; independencia de referencias no certificada')


if __name__ == '__main__':
    main()
