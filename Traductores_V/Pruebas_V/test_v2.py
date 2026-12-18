"""Run the declared V2 experiment; no Q output is supplied to V."""

import argparse
import hashlib
import json
from pathlib import Path
import sys
sys.dont_write_bytecode = True
from pruebas_v import ejecutar_archivo


def main():
    root = Path(__file__).resolve().parent
    if not any(arg == '--circuito' or arg.startswith('--circuito=') for arg in sys.argv[1:]):
        sys.argv.extend(('--circuito', 'v2_compuesta:crear_circuito'))
    parser = argparse.ArgumentParser(add_help=False)
    parser.add_argument('--salida', type=Path, default=root/'resultados_v2.json')
    parser.add_argument('--circuito')
    options, _ = parser.parse_known_args()
    status = ejecutar_archivo('V2')
    if options.circuito == 'v2_compuesta:crear_circuito':
        report = json.loads(options.salida.read_text(encoding='utf-8'))
        files = [Path(__file__), *(root.parent/name for name in
                 ('v2_compuesta.py', 'vf.py', 'fourier_captura_v.py'))]
        report['codigo_sha256'].update({p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in files})
        profile_path = root/'data_v2_compuesta.json'
        report['evidencias_sha256'] = {profile_path.name: hashlib.sha256(profile_path.read_bytes()).hexdigest()}
        report['alcance'] = 'Propagacion convencional por captura comun y grafo conectado; '
        report['alcance'] += 'ninguna equivalencia con Q2 se presupone para ejecutar la maquina.'
        options.salida.write_text(json.dumps(report, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
    return status


if __name__ == '__main__':
    raise SystemExit(main())
