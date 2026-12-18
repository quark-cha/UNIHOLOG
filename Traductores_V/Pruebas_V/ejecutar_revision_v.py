"""Run local tests in order: baseline/V1, V2, V3, then Q comparison. HL3."""

import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import subprocess
import sys

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--hasta', choices=('V2', 'V3'), default='V2',
                        help='V3 solo se ejecuta si V2 tiene todas sus capturas completas')
    args = parser.parse_args()
    jobs = [
        ('control_trabajo_v2_v3.py', (0,)),
        ('test_puertas_v.py', (0,)),
        ('test_propagacion_conocidos.py', (0,)),
        ('test_relaciones_senales.py', (0,)),
        ('test_comparador_temporal.py', (0,)),
        ('test_propagacion_colapso.py', (0,)),
        ('test_v1.py', (0,)),
        ('analizar_complejidad_v1.py', (0,)),
        ('verificar_v2.py', (0,)),
        ('verificar_puente_v2.py', (0,)),
        ('verificar_precondicion_vf.py', (0,)),
        ('verificar_conexion_capturada_v2.py', (0,)),
        ('test_v2_compuesta.py', (0,)),
        ('ejecutar_v2_compuesta.py', (0,)),
        ('test_v2.py', (0,)),
        ('verificar_v3.py', (0,)),
        ('test_v3.py', (0,)),
        ('auditar_reglas_v2_v3.py', (0,)),
        ('test_trazabilidad_informes.py', (0,)),
        ('comparar_resultados.py', (0,)),
        ('comparar_v2_compuesta.py', (0,)),
        ('asentar_v1.py', (0,)),
        ('control_trabajo_v2_v3.py', (0,)),
    ]
    rows, passed, skipped = [], True, []
    for name, expected in jobs:
        if name in ('verificar_v3.py', 'test_v3.py', 'auditar_reglas_v2_v3.py'):
            v2 = json.loads((ROOT/'resultados_v2.json').read_text(encoding='utf-8'))['resumen']
            if args.hasta != 'V3' or v2['medidas'] != v2['casos']:
                skipped.append({'programa': name, 'motivo': 'V2 es la etapa actual; V3 espera su cierre'})
                continue
        print('\nRevision local:', name, flush=True)
        completed = subprocess.run([sys.executable, '-B', str(ROOT/name)], cwd=ROOT,
                                   capture_output=True, text=True, encoding='utf-8', errors='replace')
        print(completed.stdout, end='', flush=True)
        if completed.stderr:
            print(completed.stderr, file=sys.stderr, end='', flush=True)
        valid = completed.returncode in expected
        rows.append({'programa': name, 'salida': completed.returncode,
                     'salidas_esperadas': expected, 'revision_tecnica_correcta': valid,
                     'stdout': completed.stdout, 'stderr': completed.stderr})
        if not valid:
            passed = False
            break
    report = {'tipo': 'REVISION_LOCAL_V2_V3', 'fecha_utc': datetime.now(timezone.utc).isoformat(),
              'revision_tecnica_completada': passed and len(rows)+len(skipped) == len(jobs),
              'pasos': rows, 'pasos_no_ejecutados': skipped,
              'etapa_solicitada': args.hasta,
              'orden': 'V1 asentado, V2, V3 solo tras completar V2; comparacion Q posterior sobre informes guardados',
              'alcance': 'Los codigos 2 esperados son conexiones pendientes, no maquinas certificadas.',
              'git_commit_push_publicacion': False,
              'programa_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    (ROOT/'revision_v2_v3.json').write_text(json.dumps(report, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
    return 0 if report['revision_tecnica_completada'] else 1


if __name__ == '__main__':
    raise SystemExit(main())
