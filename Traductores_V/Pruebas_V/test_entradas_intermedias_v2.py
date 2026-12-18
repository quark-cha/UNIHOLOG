"""Common input capture and fan-out through V modules. HL3.

Component tests only: these do not certify the complete V2 Fourier path.
"""

from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from propagacion_conocidos import propagar_conocidos
from v_relacional import PreparacionV


class EntradasIntermediasV2(unittest.TestCase):
    def test_misma_captura_alimenta_tres_etapas(self):
        # Ports 0 and 1 are common inputs, including direct intermediate feeds.
        va = (('cnot', 0, 2),)
        vb = (('cnot', 2, 3), ('cnot', 1, 3))
        vc = (('cnot', 3, 4), ('cnot', 0, 4), ('cnot', 1, 4))
        plan = PreparacionV(5, (None, None, 0, 0, 0), va + vb + vc)
        circuit = propagar_conocidos(plan)
        self.assertEqual(circuit.salidas_conocidas[:2], (None, None))
        for a, b in ((0, 0), (0, 1), (1, 0), (1, 1)):
            with self.subTest(a=a, b=b):
                capture = (a, b, 0, 0, 0)
                result = circuit.resolver_captura(capture)
                self.assertEqual(result.salidas, (a, b, a, a ^ b, 0))
                self.assertEqual(circuit.resolver_captura(capture), result)

    def test_controles_intermedios_en_cadena_modular(self):
        work = (0, 1, 2, 3)
        operations = tuple(('multiplicacion_modular_controlada', control,
                            work, multiplier, 15)
                           for control, multiplier in ((4, 2), (5, 4), (6, 2)))
        circuit = propagar_conocidos(PreparacionV(7, (1, 0, 0, 0, None, None, None),
                                                operations))
        for controls in ((0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1),
                         (1, 1, 0), (1, 0, 1), (0, 1, 1), (1, 1, 1)):
            with self.subTest(controls=controls):
                result = circuit.resolver_captura((1, 0, 0, 0) + controls)
                expected = 1
                for control, multiplier in zip(controls, (2, 4, 2)):
                    if control:
                        expected = expected * multiplier % 15
                actual = sum(result.salidas[i] << i for i in work)
                self.assertEqual(actual, expected)
                self.assertEqual(result.salidas[4:], controls)

    def test_no_reconsulta_entradas_durante_propagacion(self):
        circuit = propagar_conocidos(PreparacionV(2, (None, None), (('cnot', 0, 1),)))
        reads = []

        def source():
            reads.append('lectura adicional')
            yield 0
            yield 1

        with self.assertRaises(ValueError):
            circuit.resolver_captura(source())
        self.assertEqual(reads, [])


if __name__ == '__main__':
    unittest.main()
