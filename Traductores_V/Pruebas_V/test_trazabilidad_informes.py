"""Reject stale or missing code fingerprints before loading a Q reference. HL3."""

import json
from pathlib import Path
import sys

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from comparar_resultados import comprobar_codigo


def main():
    rejected = 0
    for report in ({}, {'codigo_sha256': {}}, {'codigo_sha256': {'v_relacional.py': '0'*64}}):
        try:
            comprobar_codigo(report)
        except ValueError:
            rejected += 1
        else:
            raise AssertionError('Informe sin trazabilidad aceptado')
    for kind in ('v1', 'v2', 'v3'):
        comprobar_codigo(json.loads((ROOT/('resultados_'+kind+'.json')).read_text(encoding='utf-8')))
    assert not any(name in sys.modules for name in ('qiskit', 'q1_v1', 'q2_v2', 'q3'))
    assert rejected == 3
    print('Trazabilidad: tres informes invalidos rechazados y tres actuales aceptados; Q no cargado')


if __name__ == '__main__':
    main()
