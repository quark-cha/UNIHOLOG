import sys
import re
import tempfile
from pathlib import Path
import markdown
from playwright import sync_playwright
import base64
import matplotlib as mpl

# =========================
# Configuración de Matplotlib para CJK
# =========================
#mpl.rcParams['font.family'] = 'Noto Sans CJK SC'
#mpl.rcParams['svg.fonttype'] = 'none'

# =========================
# Plantilla HTML segura
# =========================
HTML_TEMPLATE = """<!doctype html>
<html>
<head>
<meta charset="utf-8">

<style>
* {{
    box-sizing: border-box;
}}
body {{
    font-family: "Noto Sans SC", sans-serif;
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
code {{
    font-family: monospace;
}}
table {{
    width: 100% !important;
    max-width: 100% !important;
    border-collapse: collapse;
}}
</style>

<script>
window.MathJax = {{
  tex: {{
    inlineMath: [['\\\$','\\\$'], ['$', '$']],
    displayMath: [['$$','$$'], ['\\\$$','\\\$$']]
  }},
  svg: {{ fontCache: 'global' }}
}};
</script>
<script src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-svg.js"></script>
</head>
<body>
<div class="container">
__MD2PDF_BODY__
</div>
</body>
</html>
"""

# =========================
# Quitar frontmatter YAML
# =========================
def strip_frontmatter(md_text: str) -> str:
    if md_text.startswith('<hr>'):
        parts = md_text.split('<hr>', 2)
        if len(parts) == 3:
            return parts[2].lstrip()
    return md_text

# =========================
# Manejo de matemáticas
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

    def repl_br(m):
        idx = len(math_store)
        math_store.append(("display", m.group(1)))
        return MATH_PLACEHOLDER.format(idx)
    text = re.sub(r"\\$$\s*([\s\S]+?)\s*\\$$", repl_br, text)

    def repl_in(m):
        idx = len(math_store)
        math_store.append(("inline", m.group(1)))
        return MATH_PLACEHOLDER.format(idx)
    text = re.sub(r"(?<!\$ )\$(?!\$ )([^$\n]+?)(?<!\$ )\$(?!\$ )", repl_in, text)

    return text

def restore_math(html: str) -> str:
    def repl(m):
        idx = int(m.group(1))
        typ, code = math_store[idx]
        code_safe = code.replace("</script>", "<\\/script>")
        return f"\${code_safe}\$" if typ == "inline" else f"\$${code_safe}\$$"
    return re.sub(r"MD2HTML_MATHPLC_(\d+)", repl, html)

# =========================
# Manejo de imágenes
# =========================
def get_image_mime_type(img_path: Path) -> str:
    ext = img_path.suffix.lower()
    mime_map = {
        '.png': 'image/png',
        '.jpg': 'image/jpeg',
        '.jpeg': 'image/jpeg',
        '.gif': 'image/gif',
        '.webp': 'image/webp',
        '.svg': 'image/svg+xml',
        '.mng': 'video/mng'
    }
    return mime_map.get(ext, 'application/octet-stream')

def embed_images(html: str, base_dir: Path) -> str:
    def repl(m):
        src = m.group(1).strip()

        if src.startswith("http") or src.startswith("data:"):
            return (
                f'<img src="{src}" style="width:100%;max-width:100%;height:auto;display:block;margin:1em auto;" />'
            )

        img_path = (base_dir / src).resolve()
        if not img_path.exists():
            return f'<div style="background:#ffebee;padding:10px;border:1px solid red;"> Imagen no encontrada: {src}</div>'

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

                return (
                    f'<img src="data:image/svg+xml;base64,{svg_encoded}" '
                    f'style="width:100%;max-width:100%;height:auto;display:block;margin:1em auto;" />'
                )

            mime_type = get_image_mime_type(img_path)
            data = base64.b64encode(img_path.read_bytes()).decode("ascii")

            return (
                f'<img src="data:{mime_type};base64,{data}" '
                f'style="width:100%;max-width:100%;height:auto;display:block;margin:1em auto;" />'
            )

        except Exception:
            return f'<div style="background:#ffebee;padding:10px;border:1px solid red;"> Error cargando imagen: {src}</div>'

    return re.sub(r'<img[^>]*src="([^"]+)"[^>]*>', repl, html, flags=re.IGNORECASE)

# =========================
# Conversión Markdown -> PDF
# =========================
def md_to_pdf(md_path: Path):
    out_pdf = md_path.with_suffix(".pdf")
    # Lectura robusta de Markdown, reemplaza caracteres inválidos
    md_text = md_path.read_text(encoding="utf-8", errors="replace")
    md_text = strip_frontmatter(md_text)
    no_math = extract_math(md_text)

    md = markdown.Markdown(extensions=["fenced_code", "tables"])
    html_body = md.convert(no_math)
    html_body = restore_math(html_body)
    html_body = embed_images(html_body, md_path.parent)
    full_html = HTML_TEMPLATE.replace("__MD2PDF_BODY__", html_body)

    with tempfile.NamedTemporaryFile("w", encoding="utf-8", suffix=".html", delete=False) as f:
        tmp_html_path = Path(f.name)
        f.write(full_html)

    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.set_viewport_size({"width": 794, "height": 1123})
        page.goto(tmp_html_path.as_uri())
        page.wait_for_timeout(5000)
        try:
            page.evaluate("""
                if (window.MathJax) {
                    return MathJax.typesetPromise();
                }
                return Promise.resolve();
            """)
            page.wait_for_timeout(2000)
        except:
            pass
        page.pdf(
            path=str(out_pdf),
            format="A4",
            print_background=True,
            margin={"top": "15mm", "bottom": "15mm", "left": "15mm", "right": "15mm"},
            prefer_css_page_size=True
        )
        browser.close()

    try:
        tmp_html_path.unlink()
    except:
        pass

    print(f" PDF generado: {out_pdf}")

# =========================
# Main con soporte para varios archivos y 'todos'
# =========================
def main():
    if len(sys.argv) < 2:
        print("Uso:")
        print("  python md_to_pdf.py archivo.md")
        print("  python md_to_pdf.py archivo1.md archivo2.md ...")
        print("  python md_to_pdf.py todos")
        sys.exit(1)

    args = sys.argv[1:]

    import os
    from pathlib import Path
    
    base_dir = Path(__file__).resolve().parent
    md_dir = base_dir.parent
        
    # <hr><hr><hr><hr><hr><hr><hr><hr>--
    # Opción: todos
    # <hr><hr><hr><hr><hr><hr><hr><hr>--
    if len(args) == 1 and args[0].lower() == "todos":
        
        md_files = list(md_dir.glob("*.md"))
        if not md_files:
            print("No hay archivos .md en el directorio:", md_dir)
            sys.exit(1)
        print(f"Procesando {len(md_files)} archivos en: {md_dir}")
        for md_file in md_files:
            md_to_pdf(md_file)
        return

    for arg in args:
        if not ".md" in arg:
            print (f"Archivo {arg} no es un .md")
            continue
        # Construimos path relativo a la raíz del proyecto
        md_file = md_dir / arg

        if not md_file.exists():
            print(f"ERROR: no existe {md_file}")
            continue
        md_to_pdf(md_file)

if __name__ == "__main__":
    main()
