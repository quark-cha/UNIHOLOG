"""Verificaciones de estado del laboratorio V4. Victor Estrada Diaz, HL3.
https://estradad.es/licencia.php
"""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from canal_v4_laboratorio import Emisor, Receptor, Rechazo, HEADER, provisionar


class EstadoCanal(unittest.TestCase):
    def setUp(self):
        self.clave = provisionar(4096)
        self.tx = Emisor(*self.clave)
        self.rx = Receptor(*self.clave)

    def test_reserva_no_se_recupera_tras_fallo(self):
        with patch('canal_v4_laboratorio.transformar_v4', side_effect=RuntimeError):
            with self.assertRaises(RuntimeError):
                self.tx.sellar(b'abc')
        paquete = self.tx.sellar(b'def')
        self.assertEqual(HEADER.unpack_from(paquete)[2], 35)
        self.assertEqual(self.rx.abrir(paquete), b'def')

    def test_repeticion_concurrente_solo_entrega_una(self):
        paquete = self.tx.sellar(b'unico')
        def abrir(_):
            try:
                return self.rx.abrir(paquete)
            except Rechazo:
                return None
        with ThreadPoolExecutor(max_workers=16) as grupo:
            respuestas = list(grupo.map(abrir, range(32)))
        self.assertEqual(respuestas.count(b'unico'), 1)
        self.assertEqual(respuestas.count(None), 31)

    def test_autenticacion_precede_circuito_y_estado(self):
        paquete = bytearray(self.tx.sellar(b'secreto ficticio'))
        paquete[-1] ^= 1
        with patch('canal_v4_laboratorio.transformar_v4') as circuito:
            with self.assertRaises(Rechazo):
                self.rx.abrir(bytes(paquete))
            circuito.assert_not_called()
        self.assertEqual(self.rx.intervalos, [])

    def test_fallo_descifrado_no_permite_repetir(self):
        paquete = self.tx.sellar(b'abc')
        with patch('canal_v4_laboratorio.transformar_v4', side_effect=RuntimeError):
            with self.assertRaises(RuntimeError):
                self.rx.abrir(paquete)
        with self.assertRaises(Rechazo):
            self.rx.abrir(paquete)

    def test_adyacentes_y_fuera_de_orden(self):
        paquetes = [self.tx.sellar(datos) for datos in (b'', b'abc', b'xyz')]
        self.assertEqual([self.rx.abrir(paquetes[i]) for i in (2, 0, 1)],
                         [b'xyz', b'', b'abc'])

    def test_todos_los_prefijos_truncados(self):
        paquete = self.tx.sellar(b'abc')
        for n in range(len(paquete)):
            with self.assertRaises(Rechazo):
                self.rx.abrir(paquete[:n])
        self.assertEqual(self.rx.intervalos, [])


if __name__ == '__main__':
    unittest.main()
