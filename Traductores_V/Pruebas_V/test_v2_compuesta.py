"""Test one-trigger modular/Vf composition, without a Q reference. HL3."""

import ast
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from latch_v import LatchV
from v2_compuesta import CircuitoV2Compuesto
from v_relacional import V2Relacional
from vf import Vf
from fourier_captura_v import transformar_cableado_capturado


class ReferenciaContada:
    def __init__(self, value):
        self.value = value
        self.calls = []

    def valor(self, t0):
        self.calls.append(t0)
        return self.value


class V2CompuestaTest(unittest.TestCase):
    def test_relaciones_se_propagan_en_una_captura_comun(self):
        for n in (15, 21):
            for exponent in (0, 1, 3, 7):
                with self.subTest(n=n, exponent=exponent):
                    b, m = n.bit_length(), 2 * n.bit_length()
                    refs = {b+i: ReferenciaContada(.75 if (exponent >> i) & 1 else .25)
                            for i in range(m)}
                    clocks = []
                    machine = V2Relacional(n, 2,
                        realizacion=LatchV(CircuitoV2Compuesto(referencias=refs)),
                        reloj=lambda: clocks.append(3.5) or 3.5)
                    machine.execute()
                    self.assertEqual(clocks, [])
                    self.assertTrue(all(ref.calls == [] for ref in refs.values()))
                    with self.assertRaises(RuntimeError):
                        machine.read()
                    bits = machine.capture_t0()
                    self.assertEqual(clocks, [3.5])
                    self.assertTrue(all(ref.calls == [3.5] for ref in refs.values()))
                    self.assertEqual(sum(value << i for i, value in enumerate(bits[:b])),
                                     pow(2, exponent, n))
                    self.assertEqual(machine.valor_control(), exponent)
                    self.assertEqual(machine.read(), bits)
                    self.assertEqual(machine.capture_t0(), bits)
                    self.assertEqual(clocks, [3.5])
                    audit = machine.auditoria_realizacion()['circuito']
                    self.assertEqual(audit['t0'], audit['t0_Vf'])
                    self.assertEqual(audit['evaluaciones_del_grafo'], 1)
                    self.assertEqual(len(audit['valores_nodos_en_t0']), audit['nodos_modulares'])
                    work = pow(2, exponent, n)
                    expected_modular = tuple((work >> i) & 1 for i in range(b)) + audit['bits_fuente'][b:]
                    self.assertEqual(audit['bits_modulares'], expected_modular)
                    self.assertEqual(audit['consultas_referencias'], m)
                    self.assertFalse(audit['Q_consultado'])

    def test_regresion_214_sin_lectura_anticipada_ni_resolucion_duplicada(self):
        received = []
        original = Vf.preparar

        def inspect(module, entrada):
            received.append(entrada)
            return original(module, entrada)

        refs = {4+i: ReferenciaContada(.75 if (214 >> i) & 1 else .25) for i in range(8)}
        machine = V2Relacional(15, 2,
            realizacion=LatchV(CircuitoV2Compuesto(referencias=refs)), reloj=lambda: 3.5)
        with patch.object(Vf, 'preparar', new=inspect), patch(
                'vf.transformar_cableado_capturado', wraps=transformar_cableado_capturado) as transform:
            machine.execute()
            self.assertTrue(all(ref.calls == [] for ref in refs.values()))
            transform.assert_not_called()
            bits = machine.capture_t0()
            transform.assert_called_once()
        self.assertEqual(len(received), 1)
        entrada = received[0]
        self.assertEqual(entrada.puertos, tuple(range(4, 12)))
        self.assertTrue(any(node[0] == 'modular_controlada' for node in entrada.relaciones.nodos))
        self.assertFalse(hasattr(entrada, 'captura'))
        self.assertTrue(callable(entrada.capturar_en_t0))
        self.assertTrue(all(ref.calls == [3.5] for ref in refs.values()))
        self.assertEqual(machine.valor_control(), 214)
        self.assertEqual(machine.capture_t0(), bits)
        audit = machine.auditoria_realizacion()['circuito']
        self.assertEqual(audit['evaluaciones_del_grafo'], 1)
        self.assertEqual(audit['bits_modulares'][:4], (0, 0, 1, 0))

    def test_no_inventa_perfil_de_lectura(self):
        for refs in ({}, {i: ReferenciaContada(.25) for i in range(4, 11)}):
            machine = V2Relacional(15, 2,
                realizacion=LatchV(CircuitoV2Compuesto(referencias=refs)))
            with self.assertRaises(ValueError):
                machine.execute()

    def test_no_reutiliza_fuente_en_puertos_declarados_separados(self):
        ref = ReferenciaContada(.25)
        machine = V2Relacional(15, 2,
            realizacion=LatchV(CircuitoV2Compuesto(referencias={i: ref for i in range(4, 12)})))
        with self.assertRaises(ValueError):
            machine.execute()
        self.assertEqual(ref.calls, [])

    def test_disparo_fallido_no_reconsulta_fuentes(self):
        refs = {i: ReferenciaContada(2 if i == 4 else .25) for i in range(4, 12)}
        machine = V2Relacional(15, 2,
            realizacion=LatchV(CircuitoV2Compuesto(referencias=refs)), reloj=lambda: 1.)
        machine.execute()
        with self.assertRaises(ValueError):
            machine.capture_t0()
        with self.assertRaises(RuntimeError):
            machine.capture_t0()
        self.assertTrue(all(ref.calls == [1.] for ref in refs.values()))

    def test_nucleo_sin_importaciones_estadisticas_ni_q(self):
        root = Path(__file__).resolve().parents[1]
        forbidden = {'random', 'secrets', 'statistics', 'numpy', 'scipy', 'qiskit'}
        for name in ('v2_compuesta.py', 'vf.py', 'fourier_captura_v.py',
                     'comparador_temporal_v.py', 'latch_v.py', 'v_relacional.py',
                     'operaciones_senales.py', 'propagacion_conocidos.py'):
            with self.subTest(name=name):
                tree = ast.parse((root/name).read_text(encoding='utf-8-sig'))
                for node in ast.walk(tree):
                    if isinstance(node, ast.Import):
                        modules = [alias.name for alias in node.names]
                    elif isinstance(node, ast.ImportFrom):
                        modules = [node.module or '']
                    else:
                        continue
                    self.assertFalse(forbidden.intersection(m.split('.')[0] for m in modules))


if __name__ == '__main__':
    unittest.main()
