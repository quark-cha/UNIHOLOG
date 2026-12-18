"""Recuperacion por circuito inverso antes de medir. Codigo HL3."""

import itertools
import json
from pathlib import Path
import sys
import unittest

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from v4 import V4, invertir_circuito


class InversionV4(unittest.TestCase):
    casos = 0

    def recuperar(self, inicial, operaciones):
        inversa = invertir_circuito(len(inicial), operaciones)
        maquina = V4(len(inicial), (*operaciones, *inversa), inicial=inicial,
                     reloj=lambda: .375)
        maquina.execute()
        with self.assertRaises(RuntimeError):
            maquina.read()
        self.assertEqual(maquina.capture_t0(), inicial)
        self.assertEqual(maquina.auditoria_realizacion()['capturas'], 1)
        type(self).casos += 1

    def test_senales_locales(self):
        for valor in (0, 1):
            for angulo in (-2.3, -.7, 0., .4, 1.9):
                self.recuperar((valor,), (('h', 0), ('fase', 0, angulo),
                                         ('rx', 0, .3), ('rz', 0, -.8), ('h', 0)))

    def test_red_reversible_binaria(self):
        ops = (('cnot', 0, 1), ('toffoli', 0, 1, 2), ('not', 1), ('swap', 1, 2))
        for entrada in itertools.product((0, 1), repeat=3):
            self.recuperar(entrada, ops)

    def test_modular_dominio_extendido(self):
        ops = (('multiplicacion_modular_controlada', 4, (0, 1, 2, 3), 2, 15),)
        for control in (0, 1):
            for numero in range(16):
                entrada = tuple((numero >> i) & 1 for i in range(4)) + (control,)
                self.recuperar(entrada, ops)

    def test_fases_controladas(self):
        ops = (('cz', 0, 1), ('cp', 0, 1, .37))
        for entrada in itertools.product((0, 1), repeat=2):
            self.recuperar(entrada, ops)

    def test_fourier_se_compila_antes_de_invertir(self):
        inverse = invertir_circuito(3, (('fourier_inversa', 0, 1, 2),))
        self.assertEqual(len(inverse), 7)
        self.assertEqual(inverse[0], ('h', 2))
        self.assertEqual(inverse[-1], ('swap', 0, 2))
        # Comprobacion de compilacion; no declara ejecutado el acoplamiento.

    def test_no_invierte_and_destructiva(self):
        with self.assertRaisesRegex(ValueError, 'no tiene inversa'):
            invertir_circuito(2, (('and', 0, 1),))

    def test_valida_antes_de_invertir(self):
        for operaciones in ((('h', 2),), (('cnot', 0, 0),), (('fase', 0, float('nan')),)):
            with self.assertRaises(ValueError):
                invertir_circuito(2, operaciones)


if __name__ == '__main__':
    result = unittest.TextTestRunner(verbosity=2).run(
        unittest.defaultTestLoader.loadTestsFromTestCase(InversionV4))
    report = {'pruebas': result.testsRun, 'correcto': result.wasSuccessful(),
              'casos_recuperacion': InversionV4.casos,
              'alcance': 'circuito e inversa antes de una unica captura; no protocolo criptografico'}
    (ROOT/'Pruebas_V/resultados_inversion_v4.json').write_text(
        json.dumps(report, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
    sys.exit(0 if result.wasSuccessful() else 1)
