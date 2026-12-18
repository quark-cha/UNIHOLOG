"""Construction-rule tests, not a comparison with Q. HL3."""

import ast
import math
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from circuito_senales_v import ConexionSenalesPendiente
from latch_v import LatchV
from operaciones_senales import Bloque
from test_v2_compuesta import ReferenciaContada
from v3_diferida import CircuitoV3Diferido
from v_relacional import V3Relacional


SPEC = {'qubits': 3, 'preparation': 'zero', 'bit_order': 'q0_lsb',
        'gates': [{'name': 'h', 'qubits': [0]}, {'name': 'h', 'qubits': [1]},
                  {'name': 'cz', 'qubits': [0, 1]},
                  {'name': 'rz', 'qubits': [2], 'angle': math.pi/2}]}


class V3DiferidaTest(unittest.TestCase):
    def machine(self, values=(.25, .75, .25)):
        refs = {i: ReferenciaContada(v) for i, v in enumerate(values)}
        clocks = []
        circuit = CircuitoV3Diferido(referencias=refs)
        machine = V3Relacional(SPEC, realizacion=LatchV(circuit),
                              reloj=lambda: clocks.append(17.) or 17.)
        return machine, circuit, refs, clocks

    def test_preparacion_sin_evaluar_y_un_disparo_comun(self):
        machine, circuit, refs, clocks = self.machine()
        with patch.object(Bloque, 'transformar_par', side_effect=AssertionError('Lectura anticipada')):
            machine.execute()
        self.assertEqual(clocks, [])
        self.assertTrue(all(ref.calls == [] for ref in refs.values()))
        self.assertEqual(machine.estado_observado(), ('@', '@', '@'))
        for read in (machine.read, circuit.leer_captura, circuit.auditoria):
            with self.assertRaises(RuntimeError):
                read()
        bits = machine.capture_t0()
        self.assertEqual(bits, (0, 1, 0))
        self.assertEqual(machine.capture_t0(), bits)
        self.assertEqual(machine.read(), bits)
        self.assertEqual(clocks, [17.])
        self.assertTrue(all(ref.calls == [17.] for ref in refs.values()))
        audit = circuit.auditoria()
        self.assertEqual(audit['t0'], 17.)
        self.assertEqual(audit['evaluaciones_del_circuito'], 1)
        self.assertEqual(audit['relojes_internos'], 0)
        self.assertEqual(audit['lecturas_adicionales_en_propagacion'], 0)
        self.assertFalse(audit['tabla_amplitudes_conjuntas'])

    def test_cuatro_entradas_controladas_conservan_fase_terminal(self):
        for b0 in (0, 1):
            for b1 in (0, 1):
                with self.subTest(b0=b0, b1=b1):
                    machine, circuit, _, _ = self.machine((.75 if b0 else .25, .75 if b1 else .25, .25))
                    machine.execute()
                    self.assertEqual(machine.capture_t0(), (b0, b1, 0))
                    phase = complex(*circuit.auditoria()['fase_rama_capturada'])
                    expected = (-1)**(b0*b1)*complex(math.cos(-math.pi/4), math.sin(-math.pi/4))
                    self.assertAlmostEqual(abs(phase-expected), 0.)

    def test_fallo_no_permite_nuevo_disparo_ni_relectura(self):
        machine, circuit, refs, clocks = self.machine((2., .25, .25))
        machine.execute()
        with self.assertRaises(ValueError):
            machine.capture_t0()
        with self.assertRaises(RuntimeError):
            machine.capture_t0()
        with self.assertRaises(RuntimeError):
            circuit.leer_captura()
        self.assertEqual(clocks, [17.])
        self.assertTrue(all(ref.calls == [17.] for ref in refs.values()))

    def test_perfil_incompleto_no_se_sustituye_por_sorteo(self):
        ref = ReferenciaContada(.25)
        machine = V3Relacional(SPEC, realizacion=LatchV(CircuitoV3Diferido(referencias={0: ref})))
        with self.assertRaises(ValueError):
            machine.execute()
        self.assertEqual(ref.calls, [])

    def test_no_declara_fuentes_separadas_usando_el_mismo_objeto(self):
        ref = ReferenciaContada(.25)
        machine = V3Relacional(SPEC, realizacion=LatchV(
            CircuitoV3Diferido(referencias={i: ref for i in range(3)})), reloj=lambda: 17.)
        machine.execute()
        with self.assertRaises(ConexionSenalesPendiente):
            machine.capture_t0()
        self.assertEqual(ref.calls, [])

    def test_misma_entrada_y_disparo_dan_misma_salida_sin_sorteo(self):
        outputs = []
        for _ in range(2):
            machine, circuit, _, _ = self.machine()
            machine.execute()
            outputs.append(machine.capture_t0())
            report = circuit.auditoria()
            report['bits_salida_en_t0'][0] = 9
            self.assertNotEqual(circuit.auditoria()['bits_salida_en_t0'][0], 9)
        self.assertEqual(outputs[0], outputs[1])

    def test_nucleos_v2_v3_sin_importaciones_aleatorias_estadisticas_o_q(self):
        root = Path(__file__).resolve().parents[1]
        forbidden = {'random', 'secrets', 'statistics', 'numpy', 'scipy', 'qiskit',
                     'comparar_resultados', 'comparar_v2_compuesta'}
        for name in ('v2_compuesta.py', 'vf.py', 'fourier_captura_v.py',
                     'v3_diferida.py', 'circuito_senales_v.py', 'comparador_temporal_v.py',
                     'latch_v.py', 'v_relacional.py', 'operaciones_senales.py',
                     'propagacion_conocidos.py', 'protocolo_q3.py'):
            tree = ast.parse((root/name).read_text(encoding='utf-8-sig'))
            if name == 'protocolo_q3.py':
                # Optional design generation is not the execution/validation path.
                tree.body = [node for node in tree.body if not (
                    isinstance(node, ast.FunctionDef) and node.name == 'make_circuit')]
            for node in ast.walk(tree):
                modules = ([alias.name for alias in node.names] if isinstance(node, ast.Import)
                           else [node.module or ''] if isinstance(node, ast.ImportFrom) else [])
                self.assertFalse(forbidden.intersection(m.split('.')[0] for m in modules), name)

    def test_generacion_opcional_de_diseno_no_interviene_en_v3(self):
        with patch('protocolo_q3.make_circuit', side_effect=AssertionError('No generar otro circuito')):
            machine, _, _, _ = self.machine()
            machine.execute()
            self.assertEqual(machine.capture_t0(), (0, 1, 0))


if __name__ == '__main__':
    unittest.main()
