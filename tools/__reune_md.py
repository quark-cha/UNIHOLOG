import sys
import re
import tempfile
from pathlib import Path
import markdown
from playwright.sync_api import sync_playwright
import base64
import subprocess
import os
from collections import Counter
from datetime import datetime

# =========================
# Configuración
# =========================
OUTPUT_PDF_DIR = "pdfs"
OUTPUT_DOCS_DIR = "documentos"
OUTPUT_HTML_DIR = "html"

# =========================
# Plantilla HTML para PDF y HTML standalone
# =========================
HTML_TEMPLATE = """<!doctype html>
<html>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<style>
* {{ box-sizing: border-box; }}
body {{
    font-family: "DejaVu Sans", "Noto Sans", "Arial", sans-serif;
    line-height: 1.5;
    margin: 0;
    padding: 0;
    width: 100%;
}}
.container {{
    width: 100%;
    max-width: 100%;
    margin: 0 auto;
    padding: 15mm;
}}
img {{
    max-width: 100% !important;
    width: auto !important;
    height: auto !important;
    display: block;
    margin: 1em auto;
}}
pre {{
    background: #f6f8fa;
    padding: 10px;
    border-radius: 6px;
    overflow: auto;
    max-width: 100%;
}}
code {{ font-family: monospace; }}
table {{
    width: 100% !important;
    max-width: 100% !important;
    border-collapse: collapse;
}}
</style>
<script>
window.MathJax = {{
  tex: {{
    inlineMath: [['$', '$'], ['\$', '\$']],
    displayMath: [['$$', '$$'], ['\$$', '\$$']]
  }},
  svg: {{ fontCache: 'global' }},
  options: {{
    ignoreHtmlClass: 'tex2jax_ignore',
    processHtmlClass: 'tex2jax_process'
  }}
}};
</script>
<script src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-svg.js"></script>
</head>
<body>
<div class="container">
__MD2HTML_BODY__
</div>
</body>
</html>
"""

# =========================
# FUNCIÓN PARA REESCRIBIR ENLACES
# =========================
def reescribir_enlaces(contenido_md, extension_destino):
    patron = r'$$([^$$]+)$$$([^)]+)\.md(?:#([^)]+))?$'
    def reemplazo(match):
        ruta = match.group(2)
        ancla = match.group(3) if match.group(3) else ""
        texto = f"{ruta}{extension_destino}"
        if ancla:
            return f"[{texto}]({ruta}{extension_destino}#{ancla})"
        else:
            return f"[{texto}]({ruta}{extension_destino})"
    return re.sub(patron, reemplazo, contenido_md)

# =========================
# Funciones comunes
# =========================
def strip_frontmatter(md_text: str) -> str:
    lines = md_text.split('\n')
    if not lines or lines[0].strip() != '<hr>':
        return md_text
    end_index = -1
    for i in range(1, len(lines)):
        if lines[i].strip() == '<hr>':
            end_index = i
            break
    if end_index == -1:
        return md_text
    return '\n'.join(lines[end_index + 1:])

# =========================
# FUNCIONES PARA IDIOMA
# =========================
def extraer_idioma_desde_nombre(md_path: Path) -> str:
    """Extrae el prefijo de idioma del nombre del archivo (ES_, EN_, AR_, etc.)"""
    nombre = md_path.stem
    match = re.match(r'^([A-Z]{2})_', nombre)
    if match:
        return match.group(1)
    return ""

# =========================
# FUNCIONES PARA MODO LIBRO
# =========================
def leer_glosario_desde_archivo(md_dir: Path, idioma: str = "") -> dict:
    """Lee glosario.txt o {idioma}_glosario.txt"""
    glosario = {}
    
    if idioma:
        glosario_path = md_dir / f"{idioma}_glosario.txt"
        if not glosario_path.exists():
            glosario_path = md_dir / "glosario.txt"
    else:
        glosario_path = md_dir / "glosario.txt"
    
    if not glosario_path.exists():
        return glosario
    
    with open(glosario_path, 'r', encoding='utf-8') as f:
        for line_num, line in enumerate(f, 1):
            line = line.strip()
            if not line or line.startswith('#'):
                continue
            
            if '|' in line:
                termino, definicion = line.split('|', 1)
            elif ':' in line:
                termino, definicion = line.split(':', 1)
            else:
                continue
            
            termino = termino.strip()
            definicion = definicion.strip()
            glosario[termino.lower()] = {"termino": termino, "definicion": definicion}
    
    return glosario

