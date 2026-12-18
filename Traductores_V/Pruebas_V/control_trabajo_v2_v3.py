"""Local input/source guard and current-work report; never uses Git. HL3."""

import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import sys

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent
PROJECT = ROOT.parents[1]
sys.path.insert(0, str(PROJECT))
import es52_idiomas


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def extraer_aclaracion(data):
    begin, end = b'<!-- V_COMPOSITION_RULE_BEGIN -->', b'<!-- V_COMPOSITION_RULE_END -->'
    if data.count(begin) != 1 or data.count(end) != 1:
        raise ValueError('Se requiere una unica aclaracion de composicion identificada')
    newline = b'\r\n' if begin+b'\r\n' in data else b'\n'
    before, start, rest = data.partition(begin+newline)
    section, finish, after = rest.partition(end+newline+newline)
    if not start or not finish:
        raise ValueError('Los limites de la aclaracion no tienen el formato esperado')
    return before+after, hashlib.sha256(start+section+finish).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--iniciar', action='store_true')
    args = parser.parse_args()
    target = ROOT / 'control_originales_v2_v3.json'
    if args.iniciar and not target.exists():
        files = [ROOT / ('data_v' + str(i) + '.json') for i in (1, 2, 3)]
        files += [ROOT.parent / name for name in ('v1.py', 'v2.py', 'v3.py', 'v_relacional.py')]
        files += [PROJECT / source for source in es52_idiomas.SOURCES]
        files += [es52_idiomas.destination(source, lang)
                  for source in es52_idiomas.SOURCES for lang in es52_idiomas.LANGUAGES]
        for folder in ('MaquinasQ', 'MaquinasV'):
            files += [p for p in (ROOT.parent / folder).rglob('*')
                      if p.is_file() and '__pycache__' not in p.parts]
        target.write_text(json.dumps({
            'tipo': 'CONTROL_ORIGINALES_V2_V3',
            'inicio_utc': datetime.now(timezone.utc).isoformat(),
            'originales_sha256': {p.relative_to(PROJECT).as_posix(): digest(p) for p in sorted(set(files))},
        }, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    baseline = json.loads(target.read_text(encoding='utf-8'))
    if baseline.get('tipo') != 'CONTROL_ORIGINALES_V2_V3':
        raise ValueError('El control de originales tiene otro formato')
    link_corrections, additions, changed = [], [], set()
    editable_documents = {
        lang+'_52_Maquina_V_UNIHOLOG.md' for lang in ('ES', 'EN', 'FR')
    } | {'Traductores_V/ES_52_Traductores_y_compiladores_de_V.md',
         'EN_52_Traductores_y_compiladores_de_V.md', 'FR_52_Traductores_y_compiladores_de_V.md'}
    for name, expected in baseline['originales_sha256'].items():
        current = (PROJECT/name).read_bytes()
        if name in editable_documents:
            current, section_sha = extraer_aclaracion(current)
            additions.append({'archivo': name, 'seccion_sha256': section_sha,
                              'cambio': 'aclaracion de composicion declarada por el autor'})
            changed.add(name)
        if name == 'ES_52_Maquina_V_UNIHOLOG.md':
            corrected = current.replace(
                b'https://estradad.es/teorias/pdf/DEMUESTRA/comparacion/', b'../../comparacion/')
            if corrected != current:
                link_corrections.append({'archivo': name, 'cambio': 'cuatro rutas de programas',
                                         'resto_del_original_identico': True})
                changed.add(name)
                current = corrected
        if hashlib.sha256(current).hexdigest() != expected:
            raise ValueError('Original modificado fuera de las correcciones autorizadas: ' + name)
    translations = [es52_idiomas.validate(lang, source)
                    for lang in es52_idiomas.LANGUAGES for source in es52_idiomas.SOURCES]
    report = {
        'tipo': 'CONTROL_LOCAL_V2_V3',
        'fecha_utc': datetime.now(timezone.utc).isoformat(),
        'originales_sin_modificar': len(baseline['originales_sha256'])-len(changed),
        'correcciones_enlaces_validadas': link_corrections,
        'aclaraciones_documentales_validadas': additions,
        'resto_del_contenido_original_conservado': True,
        'demuestra_sin_modificar': es52_idiomas.check_demuestra(),
        'traducciones_validadas': len(translations),
        'git_ejecutado_por_este_programa': False,
        'publicacion_ejecutada': False,
    }
    (ROOT / 'control_local_v2_v3.json').write_text(
        json.dumps(report, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(json.dumps(report, ensure_ascii=False))


if __name__ == '__main__':
    main()
