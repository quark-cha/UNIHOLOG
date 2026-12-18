#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Convierte archivos .md a DOCX y ODT usando pandoc
Uso: python md_a_docx_odt.py todos
"""

import subprocess
import sys
import re
import tempfile
from pathlib import Path

# ====================================================
# CONFIGURACIÓN
# ====================================================
DOCX_DIR = Path("docxs")
ODT_DIR = Path("odts")

# ====================================================
# FUNCIONES AUXILIARES
# ====================================================
def unicode_a_latex(texto):
    """Convierte caracteres Unicode sub/superíndice a comandos LaTeX"""
    conversiones = {
        '₀': '_0', '₁': '_1', '₂': '_2', '₃': '_3', '₄': '_4',
        '₅': '_5', '₆': '_6', '₇': '_7', '₈': '_8', '₉': '_9',
        '⁺': '^{+}', '⁻': '^{-}', '⁰': '^{0}', '¹': '^{1}', '²': '^{2}',
        '³': '^{3}', '⁴': '^{4}', '⁵': '^{5}', '⁶': '^{6}', '⁷': '^{7}',
        '⁸': '^{8}', '⁹': '^{9}',
    }
    for u, l in conversiones.items():
        texto = texto.replace(u, l)
    return texto

def separar_formulas_consecutivas(texto):
    """Detecta bloques $$...$$ consecutivos y añade una línea en blanco entre ellos"""
    texto = re.sub(r'(\$\$[^\$]+\$\$ )\s*(\$\$[^\$]+\$\$ )', r'\1\n\n\2', texto)
    texto = re.sub(r'(\$\$[^\$]+\$\$ )(\S)', r'\1\n\n\2', texto)
    return texto

def strip_frontmatter(md_text: str) -> str:
    if md_text.startswith('<hr>'):
        parts = md_text.split('<hr>', 2)
        if len(parts) == 3:
            return parts[2].lstrip()
    return md_text

def reescribir_enlaces(contenido_md, extension_destino):
    """Reemplaza enlaces a .md por la extensión destino (.docx, .odt)"""
    patron = r'$$([^$$]+)$$$([^)]+)\.md(?:#([^)]+))?$'
    
    def reemplazo(match):
        texto = match.group(1)
        ruta = match.group(2)
        ancla = match.group(3) if match.group(3) else ""
        if ancla:
            return f"[{texto}]({ruta}{extension_destino}#{ancla})"
        else:
            return f"[{texto}]({ruta}{extension_destino})"
    
    return re.sub(patron, reemplazo, contenido_md)

# ====================================================
# FUNCIONES DE CONVERSIÓN
# ====================================================
def md_to_docx(md_path: Path, output_dir: Path) -> bool:
    output_dir.mkdir(parents=True, exist_ok=True)
    out_docx = output_dir / f"{md_path.stem}.docx"

    md_text = md_path.read_text(encoding="utf-8", errors="replace")
    md_text = strip_frontmatter(md_text)
    md_text = unicode_a_latex(md_text)
    md_text = separar_formulas_consecutivas(md_text)
    md_text = reescribir_enlaces(md_text, ".docx")

    with tempfile.NamedTemporaryFile("w", encoding="utf-8", suffix=".md", delete=False) as f:
        tmp_md_path = Path(f.name)
        f.write(md_text)

    cmd = ["pandoc", str(tmp_md_path), "-o", str(out_docx), "--mathml", "--standalone"]

    try:
        subprocess.run(cmd, check=True, capture_output=True, text=True)
        print(f"  ✅ DOCX generado: {out_docx.name}")
        tmp_md_path.unlink()
        return True
    except subprocess.CalledProcessError as e:
        print(f"  ❌ Error DOCX: {e.stderr[:200]}")
        tmp_md_path.unlink()
        return False

def md_to_odt(md_path: Path, output_dir: Path) -> bool:
    output_dir.mkdir(parents=True, exist_ok=True)
    out_odt = output_dir / f"{md_path.stem}.odt"

    md_text = md_path.read_text(encoding="utf-8", errors="replace")
    md_text = strip_frontmatter(md_text)
    md_text = unicode_a_latex(md_text)
    md_text = separar_formulas_consecutivas(md_text)
    md_text = reescribir_enlaces(md_text, ".odt")

    with tempfile.NamedTemporaryFile("w", encoding="utf-8", suffix=".md", delete=False) as f:
        tmp_md_path = Path(f.name)
        f.write(md_text)

    cmd = ["pandoc", str(tmp_md_path), "-o", str(out_odt), "--mathml"]

    try:
        subprocess.run(cmd, check=True, capture_output=True, text=True)
        print(f"  ✅ ODT generado: {out_odt.name}")
        tmp_md_path.unlink()
        return True
    except subprocess.CalledProcessError as e:
        print(f"  ❌ Error ODT: {e.stderr[:200]}")
        tmp_md_path.unlink()
        return False

# ====================================================
# MAIN
# ====================================================
def main():
    if len(sys.argv) < 2:
        print("Uso: python md_a_docx_odt.py todos")
        sys.exit(1)

    base_dir = Path(__file__).resolve().parent
    md_dir = base_dir.parent  # Directorio donde están los .md
    
    print(f"🔍 Buscando archivos .md en: {md_dir.absolute()}")
    
    # Verificar pandoc
    try:
        subprocess.run(["pandoc", "--version"], capture_output=True, check=True)
    except:
        print("❌ Pandoc no instalado")
        sys.exit(1)
    
    md_files = list(md_dir.glob("*.md"))
    if not md_files:
        print("❌ No hay archivos .md")
        sys.exit(1)
    
    print(f"🎯 Procesando {len(md_files)} archivos...\n")
    
    docx_count = 0
    odt_count = 0
    
    for md_file in sorted(md_files):
        print(f"▶ {md_file.name}")
        if md_to_docx(md_file, DOCX_DIR):
            docx_count += 1
        if md_to_odt(md_file, ODT_DIR):
            odt_count += 1
        print()
    
    print("=" * 60)
    print("✅ COMPLETADO")
    print(f"📁 DOCXs generados: {docx_count}")
    print(f"📁 ODTs generados: {odt_count}")
    print("=" * 60)

if __name__ == "__main__":
    main()