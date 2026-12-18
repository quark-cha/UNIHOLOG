"""Installed modular wiring followed by Fourier on captured bits. HL3.

Deliberately tests the boundary of this component, not Q2 equivalence.
"""

from dataclasses import replace
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from fourier_captura_v import conectar_captura_modular_fourier
from v_relacional import V2Relacional


def preparar(n, a):
    machine = V2Relacional(n, a)
    machine.execute()
    return machine, machine.preparacion()


class ConexionCapturadaV2Test(unittest.TestCase):
    def test_planes_instalados_y_entradas_intermedias(self):
        for n, a in ((15, 2), (21, 2)):
            machine, plan = preparar(n, a)
            b, m = n.bit_length(), 2 * n.bit_length()
            for exponent in (0, 1, 3, (1 << m) - 1, *(1 << j for j in range(m))):
                with self.subTest(n=n, exponent=exponent):
                    capture = (1,) + (0,) * (b - 1) + tuple(
                        (exponent >> i) & 1 for i in range(m))
                    result = conectar_captura_modular_fourier(plan, capture)
                    self.assertEqual(sum(bit << i for i, bit in
                                         enumerate(result.salida_modular[:b])), pow(a, exponent, n))
                    self.assertEqual(result.salida_modular[b:], capture[b:])
                    self.assertEqual(len(result.senales_fourier), m)
                    self.assertEqual(result.operaciones_fourier, m + m * (m - 1) // 2 + m // 2)
                    self.assertLessEqual(result.nodos_modulares, 2 + m + m * (b + 1))
            # The actual machine is not falsely marked measured by a component test.
            self.assertEqual(machine.estado_observado(), ('@',) * plan.unidades)

    def test_limite_bits_solamente_no_transportan_relacion_modular(self):
        _, plan_a2 = preparar(15, 2)
        _, plan_a4 = preparar(15, 4)
        capture = (1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0)
        a2 = conectar_captura_modular_fourier(plan_a2, capture)
        a4 = conectar_captura_modular_fourier(plan_a4, capture)
        self.assertNotEqual(a2.salida_modular[:4], a4.salida_modular[:4])
        self.assertEqual(a2.senales_fourier, a4.senales_fourier)
        # This is evidence about this connection, not a refutation of V.

    def test_rechaza_plan_incompleto_y_entradas_incorrectas(self):
        _, plan = preparar(15, 2)
        capture = (1,) + (0,) * 11
        with self.assertRaises(ValueError):
            conectar_captura_modular_fourier(replace(plan, operaciones=plan.operaciones[:-1]), capture)
        for invalid in (list(capture), capture[:-1], (0,) * 12):
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                conectar_captura_modular_fourier(plan, invalid)


if __name__ == '__main__':
    unittest.main()
