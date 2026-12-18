"""Run the explicit V3 protocol and request one final capture."""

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
        sys.argv.extend(('--circuito', 'v3_diferida:crear_circuito'))
    parser = argparse.ArgumentParser(add_help=False)
    parser.add_argument('--salida', type=Path, default=root/'resultados_v3.json')
    parser.add_argument('--circuito')
    options, _ = parser.parse_known_args()
    status = ejecutar_archivo('V3')
    if options.circuito == 'v3_diferida:crear_circuito':
        report = json.loads(options.salida.read_text(encoding='utf-8'))
        files = [Path(__file__), root.parent/'v3_diferida.py']
        report['codigo_sha256'].update({p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in files})
        profile = root/'data_v3_lectura.json'
        report['evidencias_sha256'] = {profile.name: hashlib.sha256(profile.read_bytes()).hexdigest()}
        report['alcance'] = 'Conexiones y constantes preparadas; calculo y lectura dentro del disparo exterior comun.'
        options.salida.write_text(json.dumps(report, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
    return status


if __name__ == '__main__':
    raise SystemExit(main())
