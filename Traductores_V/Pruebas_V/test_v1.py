"""Run the declared V1 experiment; data and results are relative to this file."""

import sys
sys.dont_write_bytecode = True
from pruebas_v import ejecutar_archivo


if __name__ == '__main__':
    raise SystemExit(ejecutar_archivo('V1'))