def leer_bibliografia_desde_archivo(md_dir: Path, idioma: str = "") -> list:
    """Lee bibliografia.txt o {idioma}_bibliografia.txt"""
    if idioma:
        biblio_path = md_dir / f"{idioma}_bibliografia.txt"
        if not biblio_path.exists():
            biblio_path = md_dir / "bibliografia.txt"
    else:
        biblio_path = md_dir / "bibliografia.txt"
    
    referencias = []
    if not biblio_path.exists():
        return referencias
    
    with open(biblio_path, 'r', encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if line and not line.startswith('#'):
                referencias.append(line)
    
    return referencias

def leer_indices_desde_archivo(md_dir: Path, idioma: str = "") -> list:
    """Lee indices.txt o {idioma}_indices.txt"""
    if idioma:
        indices_path = md_dir / f"{idioma}_indices.txt"
        if not indices_path.exists():
            indices_path = md_dir / "indices.txt"
    else:
        indices_path = md_dir / "indices.txt"
    
    indices = []
    if not indices_path.exists():
        return indices
    
    with open(indices_path, 'r', encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if line and not line.startswith('#'):
                indices.append(line)
    
    return indices

def extraer_indices_del_texto(md_text: str) -> list:
    """Extrae marcas \index{termino} del texto"""
    return re.findall(r'\\index\{([^}]+)\}', md_text)

def limpiar_marcas_especiales(md_text: str) -> str:
    """Elimina marcas \index{} y \glosario{} del texto"""
    md_text = re.sub(r'\\index\{[^}]+\}', '', md_text)
    md_text = re.sub(r'\\glosario\{[^}]+\}\{[^}]+\}', '', md_text)
    return md_text

def generar_portada_markdown(titulo: str, autor: str, fecha: str) -> str:
    """Genera solo la portada (sin índice)"""
    return f"""<div style="page-break-after: always;"></div>

<div style="text-align: center; margin-top: 4cm;">

# {titulo}

**{autor}**

{fecha}

</div>

"""

def generar_indice_tematico_markdown(indices: list) -> str:
    """Genera el índice temático con saltos de página HTML"""
    if not indices:
        return ""
    
    contador = Counter(indices)
    indices_ordenados = sorted(contador.items())
    
    lines = ['<div style="page-break-after: always;"></div>', '', '## Índice Temático', '']
    for termino, count in indices_ordenados:
        termino_limpio = termino.replace("!", ": ")
        lines.append(f"- **{termino_limpio}**: {count} aparición(es)")
    
    return "\n".join(lines) + "\n\n"

def generar_glosario_markdown(glosario: dict) -> str:
    """Genera el glosario alfabético con saltos de página HTML"""
    if not glosario:
        return ""
    
    lines = ['<div style="page-break-after: always;"></div>', '', '## Glosario', '']
    for key in sorted(glosario.keys()):
        entry = glosario[key]
        lines.append(f"**{entry['termino']}**")
        lines.append(f": {entry['definicion']}")
        lines.append("")
    
    return "\n".join(lines) + "\n"

def generar_bibliografia_markdown(referencias: list) -> str:
    """Genera la bibliografía con saltos de página HTML"""
    if not referencias:
        return ""
    
    lines = ['<div style="page-break-after: always;"></div>', '', '## Bibliografía', '']
    for i, ref in enumerate(referencias, 1):
        lines.append(f"{i}. {ref}")
    
    return "\n".join(lines) + "\n"

def procesar_libro(md_path: Path, output_dir: Path, 
                   titulo: str = "Teoría Einstein-VED", 
                   autor: str = "Víctor Estrada Díaz", 
                   fecha: str = None) -> tuple[Path, Path]:

    if fecha is None:
        fecha = datetime.now().strftime("%B %Y")
    
    md_dir = md_path.parent
    idioma = extraer_idioma_desde_nombre(md_path)
    
    if idioma:
        print(f"  🌐 Idioma detectado: {idioma}")
    
    # Intro
    intro_text = ""
    intro_path = md_dir / f"{idioma}_intro.html"
    if intro_path.exists():
        intro_text = intro_path.read_text(encoding="utf-8", errors="replace")
        print(f"  📖 Intro HTML cargada en memoria desde: {intro_path.name}")
    else:
        intro_path_txt = md_dir / f"{idioma}_intro.txt"
        if intro_path_txt.exists():
            intro_text = intro_path_txt.read_text(encoding="utf-8", errors="replace")
            print(f"  📖 Intro TXT cargada en memoria desde: {intro_path_txt.name}")
    
    glosario = leer_glosario_desde_archivo(md_dir, idioma)
    referencias = leer_bibliografia_desde_archivo(md_dir, idioma)
    indices_externos = leer_indices_desde_archivo(md_dir, idioma)
    
    md_text = md_path.read_text(encoding="utf-8", errors="replace")
    
    indices_del_texto = extraer_indices_del_texto(md_text)
    indices_completos = list(set(indices_del_texto + indices_externos))
    
    md_text_limpio = limpiar_marcas_especiales(md_text)
    
    portada = generar_portada_markdown(titulo, autor, fecha)
    indice_tematico = generar_indice_tematico_markdown(indices_completos)
    glosario_alfabetico = generar_glosario_markdown(glosario)
    bibliografia = generar_bibliografia_markdown(referencias)
    
    # 🔥 ORDEN CORRECTO (sin {_toc_})
    libro_completo = f"""
{portada}

{intro_text}

{md_text_limpio}

{indice_tematico}

{glosario_alfabetico}

{bibliografia}
"""

    output_dir.mkdir(parents=True, exist_ok=True)
    libro_path = output_dir / f"{md_path.stem}_libro.md"
    libro_path.write_text(libro_completo, encoding="utf-8")
    
    print(f"  📊 Resumen del libro:")
    print(f"     - {len(indices_completos)} términos en índice temático")
    print(f"     - {len(glosario)} términos en glosario")
    print(f"     - {len(referencias)} referencias bibliográficas")
    
    return libro_path, md_dir


# =========================
# CORRECCIONES DE FÓRMULAS
# =========================
def reemplazar_prima_en_formulas(md_text: str) -> str:
    """Reemplaza ' por ^{\prime} dentro de fórmulas LaTeX"""
    def reemplazar_en_formula(match):
        formula = match.group(0)
        resultado = []
        i = 0
        while i < len(formula):
            if formula[i] == "'" and i >= 6 and formula[i-6:i] == "\\prime":
                resultado.append("'")
                i += 1
            elif formula[i] == "'":
                resultado.append("^{\\prime}")
                i += 1
            else:
                resultado.append(formula[i])
                i += 1
        return ''.join(resultado)
    
    md_text = re.sub(r'\$\$([^\$]+?)\$\$', reemplazar_en_formula, md_text, flags=re.DOTALL)
    md_text = re.sub(r'\$([^\$]+?)\$', reemplazar_en_formula, md_text)
    return md_text

def corregir_double_superscript(md_text: str) -> str:
    """Corrige problemas de doble superíndice en PDF"""
    md_text = re.sub(r'dx\^\{i\s+dx\}\^', r'dx^{i dx}', md_text)
    md_text = re.sub(r'\\text\{i\}<\text\{j\}\}', r'i<j', md_text)
    md_text = re.sub(r'g_\\text\{ij\}', r'g_{ij}', md_text)
    md_text = re.sub(r'\^\{[\$$*prime\}\^\{[\$$*prime\}', r'^{\\prime}', md_text)
    return md_text

# =========================
# Funciones para PDF y HTML
# =========================
MATH_PLACEHOLDER = "MD2HTML_MATHPLC_{}"
math_store = []

def extract_math(text: str) -> str:
    global math_store
    math_store = []
    def repl_dd(m):
        idx = len(math_store)
        math_store.append(("display", m.group(1)))
        return MATH_PLACEHOLDER.format(idx)
    text = re.sub(r"\$\$\s*([\s\S]+?)\s*\$\$", repl_dd, text)
    text = re.sub(r"\\$$\s*([\s\S]+?)\s*\\$$", repl_dd, text)
    def repl_in(m):
        idx = len(math_store)
        math_store.append(("inline", m.group(1)))
        return MATH_PLACEHOLDER.format(idx)
    text = re.sub(r"(?<!\$)\$(?!\$)(.+?)(?<!\$)\$(?!\$)", repl_in, text)
    return text

def restore_math(html: str) -> str:
    def repl(m):
        idx = int(m.group(1))
        if idx < len(math_store):
            typ, code = math_store[idx]
            code_safe = code.replace("</script>", "<\\/script>")
            if typ == "inline":
                return f"\${code_safe}\$"
            else:
                return f"\$${code_safe}\$$"
        else:
            return m.group(0)
    return re.sub(r"MD2HTML_MATHPLC_(\d+)", repl, html)

def get_image_mime_type(img_path: Path) -> str:
    ext = img_path.suffix.lower()
    mime_map = {
        '.png': 'image/png', '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg',
        '.gif': 'image/gif', '.webp': 'image/webp', '.svg': 'image/svg+xml',
        '.mng': 'video/mng'
    }
    return mime_map.get(ext, 'application/octet-stream')

def embed_images(html: str, base_dir: Path) -> str:
    def repl(m):
        src = m.group(1).strip()
        if src.startswith("http") or src.startswith("data:"):
            return f'<img src="{src}" style="width:100%;max-width:100%;height:auto;display:block;margin:1em auto;" />'
        img_path = (base_dir / src).resolve()
        if not img_path.exists():
            return ''
        try:
            if img_path.suffix.lower() == ".svg":
                svg_content = img_path.read_text(encoding="utf-8")
                if 'width=' not in svg_content:
                    svg_content = svg_content.replace("<svg ", '<svg width="100%" ')
                if 'height=' not in svg_content:
                    svg_content = svg_content.replace("<svg ", '<svg height="auto" ')
                if "viewBox=" not in svg_content:
                    svg_content = svg_content.replace("<svg ", '<svg viewBox="0 0 100 100" ')
                svg_encoded = base64.b64encode(svg_content.encode("utf-8")).decode("ascii")
                return f'<img src="data:image/svg+xml;base64,{svg_encoded}" style="width:100%;max-width:100%;height:auto;display:block;margin:1em auto;" />'
            mime_type = get_image_mime_type(img_path)
            data = base64.b64encode(img_path.read_bytes()).decode("ascii")
            return f'<img src="data:{mime_type};base64,{data}" style="width:100%;max-width:100%;height:auto;display:block;margin:1em auto;" />'
        except Exception:
            return ''
    return re.sub(r'<img[^>]*src="([^"]+)"[^>]*>', repl, html, flags=re.IGNORECASE)

# =========================
# md → HTML
# =========================
def md_to_html(md_path: Path, output_dir: Path):
    output_dir.mkdir(parents=True, exist_ok=True)
    out_html = output_dir / f"{md_path.stem}.html"

    md_text = md_path.read_text(encoding="utf-8", errors="replace")
    md_text = strip_frontmatter(md_text)
    md_text = reescribir_enlaces(md_text, ".html")

    # 🔥 LIMPIAR ANTES
    md_text = eliminar_tablas_rotas(md_text)

    no_math = extract_math(md_text)

    md = markdown.Markdown(extensions=["fenced_code", "tables"])
    html_body = md.convert(no_math)
    html_body = restore_math(html_body)
    html_body = embed_images(html_body, md_path.parent)

    full_html = HTML_TEMPLATE.replace("__MD2HTML_BODY__", html_body)
    out_html.write_text(full_html, encoding="utf-8")

    print(f"  ✅ HTML generado: {out_html.name}")
    
# =========================
# md → PDF
# =========================
def md_to_pdf(md_path: Path, output_dir: Path):
    output_dir.mkdir(parents=True, exist_ok=True)
    out_pdf = output_dir / f"{md_path.stem}.pdf"

    md_text = md_path.read_text(encoding="utf-8", errors="replace")
    md_text = strip_frontmatter(md_text)
    md_text = reescribir_enlaces(md_text, ".pdf")
    md_text = reemplazar_prima_en_formulas(md_text)
    md_text = corregir_double_superscript(md_text)

    # 🔥 MISMA LIMPIEZA QUE HTML
    md_text = eliminar_tablas_rotas(md_text)

    no_math = extract_math(md_text)

    md = markdown.Markdown(extensions=["fenced_code", "tables"])
    html_body = md.convert(no_math)
    html_body = restore_math(html_body)
    html_body = embed_images(html_body, md_path.parent)

    full_html = HTML_TEMPLATE.replace("__MD2HTML_BODY__", html_body)

    tmp_html_path = output_dir / f"{md_path.stem}_temp.html"
    tmp_html_path.write_text(full_html, encoding="utf-8")

    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.set_viewport_size({"width": 794, "height": 1123})
        page.goto(tmp_html_path.absolute().as_uri())
        page.wait_for_load_state("networkidle")

        try:
            page.wait_for_function("typeof MathJax !== 'undefined'", timeout=10000)
            page.evaluate("""
                async () => {
                    if (MathJax && MathJax.startup) {
                        await MathJax.startup.promise;
                        await MathJax.typesetPromise();
                    }
                }
            """)
            page.wait_for_timeout(2000)
        except Exception as e:
            print(f"  ⚠️ MathJax error: {e}")

        page.pdf(
            path=str(out_pdf),
            format="A4",
            print_background=True,
            margin={"top": "15mm", "bottom": "15mm", "left": "15mm", "right": "15mm"},
            prefer_css_page_size=True
        )
        browser.close()

    tmp_html_path.unlink()
    print(f"  ✅ PDF generado: {out_pdf.name}")
# =========================
# Funciones para encontrar plantilla
# =========================
def encontrar_plantilla(search_dir: Path, extension: str) -> Path:
    """Busca plantilla libro.ott o libro.dotx en el directorio especificado"""
    nombre = f"libro.{extension}"
    
    candidato = search_dir / nombre
    if candidato.exists():
        print(f"  📄 Plantilla encontrada: {candidato}")
        return candidato
    
    candidato = Path(__file__).parent / nombre
    if candidato.exists():
        print(f"  📄 Plantilla encontrada: {candidato}")
        return candidato
    
    print(f"  ⚠️ No se encontró {nombre} en {search_dir}")
    return None

# =========================
# md → DOCX y ODT
# =========================
def limpiar_metadata_yaml(md_text: str) -> str:
    """Elimina bloques YAML y separadores <hr>"""
    lineas = md_text.split('\n')
    if lineas and lineas[0].strip() == '<hr>':
        end_index = -1
        for i in range(1, len(lineas)):
            if lineas[i].strip() == '<hr>':
                end_index = i
                break
        if end_index != -1:
            md_text = '\n'.join(lineas[end_index + 1:])
    
    lineas = md_text.split('\n')
    lineas = [l for l in lineas if l.strip() != '<hr>']
    return '\n'.join(lineas)

def md_to_docx(md_path: Path, output_dir: Path, original_dir: Path = None):
    output_dir.mkdir(parents=True, exist_ok=True)
    out_file = output_dir / f"{md_path.stem}.docx"
    
    md_text = md_path.read_text(encoding="utf-8", errors="replace")
    md_text = reemplazar_prima_en_formulas(md_text)
    md_text = limpiar_metadata_yaml(md_text)
    md_text = corregir_double_superscript(md_text)
    
    with tempfile.NamedTemporaryFile(mode='w', suffix='.md', delete=False, encoding='utf-8') as tmp:
        tmp.write(md_text)
        tmp_path = Path(tmp.name)
    
    try:
        search_dir = original_dir if original_dir else md_path.parent
        template_path = encontrar_plantilla(search_dir, "dotx")
        if template_path:
            subprocess.run([
                "pandoc", str(tmp_path), "-o", str(out_file),
                "--from", "markdown-raw_tex",
                "--mathjax", "--toc",
                "--reference-doc", str(template_path)
            ], check=True, capture_output=True)
        else:
            subprocess.run([
                "pandoc", str(tmp_path), "-o", str(out_file),
                "--from", "markdown-raw_tex",
                "--mathjax", "--toc"
            ], check=True, capture_output=True)
        print(f"  ✅ DOCX generado: {out_file.name}")
    except subprocess.CalledProcessError as e:
        print(f"  ❌ Error con pandoc: {e.stderr.decode() if e.stderr else e}")
    except FileNotFoundError:
        print("  ❌ pandoc no está instalado")
    finally:
        tmp_path.unlink()

def md_to_odt(md_path: Path, output_dir: Path, original_dir: Path = None):
    output_dir.mkdir(parents=True, exist_ok=True)
    out_file = output_dir / f"{md_path.stem}.odt"
    
    md_text = md_path.read_text(encoding="utf-8", errors="replace")
    md_text = reemplazar_prima_en_formulas(md_text)
    md_text = limpiar_metadata_yaml(md_text)
    md_text = corregir_double_superscript(md_text)
    
    with tempfile.NamedTemporaryFile(mode='w', suffix='.md', delete=False, encoding='utf-8') as tmp:
        tmp.write(md_text)
        tmp_path = Path(tmp.name)
    
    try:
        search_dir = original_dir if original_dir else md_path.parent
        template_path = encontrar_plantilla(search_dir, "ott")
        if template_path:
            subprocess.run([
                "pandoc", str(tmp_path), "-o", str(out_file),
                "--from", "markdown-raw_tex",
                "--mathjax", "--toc",
                "--reference-doc", str(template_path)
            ], check=True, capture_output=True)
        else:
            subprocess.run([
                "pandoc", str(tmp_path), "-o", str(out_file),
                "--from", "markdown-raw_tex",
                "--mathjax", "--toc"
            ], check=True, capture_output=True)
        print(f"  ✅ ODT generado: {out_file.name}")
    except subprocess.CalledProcessError as e:
        print(f"  ❌ Error con pandoc: {e.stderr.decode() if e.stderr else e}")
    except FileNotFoundError:
        print("  ❌ pandoc no está instalado")
    finally:
        tmp_path.unlink()
        
def eliminar_tablas_rotas(md_text: str) -> str:
    lineas = md_text.split("\n")
    nuevas = []
    buffer_tabla = []

    for l in lineas:
        if re.match(r'^\s*\|.*\|\s*$', l):
            buffer_tabla.append(l)
        else:
            if buffer_tabla:
                if len(buffer_tabla) >= 2:
                    nuevas.extend(buffer_tabla)
                buffer_tabla = []
            nuevas.append(l)

    return "\n".join(nuevas)


# =========================
# Función principal
# =========================
def main():
    if len(sys.argv) < 2:
        print("Uso: python md_to_pdf.py archivo.md | todos [--docx] [--odt] [--libro]")
        print("Ejemplos:")
        print("  python md_to_pdf.py todos                              # Modo automático (_TOT_ → LIBRO)")
        print("  python md_to_pdf.py todos --docx                       # Añade DOCX")
        print("  python md_to_pdf.py todos --libro                      # Fuerza LIBRO en todos")
        sys.exit(1)

    args = sys.argv[1:]
    base_dir = Path(__file__).resolve().parent
    md_dir = base_dir.parent
    
    generar_docx = "--docx" in args
    generar_odt = "--odt" in args
    forzar_libro = "--libro" in args
    
    titulo = "Teoría Einstein-VED"
    autor = "Víctor Estrada Díaz"
    
    for i, arg in enumerate(args):
        if arg == "--titulo" and i+1 < len(args):
            titulo = args[i+1]
        if arg == "--autor" and i+1 < len(args):
            autor = args[i+1]
    
    args = [a for a in args if not a.startswith("--")]
    
    pdf_dir = base_dir / OUTPUT_PDF_DIR
    html_dir = base_dir / OUTPUT_HTML_DIR
    docs_dir = base_dir / OUTPUT_DOCS_DIR
    
    print(f"🔍 Buscando archivos .md en: {md_dir.absolute()}")
    print(f"📝 DOCX: {'Sí' if generar_docx else 'No'}")
    print(f"📄 ODT: {'Sí' if generar_odt else 'No'}")
    print()

    def es_modo_libro(md_path: Path) -> bool:
        if forzar_libro:
            return True
        if md_path.stem.endswith("_libro"):
            return False
        return "_TOT_" in md_path.stem

    if len(args) == 1 and args[0].lower() == "todos":
        md_files = [f for f in md_dir.glob("*.md") 
                    if not f.name.startswith('_') 
                    and not f.stem.endswith("_libro")]
        if not md_files:
            print("❌ No hay archivos .md en:", md_dir)
            sys.exit(1)
        
        libros = [f for f in md_files if es_modo_libro(f)]
        articulos = [f for f in md_files if not es_modo_libro(f)]
        
        print(f"🎯 Procesando {len(md_files)} archivos...")
        if libros:
            print(f"   📚 LIBRO ({len(libros)})")
        if articulos:
            print(f"   📄 ARTÍCULOS ({len(articulos)})")
        print()
        
        if libros:
            print("=" * 60)
            print("📚 PROCESANDO LIBROS")
            print("=" * 60)
            for md_file in libros:
                print(f"▶ [LIBRO] {md_file.name}")
                libro_path, original_dir = procesar_libro(md_file, pdf_dir, titulo, autor)
                md_to_html(libro_path, html_dir)
                md_to_pdf(libro_path, pdf_dir)
                if generar_docx:
                    md_to_docx(libro_path, docs_dir, original_dir)
                if generar_odt:
                    md_to_odt(libro_path, docs_dir, original_dir)
                if libro_path.exists():
                    libro_path.unlink()
                    print(f"  🗑️ Eliminado temporal: {libro_path.name}")
                print()
        
        if articulos:
            print("=" * 60)
            print("📄 PROCESANDO ARTÍCULOS")
            print("=" * 60)
            for md_file in articulos:
                print(f"▶ [ARTÍCULO] {md_file.name}")
                md_to_html(md_file, html_dir)
                md_to_pdf(md_file, pdf_dir)
                if generar_docx:
                    md_to_docx(md_file, docs_dir)
                if generar_odt:
                    md_to_odt(md_file, docs_dir)
                print()
        
        print("✅ Proceso completado.")
        return

    for arg in args:
        if not arg.endswith(".md"):
            print(f"⚠️ Ignorando {arg}: no es .md")
            continue
        md_file = md_dir / arg
        if not md_file.exists():
            print(f"❌ {md_file} no existe")
            continue
        
        if es_modo_libro(md_file):
            print(f"▶ [LIBRO] {md_file.name}")
            libro_path, original_dir = procesar_libro(md_file, pdf_dir, titulo, autor)
            md_to_html(libro_path, html_dir)
            md_to_pdf(libro_path, pdf_dir)
            if generar_docx:
                md_to_docx(libro_path, docs_dir, original_dir)
            if generar_odt:
                md_to_odt(libro_path, docs_dir, original_dir)
            if libro_path.exists():
                libro_path.unlink()
                print(f"  🗑️ Eliminado temporal: {libro_path.name}")
        else:
            print(f"▶ [ARTÍCULO] {md_file.name}")
            md_to_html(md_file, html_dir)
            md_to_pdf(md_file, pdf_dir)
            if generar_docx:
                md_to_docx(md_file, docs_dir)
            if generar_odt:
                md_to_odt(md_file, docs_dir)
        print()

if __name__ == "__main__":
    main()