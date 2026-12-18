"""Validate and render the EN/FR ES_52 translations locally, without publishing."""

import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import re
import shutil
import sys
from urllib.parse import unquote, urlsplit

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent
SOURCES = (
    'ES_52_Maquina_V_UNIHOLOG.md', 'ES_52_Laminas_Q_V.md',
    'ES_52_Traductores_y_compiladores_de_V.md',
    'ES_52_Presentacion_comunidad.md', 'ES_52_Indice_recursos.md',
    'ES_52_Relaciones_medida_y_Bell.md',
)
LANGUAGES = ('EN', 'FR')
BASE_URL = 'https://estradad.es/teorias/pdf/UNIHOLOG/'
UNICODE_SOURCE = 'ES_52_presentacion_linkedin.md'


def destination(source, language):
    return ROOT / Path(source).name.replace('ES_52', language + '_52', 1)


def fingerprint(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def markdown():
    from markdown_it import MarkdownIt
    return MarkdownIt('commonmark', {'html': True}).enable('table')


def preserved_parts(text):
    tokens = markdown().parse(text)
    fences = [t.content for t in tokens if t.type == 'fence']
    without_code = re.sub(r'^```[^\n]*\n.*?^```[^\n]*$', '', text, flags=re.M | re.S)
    math = [m.group(0) for m in re.finditer(r'\$\$[\s\S]*?\$\$|(?<![\\$])\$(?!\$)[^$]+?\$(?!\$)', without_code)]
    images = [c.attrGet('src') for t in tokens for c in t.children or [] if c.type == 'image']
    return fences, math, images


def translated_document_name(name, language):
    if Path(name).suffix.lower() not in ('.md', '.html', '.pdf'):
        return None
    for source in SOURCES:
        original = Path(source).name
        for prefix in ('ES', 'EN', 'FR'):
            candidate = original.replace('ES_52', prefix + '_52', 1)
            if Path(name).stem == Path(candidate).stem:
                return destination(source, language).with_suffix(Path(name).suffix).name
    return None


def normalize_links(path, language):
    text = path.read_text(encoding='utf-8')
    replacements = {}
    for token in markdown().parse(text):
        for child in token.children or []:
            if child.type != 'link_open':
                continue
            href = child.attrGet('href') or ''
            url = urlsplit(href)
            name = translated_document_name(Path(unquote(url.path)).name, language)
            if name:
                replacements[href] = './' + name + ('#' + url.fragment if url.fragment else '')
            elif href.startswith('../../comparacion/'):
                replacements[href] = 'https://estradad.es/teorias/pdf/DEMUESTRA/' + href[6:]
            elif re.search(r'/DEMUESTRA/proyectos/(?:ES|EN|FR)_52/?$', url.path):
                replacements[href] = BASE_URL + '?idioma=' + language.lower()
    for old, new in replacements.items():
        text = text.replace('](' + old + ')', '](' + new + ')')
    if text != path.read_text(encoding='utf-8'):
        path.write_text(text, encoding='utf-8')


def validate(language, source):
    original = ROOT / source
    target = destination(source, language)
    text = target.read_text(encoding='utf-8')
    source_text = original.read_text(encoding='utf-8')
    publicar = str(ROOT.parent / 'PUBLICAR')
    if publicar not in sys.path:
        sys.path.insert(0, publicar)
    from PackPublica.seleccion_md import analizar_cabecera
    header = analizar_cabecera(text.splitlines()[0])
    expected_sub = '00' if source == SOURCES[0] else None
    if not header or header['idioma'] != language or header['articulo'] != '52' or header['subarticulo'] != expected_sub:
        raise ValueError(f'{target.name}: incorrect language/evaluation header')
    source_parts, target_parts = preserved_parts(source_text), preserved_parts(text)
    for label, before, after in zip(('code fences', 'math', 'images'), source_parts, target_parts):
        if before != after:
            raise ValueError(f'{target.name}: changed {label}')
    dependencies = lambda value: re.findall(r'^Deps:.*$', value, re.M)
    if dependencies(source_text) != dependencies(text):
        raise ValueError(f'{target.name}: changed dependency directives')
    headings = lambda value: re.findall(r'^#{1,6}\s', value, re.M)
    if headings(source_text) != headings(text):
        raise ValueError(f'{target.name}: omitted or added sections')
    links = []
    for token in markdown().parse(text):
        for child in token.children or []:
            if child.type != 'link_open':
                continue
            href = child.attrGet('href') or ''
            url = urlsplit(href)
            name = translated_document_name(Path(unquote(url.path)).name, language)
            if name:
                if url.scheme or url.netloc or Path(url.path).name != name:
                    raise ValueError(f'{target.name}: wrong-language or nonportable document link {href}')
                links.append((target.parent / unquote(url.path)).resolve())
            elif not url.scheme and not url.netloc and url.path:
                path = (target.parent / unquote(url.path)).resolve()
                if not path.is_file():
                    raise ValueError(f'{target.name}: missing local link {href}')
    expected_pdfs = ({destination(s, language).with_suffix('.pdf') for s in SOURCES[1:]}
                     if source == SOURCES[0] else {destination(SOURCES[0], language).with_suffix('.pdf')})
    if not expected_pdfs <= set(links):
        raise ValueError(f'{target.name}: missing reciprocal PDF navigation')
    return {'source': source, 'translation': target.name, 'language': language,
            'source_sha256': fingerprint(original), 'translation_sha256': fingerprint(target),
            'formula_count': len(source_parts[1]), 'sections': len(headings(text)),
            'same_language_links': len(links), 'images': 'original assets; translated captions'}


def render(records):
    raise RuntimeError(
        "La conversión alternativa está retirada. Use primero tools\\reune_md.py "
        "y después publica.py desde la raíz del proyecto; "
        "los HTML corresponden a htmls y los PDF a pdfs."
    )


def check_demuestra():
    path = ROOT / 'bck/traducciones_ES_52_20261016/control_demuestra_antes.json'
    expected = json.loads(path.read_text(encoding='utf-8'))
    synchronization = ROOT/'SINCRONIZACION_DEMOSTRABLES_ES_52.json'
    approved = {}
    if synchronization.exists():
        report = json.loads(synchronization.read_text(encoding='utf-8'))
        if report.get('tipo') != 'SINCRONIZACION_DEMOSTRABLES_ES_52':
            raise ValueError('El control de sincronizacion DEMUESTRA tiene otro formato')
        for row in report['archivos']:
            source = (ROOT/row['fuente']).resolve()
            target = (ROOT.parent/row['destino']).resolve()
            project = (ROOT.parent/'DEMUESTRA/Proyectos/ES_52').resolve()
            if (not source.is_relative_to(ROOT) or target.parent != project
                    or source.suffix not in ('.md', '.html', '.pdf')
                    or target.name != source.name or not source.name.startswith('ES_52_')):
                raise ValueError('Destino no autorizado en sincronizacion ES_52')
            md = source.with_suffix('.md')
            if not re.match(r'^#\s+ES_52\s*:', md.read_text(encoding='utf-8-sig').splitlines()[0]):
                raise ValueError('Se intenta sincronizar un complemento no demostrable')
            if fingerprint(source) != row['sha256'] or fingerprint(target) != row['sha256']:
                raise ValueError('La fuente y el destino demostrables no son identicos')
            approved[target] = row
    unchanged = 0
    for name, digest in expected.items():
        target = (ROOT.parent/name).resolve()
        if fingerprint(target) == digest:
            unchanged += 1
            continue
        row = approved.get(target)
        if not row or row['sha256_original_protegido'] != digest:
            raise RuntimeError(f'DEMUESTRA changed outside the authorized ES_52 synchronization: {name}')
    return unchanged


def check_spanish():
    for source in SOURCES:
        if not re.match(r'^#\s+ES_52\s*:', (ROOT/source).read_text(encoding='utf-8-sig').splitlines()[0]):
            continue
        for suffix in ('.md', '.html', '.pdf'):
            relative = Path(source).with_suffix(suffix)
            original = ROOT.parent / 'DEMUESTRA' / 'Proyectos' / 'ES_52' / relative
            if fingerprint(ROOT / relative) != fingerprint(original):
                raise RuntimeError(f'Spanish artifact changed: {relative}')


def validate_unicode(language):
    source = ROOT/UNICODE_SOURCE
    target = destination(UNICODE_SOURCE, language)
    original = source.read_text(encoding='utf-8')
    text = target.read_text(encoding='utf-8')
    if re.search(r'^#{1,6}\s|\*\*|\]\(|```', text, re.M):
        raise ValueError('El articulo Unicode no debe contener Markdown: '+target.name)
    if len(re.split(r'\n\s*\n', original.strip())) != len(re.split(r'\n\s*\n', text.strip())):
        raise ValueError('La traduccion Unicode cambia los bloques: '+target.name)
    numbers = lambda value: re.findall(r'\d+(?:\.\d+)?', re.sub(r'https://[^\s]+', '', value))
    if numbers(original) != numbers(text):
        raise ValueError('La traduccion Unicode cambia cifras: '+target.name)
    for literal in ('t=t₀', 't=0', '{0,1}', '2ⁿ', 'q₀=f(0)⊕f(1)', 'O(1)',
                    '[0,0,0]', '[1,0,0]', '[0,0,1]', 'H–RZ(π)–H', 'RX(π)'):
        if original.count(literal) != text.count(literal):
            raise ValueError('La traduccion Unicode cambia la expresion '+literal)
    expected = []
    for url in re.findall(r'https://[^\s]+', original):
        parsed = urlsplit(url)
        if parsed.path.endswith('.pdf'):
            expected.append(BASE_URL+Path(parsed.path).name.replace('ES_52', language+'_52', 1))
        else:
            expected.append(url)
    if expected != re.findall(r'https://[^\s]+', text):
        raise ValueError('Enlaces incorrectos o en otro idioma: '+target.name)
    for url in expected:
        parsed = urlsplit(url)
        if parsed.path.endswith('.pdf'):
            name = Path(parsed.path).name
            if not (ROOT/name).is_file() and not (ROOT/'pdfs'/name).is_file():
                raise ValueError('El PDF del articulo no existe: '+name)
    return {'source': source.name, 'translation': target.name, 'language': language,
            'source_sha256': fingerprint(source), 'translation_sha256': fingerprint(target),
            'blocks': len(re.split(r'\n\s*\n', text.strip())), 'links': len(expected),
            'format': 'plain Unicode, no Markdown'}


def stage_images(documents=None, output=None):
    """Retain the MD-relative img layout in the prepared publication folder."""
    publicador = str(Path(__file__).resolve().parents[1]/'PUBLICAR')
    if publicador not in sys.path:
        sys.path.insert(0, publicador)
    from PackPublica.imagenes import resolver_imagen_local
    if documents is None:
        documents = [ROOT/source for source in SOURCES]
        documents += [destination(source, lang) for lang in LANGUAGES for source in SOURCES]
    output = ROOT/'pdfs' if output is None else Path(output)
    records = {}
    for document in documents:
        for token in markdown().parse(document.read_text(encoding='utf-8-sig')):
            for child in token.children or []:
                if child.type != 'image':
                    continue
                href = child.attrGet('src') or ''
                url = urlsplit(href)
                image = (document.parent/unquote(url.path)).resolve()
                expected = (document.parent/'img'/Path(unquote(url.path)).name).resolve()
                if url.scheme or url.netloc or image != expected or not image.is_relative_to(ROOT):
                    raise ValueError('La imagen ES_52 debe estar en el img de su MD: '+href)
                language = document.name.split('_', 1)[0].lower()
                selected = resolver_imagen_local(href, document.parent, language)
                # Keep the referenced original as well as any localized variant.
                for asset in dict.fromkeys([selected]+([image] if image.is_file() else [])):
                    relative = asset.relative_to(ROOT)
                    if relative.as_posix() in records:
                        continue
                    target = output/relative
                    target.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copy2(asset, target)
                    if fingerprint(asset) != fingerprint(target):
                        raise ValueError('Imagen publicada no identica: '+str(target))
                    records[relative.as_posix()] = fingerprint(asset)
    return records


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--render', action='store_true')
    parser.add_argument('--normalizar-enlaces', action='store_true')
    args = parser.parse_args()
    if args.normalizar_enlaces:
        for language in LANGUAGES:
            for source in SOURCES:
                normalize_links(destination(source, language), language)
    records = [validate(language, source) for language in LANGUAGES for source in SOURCES]
    check_spanish()
    unicode_records = [validate_unicode(language) for language in LANGUAGES]
    from sincronizar_resultados_v import sources as editorial_sources
    checked_documents = editorial_sources()
    if args.render:
        render(records)
    report = {'generated_on': datetime.now(timezone.utc).isoformat(), 'languages': list(LANGUAGES),
              'scope': 'editorial translation only; no formal evaluation or publication',
              'demuestra_unchanged_files': check_demuestra(), 'spanish_demonstrable_sources_synchronized': True,
              'documents': records,
              'additional_results_translations': ['EN_52_Resultados_preparacion.md', 'FR_52_Resultados_preparacion.md'],
              'unicode_translations': unicode_records, 'editorial_documents_checked': len(checked_documents)}
    output = ROOT / 'traducciones_ES_52.json'
    output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print('Validated translations:', len(records))


if __name__ == '__main__':
    main()
