"""Utilidades ES_52. Conversión retirada: tools/reune_md.py y publica.py. Autor: Víctor Estrada Díaz; https://estradad.es/licencia.php."""

import argparse
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import shutil
import sys
from urllib.parse import unquote, urlsplit

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
import es52_idiomas as languages

PRINT_CSS = '''
@page { size: A4; margin: 16mm; }
@media print {
  body { margin: 0; padding: 0; max-width: none; font-size: 10pt; line-height: 1.45; }
  h1 { font-size: 20pt; } h2 { font-size: 15pt; } h3 { font-size: 12pt; }
  h1, h2, h3 { break-after: avoid; }
  table { table-layout: fixed; font-size: 7.5pt; }
  th, td { padding: 4px; overflow-wrap: anywhere; vertical-align: top; }
  tr { break-inside: avoid; }
  pre { white-space: pre-wrap; overflow-wrap: anywhere; font-size: 8pt; }
  code, a { overflow-wrap: anywhere; }
  img { max-height: 230mm; object-fit: contain; break-inside: avoid; }
}
'''


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def sources():
    result = [ROOT/source for source in languages.SOURCES]
    result += [languages.destination(source, lang)
               for lang in languages.LANGUAGES for source in languages.SOURCES]
    result += [ROOT/(lang+'_52_Resultados_preparacion.md') for lang in ('ES', 'EN', 'FR')]
    original = result[-3].read_text(encoding='utf-8')
    for path in result[-2:]:
        text = path.read_text(encoding='utf-8')
        if languages.preserved_parts(original) != languages.preserved_parts(text):
            raise ValueError('La traduccion altera formulas, codigo o imagenes: '+path.name)
        if len([t for t in languages.markdown().parse(text) if t.type == 'heading_open']) != len(
                [t for t in languages.markdown().parse(original) if t.type == 'heading_open']):
            raise ValueError('La traduccion altera las secciones: '+path.name)
        lang = path.name[:2]
        if not text.startswith('# -'+lang+'_52:'):
            raise ValueError('Cabecera incorrecta: '+path.name)
        for token in languages.markdown().parse(text):
            for child in token.children or []:
                if child.type == 'link_open':
                    href = child.attrGet('href') or ''
                    if 'ES_52_Maquina_V_UNIHOLOG.pdf' in href or (
                            ('EN_52_Maquina_V_UNIHOLOG.pdf' in href) and lang != 'EN'):
                        raise ValueError('Enlace en otro idioma: '+href)
    return result


def main():
    raise SystemExit(
        "Este conversor auxiliar está retirado: use primero tools\\reune_md.py "
        "y después publica.py desde la raíz del proyecto. "
        "Los derivados deben generarse mediante PUBLICAR, en sus carpetas correspondientes."
    )


if __name__ == '__main__':
    main()
