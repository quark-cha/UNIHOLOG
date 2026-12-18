#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Fichas académicas de UNIHOLOG, obra de Víctor Estrada Díaz.
https://estradad.es/licencia.php. Genera archivos locales; no los publica.
"""
import argparse
import hashlib
import html
import json
from pathlib import Path
import re
import shutil
import sys
from urllib.parse import quote, unquote, urlsplit
from markdown_it import MarkdownIt

MAX_BYTES = 5_000_000
CSS = '''body{font:18px/1.65 Georgia,serif;color:#20323e;margin:auto;padding:28px;max-width:1050px;background:#fff}h1{font-size:36px;line-height:1.2}h2{font-size:27px}h3{font-size:23px}a{color:#086a8a}header{border-bottom:2px solid #dbe5e9;padding-bottom:20px;margin-bottom:25px}.byline{font-size:23px}.provenance{font:15px/1.5 Arial,sans-serif;color:#4d6470}.paper h1{font-size:28px}.paper h2{font-size:24px}img{max-width:100%;height:auto}pre{white-space:pre-wrap;overflow-wrap:anywhere;padding:14px;background:#f2f5f6}table{border-collapse:collapse;max-width:100%;display:block;overflow-x:auto}td,th{border:1px solid #b5c5cd;padding:6px}math[display=block]{display:block;overflow-x:auto;margin:18px 0}li{margin-bottom:6px}.math-source{white-space:pre-wrap;font-size:15px}footer{border-top:1px solid #ccd9df;margin-top:40px;padding-top:15px;font:15px/1.6 Arial,sans-serif}nav{font:16px/1.5 Arial,sans-serif}.notice{background:#f0f5f6;padding:15px;border-left:4px solid #37768a}'''


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def archived_pdfs(text):
    result = {}
    for block in re.split(r'\n\s*\n', text):
        name = re.search(r'INTERNAL_FILE: ES/(ES_[^\r\n]+\.pdf)', block)
        digest = re.search(r'SHA256: ([0-9a-f]{64})', block)
        if name and digest:
            result[name.group(1)] = digest.group(1)
    return result


def refresh_reference(root, config):
    """Si el publicador acaba de crear otra versión, consultar ese registro."""
    ids = [int(config['zenodo']['id'])]
    for name in ('zenodo_state.json', 'zenodo_remoto.json'):
        file = root/'zenodo'/name
        if file.is_file():
            data = json.loads(file.read_text(encoding='utf-8-sig'))
            # Un ID de borrador no acredita una publicacion, aunque sea mayor.
            if str(data.get('record_id', '')).isdigit():
                ids.append(int(data['record_id']))
    latest = max(ids)
    if latest == int(config['zenodo']['id']):
        return
    import requests
    # Las fichas se refieren al registro público, no a los enlaces de su borrador.
    # Tras publicar, /draft/files/... deja de ser una dirección de descarga válida.
    record_response = requests.get(f'https://zenodo.org/api/records/{latest}', timeout=(10, 30))
    record_response.raise_for_status()
    record = record_response.json()
    if int(record.get('id', 0)) != latest:
        raise RuntimeError('La respuesta no corresponde al registro publicado solicitado.')
    metadata = record['metadata']
    files = record.get('files', [])
    if isinstance(files, dict):
        files = list(files.get('entries', files).values())
    manifest = next((item for item in files if item.get('filename', item.get('key')) == 'MANIFEST_HASHES.txt'), None)
    if manifest is None:
        raise RuntimeError('El nuevo depósito no incluye el manifiesto de los PDF.')
    url = manifest['links'].get('download') or manifest['links'].get('self') or manifest['links'].get('content')
    parsed_url = urlsplit(url)
    if parsed_url.scheme != 'https' or parsed_url.hostname != 'zenodo.org' or '/draft/' in parsed_url.path:
        raise ValueError('El manifiesto no se descarga desde un registro publicado de Zenodo.')
    response = requests.get(url, timeout=(10, 30))
    response.raise_for_status()
    expected = manifest.get('checksum', '').removeprefix('md5:')
    if expected and hashlib.md5(response.content).hexdigest() != expected:
        raise RuntimeError('La huella del manifiesto de Zenodo no coincide.')
    config['zenodo'] = {
        'id':str(latest), 'doi':record.get('doi') or metadata['prereserve_doi']['doi'],
        'concept_doi':config['zenodo']['concept_doi'], 'version':metadata.get('version', str(latest)),
        'created':record['created'][:10], 'publication_date':metadata['publication_date'],
        'manifest_md5':hashlib.md5(response.content).hexdigest(),
        'pdf_sha256':archived_pdfs(response.content.decode('utf-8-sig')),
    }


def title_for(text, filename):
    front = re.match(r'\A---\s*\n(.*?)\n---\s*\n', text, re.S)
    if front:
        match = re.search(r'^title:\s*["\']?(.+?)["\']?\s*$', front.group(1), re.M)
        if match:
            title = match.group(1).strip('"\' ')
        else:
            title = None
    else:
        title = None
    if not title:
        match = re.search(r'^#\s+(.+)$', text, re.M)
        title = match.group(1).strip() if match else ''
    if not title:
        # Preserve a two-line title in the author's plain-text documents.
        lines = [line.strip() for line in text.splitlines()]
        title = next((line for line in lines if line), filename)
        first = lines.index(title)
        if first+1 < len(lines) and lines[first+1] and not re.match(r'Autor|Author|Marco|DOI', lines[first+1], re.I):
            title += ' '+lines[first+1]
    title = re.sub(r'^-?(?:ES|EN)_\d+\s*[:—–-]?\s*', '', title)
    return re.sub(r'\s+', ' ', title).strip().strip('*')


def write_if_changed(path, content):
    data = content if isinstance(content, bytes) else content.encode('utf-8')
    if not path.is_file() or path.read_bytes() != data:
        path.parent.mkdir(parents=True, exist_ok=True)
        temporary = path.with_suffix(path.suffix+'.tmp')
        temporary.write_bytes(data)
        temporary.replace(path)


def generate(root, output=None, config_path=None, offline=False):
    root = Path(root).resolve()
    output = Path(output).resolve() if output else root/'academico'
    config_path = Path(config_path) if config_path else root/'tools/academico.json'
    config = json.loads(config_path.read_text(encoding='utf-8-sig'))
    if not offline:
        refresh_reference(root, config)
    reference = config['zenodo']
    date = reference['publication_date']
    if not re.fullmatch(r'\d{4}(?:-\d{2}-\d{2})?', date):
        raise ValueError('Fecha de publicación no válida en la referencia verificada.')
    paths = sorted(root.glob('ES_*.md'), key=lambda p:(int(re.search(r'ES_(\d+)',p.name).group(1)) if re.search(r'ES_(\d+)',p.name) else 999,p.name))
    source_hashes = {path:sha(path) for path in paths}
    if not paths:
        raise ValueError('No hay originales españoles en la raíz.')
    output.mkdir(parents=True, exist_ok=True)
    report = {'project':config['project'], 'reference':reference, 'sources':[], 'assets':{}, 'warnings':[]}
    selected = {path.name:path.stem+'.html' for path in paths}
    base = config['web_base']
    owner = config['author']
    renderer = MarkdownIt('commonmark', {'html':True}).enable('table')
    default_image = renderer.renderer.rules['image']
    default_link = renderer.renderer.rules.get('link_open')
    current_source = None
    def image(tokens, index, options, env):
        token = tokens[index]
        value = token.attrGet('src') or ''
        parsed = urlsplit(value)
        if not parsed.scheme and parsed.path:
            asset = (root/unquote(parsed.path)).resolve()
            if asset.is_file() and asset.is_relative_to(root.parent):
                name = 'asset_'+sha(asset)[:20]+asset.suffix.lower()
                write_if_changed(output/name,asset.read_bytes())
                report['assets'][name] = sha(asset)
                token.attrSet('src', quote(name))
            else:
                report['warnings'].append(f'{current_source.name}: imagen no encontrada: {value}')
        return default_image(tokens,index,options,env)
    def link(tokens, index, options, env):
        token=tokens[index];value=token.attrGet('href') or '';parsed=urlsplit(value)
        if not parsed.scheme and parsed.path:
            target=(root/unquote(parsed.path)).resolve()
            if target.parent==root and target.name in selected:
                token.attrSet('href',quote(selected[target.name])+('#'+parsed.fragment if parsed.fragment else ''))
            elif target.is_file() and target.is_relative_to(root):
                relative=target.relative_to(root).as_posix()
                if relative.startswith('pdfs/'):
                    relative=relative[5:]
                token.attrSet('href',base.rsplit('academico/',1)[0]+quote(relative,safe='/_-'))
        return default_link(tokens,index,options,env) if default_link else renderer.renderer.renderToken(tokens,index,options,env)
    renderer.renderer.rules['image']=image
    renderer.renderer.rules['link_open']=link
    sys.path.insert(0,str(root.parent/'PUBLICAR'))
    from PackPublica.md import Md
    converter=Md.__new__(Md)
    list_articles=[];list_resources=[]
    for source in paths:
        current_source=source
        text=source.read_text(encoding='utf-8-sig')
        title=config.get('title_overrides',{}).get(source.name) or title_for(text,source.stem)
        auxiliary=source.name in config['auxiliary']
        pdf=root/'pdfs'/source.with_suffix('.pdf').name
        archived=bool(pdf.is_file() and sha(pdf)==reference['pdf_sha256'].get(pdf.name))
        if not auxiliary and not archived:
            report['warnings'].append(
                f'{source.name}: version local actual; su PDF no coincide con el '
                'corpus archivado de referencia. No se le atribuye ese DOI ni su fecha.')
        content=re.sub(r'\A---\s*\n.*?\n---\s*\n','',text,count=1,flags=re.S)
        content=re.sub(r'\\\((.*?)\\\)',lambda m:'$'+m.group(1)+'$',content,flags=re.S)
        content=re.sub(r'\\\[(.*?)\\\]',lambda m:'$$'+m.group(1)+'$$',content,flags=re.S)
        math_fallback=False
        try:
            content=converter.convertir_mathml(content)
            body=renderer.render(content)
        except Exception as error:
            # Preserve the complete original instead of changing any formula.
            body='<pre class="math-source">'+html.escape(text)+'</pre>'
            math_fallback=True
            report['warnings'].append(f'{source.name}: se conserva el texto íntegro sin conversión matemática ({type(error).__name__}).')
        page=source.stem+'.html'
        pdf_name=pdf.name if pdf.is_file() else None
        if pdf.is_file():
            write_if_changed(output/pdf.name,pdf.read_bytes())
        write_if_changed(output/source.name,source.read_bytes())
        tags=[]
        if not auxiliary:
            fields=[('citation_title',title),('citation_author',owner['name']),
                    ('citation_language','es'),
                    ('citation_technical_report_number',source.stem)]
            if archived:
                fields.extend([
                    ('citation_publication_date',date.replace('-','/')),
                    ('DC.relation.ispartof','https://doi.org/'+reference['doi'])])
            if pdf.is_file() and pdf.stat().st_size<=MAX_BYTES:
                fields.append(('citation_pdf_url',base+quote(pdf.name)))
            for key,value in fields:
                tags.append(f'<meta name="{key}" content="{html.escape(value,quote=True)}">')
        else:
            tags.append('<meta name="robots" content="noindex,follow">')
        if archived:
            provenance = (f'PDF coincidente con el corpus archivado: <a href="https://zenodo.org/records/{reference["id"]}">'
                          f'{html.escape(reference["version"])}</a>. Publicación: {date}. '
                          f'Creación del registro: {reference["created"]}.')
        else:
            provenance = ('Versión local actual. El depósito <a href="https://zenodo.org/records/'
                          f'{reference["id"]}">{html.escape(reference["version"])}</a> '
                          'es una referencia histórica del corpus, no el archivo de este PDF actual.')
        top=f'''<nav><a href="index.html">Publicaciones de UNIHOLOG</a> · <a href="{html.escape(config['scholar_profile'],quote=True)}">Perfil en Google Académico</a></nav>
<header><h1>{html.escape(title)}</h1><p class="byline">{html.escape(owner['name'])}</p>
<p class="provenance"><a href="https://orcid.org/{owner['orcid']}">ORCID {owner['orcid']}</a> · Investigación independiente</p>
<p class="provenance">{provenance}</p>
<p>{('<a href="'+quote(pdf_name)+'">Documento completo en PDF</a> · ') if pdf_name else ''}<a href="{quote(source.name)}">Original en Markdown</a></p></header>'''
        footer=f'''<footer>Obra de {html.escape(owner['name'])}. Se conservan los avisos y las licencias del documento original. <a href="{config['license_url']}">Condiciones del autor</a> · <a href="{config['github']}">GitHub quark-cha</a>.<p>El DOI enlazado identifica el corpus archivado; no se presenta como un DOI individual de este capítulo.</p></footer>'''
        document='<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>'+html.escape(title)+'</title>\n'+'\n'.join(tags)+'\n<link rel="canonical" href="'+html.escape(base+quote(page),quote=True)+'"><style>'+CSS+'</style></head><body>'+top+'<main class="paper">'+body+'</main>'+footer+'</body></html>'
        if len(document.encode('utf-8'))>MAX_BYTES:
            raise RuntimeError('La ficha HTML supera el límite de 5 MB: '+source.name)
        write_if_changed(output/page,document)
        (list_resources if auxiliary else list_articles).append(f'<li><a href="{quote(page)}">{html.escape(title)}</a></li>')
        report['sources'].append({'source':source.name,'title':title,'source_sha256':source_hashes[source],
            'html':page,'academic':not auxiliary,'archived_pdf_matches':archived,
            'pdf':pdf_name,'pdf_bytes':pdf.stat().st_size if pdf.is_file() else None,
            'full_text_html':True,'math_plain_text_fallback':math_fallback})
    if any(sha(path)!=digest for path,digest in source_hashes.items()):
        raise RuntimeError('Un original español cambió durante la preparación.')
    index='''<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Publicaciones de Víctor Estrada Díaz — UNIHOLOG</title><style>'''+CSS+'''</style></head><body><h1>UNIHOLOG: trabajos de principio a fin</h1><p class="byline">Víctor Estrada Díaz</p><p>Originales españoles del corpus Einstein-VED / UNIHOLOG, ordenados por número y con acceso individual al texto completo.</p><nav><a href="'''+html.escape(config['scholar_profile'],quote=True)+'''">Google Académico</a> · <a href="https://orcid.org/'''+owner['orcid']+'''">ORCID</a> · <a href="'''+config['github']+'''">GitHub quark-cha</a></nav><h2>Trabajos y desarrollos</h2><ol>'''+''.join(list_articles)+'''</ol><h2>Índices, presentaciones y recopilación</h2><ul>'''+''.join(list_resources)+'''</ul><footer><a href="'''+config['license_url']+'''">Licencias y condiciones de Víctor Estrada Díaz</a></footer></body></html>'''
    write_if_changed(output/'index.html',index)
    report['publish_files']=sorted(set(['index.html']+list(report['assets'])+
        [name for item in report['sources'] for name in (item['source'],item['html'],item['pdf']) if name]))
    write_if_changed(output/'validacion_academico.json',json.dumps(report,ensure_ascii=False,indent=2)+'\n')
    if not offline:
        write_if_changed(config_path,json.dumps(config,ensure_ascii=False,indent=2)+'\n')
    return report


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[1])
    parser.add_argument('--output',type=Path)
    parser.add_argument('--config',type=Path)
    parser.add_argument('--offline',action='store_true')
    args=parser.parse_args()
    result=generate(args.root,args.output,args.config,args.offline)
    print(f'Preparados {len(result["sources"])} documentos; fichas académicas: {sum(row["academic"] for row in result["sources"])}; avisos: {len(result["warnings"])}.')
