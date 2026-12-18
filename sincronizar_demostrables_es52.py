"""Synchronize only the author's demonstrable ES_52 sources to DEMUESTRA. HL3."""

from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import re
import shutil

ROOT = Path(__file__).resolve().parent
TARGET = ROOT.parent/'DEMUESTRA/Proyectos/ES_52'
MANIFEST = ROOT/'SINCRONIZACION_DEMOSTRABLES_ES_52.json'


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def sources():
    excluded = {'bck', 'pdfs', 'htmls', 'zenodo', 'tmp', '__pycache__'}
    return sorted(p for p in ROOT.rglob('ES_52_*.md')
                  if not excluded.intersection(p.relative_to(ROOT).parts))


def demonstrable(path):
    first = path.read_text(encoding='utf-8-sig').splitlines()[0]
    return bool(re.match(r'^#\s+ES_52\s*:', first))


def synchronize():
    baseline_path = ROOT/'bck/traducciones_ES_52_20261016/control_demuestra_antes.json'
    baseline = json.loads(baseline_path.read_text(encoding='utf-8'))
    baseline = {Path(name).as_posix().replace('\\', '/'): value for name, value in baseline.items()}
    previous = json.loads(MANIFEST.read_text(encoding='utf-8')) if MANIFEST.exists() else {}
    previous_records = {r['destino']: r for r in previous.get('archivos', [])}
    records, skipped, names = [], [], set()
    for source in sources():
        if not demonstrable(source):
            skipped.append(source.relative_to(ROOT).as_posix())
            continue
        if source.name in names:
            raise ValueError('Dos fuentes demostrables tienen el mismo nombre: '+source.name)
        names.add(source.name)
        for suffix in ('.md', '.html', '.pdf'):
            origin = source.with_suffix(suffix)
            target = TARGET/origin.name
            if not origin.is_file():
                raise ValueError('Falta derivado editorial de la fuente: '+str(origin))
            relative = target.relative_to(ROOT.parent).as_posix()
            old_hash = sha(target) if target.exists() else None
            allowed = previous_records.get(relative)
            if relative in baseline and old_hash != baseline[relative] and (
                    not allowed or old_hash != allowed['sha256']):
                raise ValueError('Destino cambiado fuera de esta sincronizacion: '+relative)
            shutil.copy2(origin, target)
            if sha(origin) != sha(target):
                raise ValueError('Copia no identica: '+relative)
            records.append({'fuente': origin.relative_to(ROOT).as_posix(),
                            'destino': relative, 'sha256': sha(origin),
                            'sha256_original_protegido': baseline.get(relative),
                            'sha256_anterior_a_esta_copia': old_hash})
    if not records:
        raise ValueError('No se encontro ninguna fuente ES_52 demostrable')
    report = {'tipo': 'SINCRONIZACION_DEMOSTRABLES_ES_52',
              'fecha_utc': datetime.now(timezone.utc).isoformat(),
              'autorizacion': 'Usuario: asegurar MD demostrables ES_52 en DEMUESTRA/Proyectos/ES_52',
              'criterio': 'Primera linea # ES_52:; complementos # -ES_52: y Unicode sin cabecera quedan fuera',
              'archivos': records, 'complementos_no_copiados': skipped,
              'informes_formales_regenerados': False, 'git_publicacion': False}
    MANIFEST.write_text(json.dumps(report, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
    print('Demostrables sincronizados:', len(names), 'MD;', len(records), 'archivos incluyendo derivados')
    return report


if __name__ == '__main__':
    synchronize()
