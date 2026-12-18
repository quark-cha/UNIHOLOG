"""Test the external task checker without preparing or measuring V. HL3."""

from pathlib import Path
import sys
import unittest

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent))
from comparar_tareas_v import evaluate_readout
from ejecutar_tareas_conocidas_v import classical_decoder, no_q_engine

factors_from_readout = classical_decoder(ROOT.parents[2]/'DEMUESTRA/comparacion/q2_v2.py')


class TaskTests(unittest.TestCase):
    def test_no_q_engine_is_loaded(self):
        no_q_engine()

    def test_known_useful_readouts(self):
        for n, measured, factors in ((15, 64, [3, 5]), (21, 171, [3, 7])):
            row = evaluate_readout(n, 2, measured, factors_from_readout)
            self.assertEqual(row['estado_tarea'], 'FACTORES_VERIFICADOS')
            self.assertEqual(row['resultado']['factors'], factors)

    def test_unhelpful_readouts_do_not_receive_fabricated_factors(self):
        for n, value in ((15, 0), (15, 60), (21, 60)):
            row = evaluate_readout(n, 2, value, factors_from_readout)
            self.assertIsNone(row['resultado'])
            self.assertEqual(row['estado_tarea'], 'SIN_FACTORES_CON_ESTE_POSPROCESADO')

    def test_reject_invalid_readout_and_factors(self):
        for value in (-1, 256, True):
            with self.assertRaises(ValueError):
                evaluate_readout(15, 2, value, factors_from_readout)
        with self.assertRaises(ValueError):
            evaluate_readout(15, 2, 64, lambda *args: {'factors': [2, 7]})


if __name__ == '__main__':
    unittest.main()
