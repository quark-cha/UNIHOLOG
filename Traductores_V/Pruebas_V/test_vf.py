"""Vf receives Q_vbit connections and fixes them only at its trigger. HL3."""

from pathlib import Path
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from fourier_captura_v import transformar_captura
from operaciones_senales import Bloque
from propagacion_conocidos import propagar_conocidos
from v_relacional import PreparacionV
from vf import QvbitsVf, Vf


def entradas_directas(width, source):
    graph = propagar_conocidos(PreparacionV(width, (None,) * width, ()))
    return QvbitsVf(graph, tuple(range(width)), source)


class VfTest(unittest.TestCase):
    def test_preparacion_no_evalua_senales_ni_lee_qvbits(self):
        reads = []
        ports = entradas_directas(8, lambda t: reads.append(t) or (0,) * 8)
        module = Vf(8)
        with patch.object(Bloque, 'transformar_par', side_effect=AssertionError('Evaluacion previa')):
            self.assertIsNone(module.preparar(ports))
        self.assertEqual(reads, [])
        with self.assertRaises(RuntimeError):
            module.leer_salida()
        with self.assertRaises(RuntimeError):
            module.preparar(ports)
        with self.assertRaises(ValueError):
            Vf(2).preparar((0, 1))

    def test_disparo_exterior_colapsa_una_vez_y_cachea_salida(self):
        reads = []
        captured = (1, 0, 1, 0)
        module = Vf(4)
        module.preparar(entradas_directas(4, lambda t: reads.append(t) or captured))
        self.assertEqual(reads, [])
        output = module.colapsar(t0=12.25)
        self.assertEqual(output.t0, 12.25)
        self.assertEqual(output.entradas, captured)
        self.assertEqual(output.senales, transformar_captura(captured))
        with patch.object(Bloque, 'transformar_par', side_effect=AssertionError('Segunda ejecucion')):
            self.assertIs(module.colapsar(t0=12.25), output)
            self.assertIs(module.leer_salida(), output)
        self.assertEqual(reads, [12.25])
        with self.assertRaises(RuntimeError):
            module.colapsar(t0=13)
        self.assertEqual(reads, [12.25])

    def test_colapso_invalido_no_relee_y_no_consume_generadores_lazy(self):
        for invalid in ([0, 1], (None, 0), (0,), (True, 0)):
            with self.subTest(invalid=invalid):
                reads = []
                module = Vf(2)
                module.preparar(entradas_directas(2, lambda t: reads.append(t) or invalid))
                self.assertEqual(reads, [])
                with self.assertRaises(ValueError):
                    module.colapsar(t0=5)
                with self.assertRaises(RuntimeError):
                    module.colapsar(t0=5)
                self.assertEqual(reads, [5])
        lazy_reads = []

        def lazy():
            lazy_reads.append(1)
            yield 0
            yield 1

        module = Vf(2)
        module.preparar(entradas_directas(2, lambda t: lazy()))
        with self.assertRaises(ValueError):
            module.colapsar(t0=5)
        self.assertEqual(lazy_reads, [])

    def test_modulos_comparten_disparo_y_captura_exterior(self):
        physical_reads, cache = [], {}

        def common_input(t0):
            if t0 not in cache:
                physical_reads.append(t0)
                cache[t0] = (1, 0)
            return cache[t0]

        a, b = Vf(2), Vf(2)
        a.preparar(entradas_directas(2, common_input))
        b.preparar(entradas_directas(2, common_input))
        self.assertEqual(physical_reads, [])
        first, second = a.colapsar(t0=.75), b.colapsar(t0=.75)
        self.assertEqual(first, second)
        self.assertEqual(physical_reads, [.75])

    def test_distintos_anchos_sin_dependencia_de_v2(self):
        for width in (1, 2, 4, 8, 10, 32):
            with self.subTest(width=width):
                reads = []
                captured = tuple(i % 2 for i in range(width))
                module = Vf(width)
                module.preparar(entradas_directas(width, lambda t: reads.append(t) or captured))
                self.assertEqual(reads, [])
                output = module.colapsar(t0=3.5)
                self.assertEqual(output.senales, transformar_captura(captured))
                self.assertEqual(output.t0, 3.5)
                self.assertEqual(reads, [3.5])

    def test_relaciones_compartidas_se_resuelven_despues_del_disparo(self):
        graph = propagar_conocidos(PreparacionV(3, (None, 0, 1),
            (('cnot', 0, 1), ('not', 2))))
        capture, reads = (1, 0, 1), []
        source = lambda t: reads.append(t) or capture
        module = Vf(2)
        module.preparar(QvbitsVf(graph, (0, 1), source))
        self.assertEqual(reads, [])
        output = module.colapsar(t0=4.5)
        self.assertIs(output.conexion.relaciones, graph)
        self.assertIs(output.conexion.captura, capture)
        self.assertEqual(output.resolucion.salidas, (1, 1, 0))
        self.assertEqual(output.entradas, (1, 1))
        self.assertEqual(output.senales, transformar_captura((1, 1)))
        self.assertEqual(graph.puertos[0], graph.puertos[1])
        self.assertIs(module.colapsar(t0=4.5), output)
        self.assertEqual(reads, [4.5])


if __name__ == '__main__':
    unittest.main()
