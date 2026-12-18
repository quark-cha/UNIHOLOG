"""Abrir el laboratorio local. Victor Estrada Diaz, HL3.
https://estradad.es/licencia.php
"""
import multiprocessing
from canal_v4_interactivo import interfaz

if __name__ == '__main__':
    multiprocessing.freeze_support()
    interfaz()
