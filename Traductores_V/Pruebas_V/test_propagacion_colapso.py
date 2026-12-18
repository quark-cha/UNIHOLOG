"""One capture propagated through prepared relations; no Q in the V run. HL3."""

import hashlib
import importlib.util
import json
from pathlib import Path
import sys

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent))
from circuito_senales_v import CircuitoSenalesV, ConexionSenalesPendiente
from latch_v import LatchV
from propagacion_conocidos import propagar_conocidos
from v_relacional import MaquinaVTemporal, PreparacionV


def main():
    # References are small truth cases used by this test, not readout fixtures.
    compiled = propagar_conocidos(PreparacionV(3, (None, 0, 1),
        (('cnot', 0, 1), ('cnot', 1, 2), ('not', 2))))
    for value in (0, 1):
        assert compiled.resolver_captura((value, 0, 1)).salidas == (value, value, value)
    invalid = [(1, 1, 1), (1, 0), (True, 0, 1)]
    for capture in invalid:
        try:
            compiled.resolver_captura(capture)
        except ValueError:
            pass
        else:
            raise AssertionError('Captura invalida aceptada')
    source_reads = []
    def another_read():
        source_reads.append(1)
        yield 0
        yield 0
        yield 1
    try:
        compiled.resolver_captura(another_read())
    except ValueError:
        pass
    else:
        raise AssertionError('Se acepto una nueva lectura durante la propagacion')
    assert source_reads == []
    modular = propagar_conocidos(PreparacionV(5, (None,)*5,
        (('multiplicacion_modular_controlada', 4, (0, 1, 2, 3), 2, 15),)))
    for control in (0, 1):
        for word in range(16):
            capture = tuple((word >> i) & 1 for i in range(4)) + (control,)
            result = modular.resolver_captura(capture).salidas
            expected = 2*word % 15 if control and word < 15 else word
            assert sum(result[i] << i for i in range(4)) == expected
            assert result[4] == control
    controlled = []
    for t0, expected in ((.25, (0, 0)), (.75, (1, 1))):
        circuit = CircuitoSenalesV()
        calls = []
        machine = MaquinaVTemporal(2, [('h', 0), ('cnot', 0, 1)], inicial=(0, 0),
            realizacion=LatchV(circuit), reloj=lambda t=t0: calls.append(t) or t)
        machine.execute()
        assert calls == []
        try:
            machine.read()
        except RuntimeError:
            pass
        else:
            raise AssertionError('Se leyo antes del colapso')
        actual = machine.capture_t0()
        assert actual == expected and machine.capture_t0() == expected and calls == [t0]
        audit = machine.auditoria_realizacion()['circuito']
        assert audit['bits_fuente_en_t0'] == [expected[0], 0]
        assert audit['bits_salida_en_t0'] == list(expected)
        controlled.append({'t0_de_ensayo': t0, 'salida': actual, 'auditoria': audit})
    # Existing portable program, with its existing wiring: no substitute machine.
    path = ROOT.parent/'MaquinasV/par_h_cnot/v.py'
    spec = importlib.util.spec_from_file_location('programa_v_h_cnot', path)
    program = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(program)
    machine = program.construir(LatchV(CircuitoSenalesV()))
    actual = program.medir(machine)
    assert actual[0] == actual[1]
    assert program.salida_clasica(machine) == actual
    audit = machine.auditoria_realizacion()['circuito']
    assert actual == tuple(audit['bits_salida_en_t0'])
    # Never push collapse across an intervening H to bypass a missing coupling.
    unfinished = MaquinaVTemporal(2, [('h', 0), ('cnot', 0, 1), ('h', 0)],
                                  inicial=(0, 0), realizacion=LatchV(CircuitoSenalesV()))
    try:
        unfinished.execute()
    except ConexionSenalesPendiente:
        pass
    else:
        raise AssertionError('Se movio la captura a traves de H')
    files = [Path(__file__), ROOT.parent/'propagacion_conocidos.py',
             ROOT.parent/'circuito_senales_v.py', ROOT.parent/'latch_v.py', path]
    report = {'tipo': 'PROPAGACION_DE_UNA_CAPTURA',
              'casos_relacion_compuesta': 2, 'casos_modulares_de_relaciones': 32,
              'capturas_invalidas_rechazadas': 3,
              'fuente_lazy_rechazada_sin_leerla': True,
              'ensayos_reloj_controlado': controlled,
              'ejecucion_programa_existente': {'programa': str(path.relative_to(ROOT.parent)),
                                              'bits': actual, 't0': machine.instante_medida(),
                                              'auditoria': audit},
              'medidas_por_preparacion': 1, 'referencia_q_consultada': False,
              'uniformidad_independencia_verificadas': False,
              'codigo_sha256': {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in files}}
    (ROOT/'resultados_propagacion_colapso.json').write_text(json.dumps(report, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
    print('Propagacion: 2 casos compuestos, 32 modulares, 2 relojes de ensayo y H-CNOT existente medido:', actual)


if __name__ == '__main__':
    main()
