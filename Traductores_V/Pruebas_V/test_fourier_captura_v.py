"""Inverse-Fourier component tests, not complete V2 equivalence. HL3."""

import cmath
import math
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from fourier_captura_v import transformar_captura


class FourierCapturaV(unittest.TestCase):
    def test_fases_de_salida_sin_tabla_conjunta(self):
        # A few prescribed words per width, not an enumeration of states.
        for width in (1, 2, 4, 8, 10, 32):
            for word in (0, 1, (1 << width) - 1):
                with self.subTest(width=width, word=word):
                    bits = tuple((word >> i) & 1 for i in range(width))
                    pairs = transformar_captura(bits)
                    self.assertEqual(len(pairs), width)
                    for port, (s0, s1) in enumerate(pairs):
                        # LSB-first inverse DFT: relative phase of output bit j.
                        denominator = 1 << (width - port)
                        phase = -math.tau * (word % denominator) / denominator
                        self.assertAlmostEqual(abs(s0)**2 + abs(s1)**2, 1)
                        self.assertLess(abs(s1 / s0 - cmath.exp(1j * phase)), 1e-11)

    def test_rechaza_fuentes_y_capturas_invalidas(self):
        for value in ([], (), (None,), (True,), (2,), [0, 1]):
            with self.subTest(value=value), self.assertRaises(ValueError):
                transformar_captura(value)
        reads = []

        def source():
            reads.append(1)
            yield 0

        with self.assertRaises(ValueError):
            transformar_captura(source())
        self.assertEqual(reads, [])


if __name__ == '__main__':
    unittest.main()
