from pathlib import Path
import json
import re
import urllib.request
import urllib.error
import bibtexparser
from bibtexparser.bparser import BibTexParser
from bibtexparser.customization import convert_to_unicode

from .documento import Documento
from .md import Md


class Libro(Documento):

    def obtener_contenido_completo(self):
        if self._contenido_completo is not None:
            return self._contenido_completo

        base = self.md.with_suffix("")
        
        partes = []

        # ============================================================
        # 0. LICENCIA DESCARGADA DESDE LA WEB
        # ============================================================
        try:
            _, idioma_libro = self._obtener_base_y_idioma()
            url_licencia = f"https://estradad.es/licencia.php?idioma={idioma_libro}&raw=1"
            req = urllib.request.Request(url_licencia, headers={'User-Agent': 'Mozilla/5.0'})
            with urllib.request.urlopen(req, timeout=10) as response:
                licencia_texto = response.read().decode('utf-8')
            
            licencia_bloque = f"""
<div style="background: #f8f9fa; padding: 1.5rem 2rem; border-left: 5px solid #005a9c; margin-bottom: 2rem; border-radius: 4px; font-size: 0.95em;">
    <h3 style="margin-top: 0; color: #005a9c;">📜 Licencia de Uso</h3>
    <pre style="white-space: pre-wrap; font-family: inherit; margin: 0; line-height: 1.6;">
{licencia_texto}
    </pre>
</div>
"""
            partes.append(licencia_bloque)
            print(f"✅ Licencia cargada para idioma: {idioma_libro}")
        except Exception as e:
            print(f"⚠️ No se pudo cargar la licencia: {e}")
            partes.append("> *Licencia no disponible en este momento.*\n")

        # A1: .config -> Markdown
        config = base.with_suffix(".config")
        if config.exists():
            datos = json.loads(config.read_text(encoding="utf-8"))
            md = ["# " + datos.get("titulo_principal", self.nombre), ""]
            if datos.get("subtitulo"):
                md += [f"## {datos['subtitulo']}", ""]
            for k, v in datos.items():
                if k in ("titulo_principal", "subtitulo"):
                    continue
                md.append(f"**{k.replace('_',' ').title()}**: {v}")
            partes.append("\n".join(md))

        # A2: .ini (ya Markdown)
        ini = base.with_suffix(".ini")
        if ini.exists():
            partes.append(ini.read_text(encoding="utf-8", errors="replace"))

        # B: Marcador para índice automático
        partes.append("\n<!-- GENERAR_INDICE -->\n")

        # C: Contenido principal
        partes.append(self.md.read_text(encoding="utf-8", errors="replace"))

        # D: GLOSARIO (formateado bonito)
        glo_text = self._procesar_glosario(base)
        if glo_text:
            partes.append(glo_text)

        # E: BIBLIOGRAFÍA (formateada bonita)
        bib_text = self._procesar_bibliografia(base)
        if bib_text:
            partes.append(bib_text)

        # F: ÍNDICE ALFABÉTICO (desde .sdi)
        sdi_text = self._procesar_indice_alfabetico(base)
        if sdi_text:
            partes.append(sdi_text)

        self._contenido_completo = "\n\n".join(partes)
        return self._contenido_completo

    # ============================================================
    #  PROCESAR GLOSARIO (.glo)
    # ============================================================
    def _procesar_glosario(self, base):
        """Lee el archivo .glo y genera un glosario formateado en Markdown."""
        glo = base.with_suffix(".glo")
        if not glo.exists():
            return ""

        try:
            glosario = {}
            with open(glo, 'r', encoding='utf-8') as f:
                for line in f:
                    line = line.strip()
                    if not line or line.startswith('#'):
                        continue
                    if ';' in line:
                        termino, definicion = line.split(';', 1)
                        glosario[termino.lower()] = {
                            "termino": termino.strip(),
                            "definicion": definicion.strip()
                        }

            if not glosario:
                return ""

            lines = [
                '<div style="page-break-after: always;"></div>',
                '',
                '## Glosario',
                ''
            ]
            for key in sorted(glosario.keys()):
                entry = glosario[key]
                lines.append(f"**{entry['termino']}**")
                lines.append(f": {entry['definicion']}")
                lines.append("")

            return "\n".join(lines)

        except Exception as e:
            print(f"⚠️ Error al procesar .glo: {e}")
            return ""

    # ============================================================
    #  PROCESAR BIBLIOGRAFÍA (.bib)
    # ============================================================
    def _procesar_bibliografia(self, base):
        """Lee el archivo .bib y genera una bibliografía formateada en Markdown."""
        bib = base.with_suffix(".bib")
        if not bib.exists():
            return ""

        try:
            with open(bib, 'r', encoding='utf-8') as bibfile:
                parser = BibTexParser(common_strings=True)
                parser.customization = convert_to_unicode
                bib_database = bibtexparser.load(bibfile, parser=parser)

            if not bib_database.entries:
                return ""

            referencias = []
            for entry in bib_database.entries:
                author = entry.get('author', 'Autor desconocido')
                title = entry.get('title', 'Sin título')
                year = entry.get('year', 's.f.')
                journal = entry.get('journal', '')
                volume = entry.get('volume', '')
                number = entry.get('number', '')
                pages = entry.get('pages', '')
                doi = entry.get('doi', '')
                publisher = entry.get('publisher', '')
                booktitle = entry.get('booktitle', '')

                # Formato: Autor (Año). Título. Revista Volumen(Número), páginas. DOI
                ref_parts = []
                ref_parts.append(f"{author} ({year}).")
                ref_parts.append(f"*{title}*.")

                if journal:
                    ref_parts.append(f"*{journal}*")
                    if volume:
                        ref_parts.append(f"**{volume}**")
                        if number:
                            ref_parts.append(f"({number})")
                    if pages:
                        ref_parts.append(f"pp. {pages}.")
                elif booktitle:
                    ref_parts.append(f"In *{booktitle}*.")
                    if publisher:
                        ref_parts.append(publisher)
                elif publisher:
                    ref_parts.append(publisher)

                if doi:
                    ref_parts.append(f"DOI: [{doi}](https://doi.org/{doi})")

                ref_text = ' '.join(ref_parts)
                referencias.append(ref_text)

            # Ordenar alfabéticamente por autor
            referencias.sort()

            lines = [
                '<div style="page-break-after: always;"></div>',
                '',
                '## Bibliografía',
                ''
            ]
            for i, ref in enumerate(referencias, 1):
                lines.append(f"{i}. {ref}")
                lines.append("")

            return "\n".join(lines)

        except ImportError:
            print("⚠️  bibtexparser no instalado. Se usará bloque de código.")
            return f"## Bibliografía\n\n```bibtex\n{bib.read_text(encoding='utf-8', errors='replace')}\n```\n"
        except Exception as e:
            print(f"⚠️ Error al procesar .bib: {e}. Usando bloque de código.")
            return f"## Bibliografía\n\n```bibtex\n{bib.read_text(encoding='utf-8', errors='replace')}\n```\n"

    # ============================================================
    #  PROCESAR ÍNDICE ALFABÉTICO (.sdi)
    # ============================================================
    def _procesar_indice_alfabetico(self, base):
        """Lee el archivo .sdi y genera un índice alfabético en columnas."""
        sdi = base.with_suffix(".sdi")
        if not sdi.exists():
            return ""

        try:
            # Extraer términos del .sdi (formato: término; página; ...)
            terminos = []
            with open(sdi, 'r', encoding='utf-8') as f:
                for line in f:
                    line = line.strip()
                    if not line:
                        continue
                    termino = line.split(';', 1)[0].strip()
                    if termino:
                        terminos.append(termino)

            if not terminos:
                return ""

            # Agrupar por letra inicial
            letras = {}
            for termino in sorted(terminos):
                inicial = termino[0].upper()
                if inicial not in letras:
                    letras[inicial] = []
                letras[inicial].append(termino)

            lines = [
                '<div style="page-break-after: always;"></div>',
                '',
                '## Índice Alfabético',
                '',
                '<div style="column-count: 2; column-gap: 2em;">'
            ]

            for letra in sorted(letras.keys()):
                lines.append(f"**{letra}**")
                for termino in letras[letra]:
                    lines.append(f"• {termino}")
                lines.append("")  # espacio entre letras

            lines.append('</div>')
            lines.append('')

            return "\n".join(lines)

        except Exception as e:
            print(f"⚠️ Error al procesar .sdi: {e}")
            return ""

    # ============================================================
    #  MÉTODOS EXISTENTES (SIN CAMBIOS)
    # ============================================================
    def _generar_indice_markdown(self, texto):
        """Método legacy por compatibilidad."""
        out = ["<div style=\"page-break-after: always;\"></div>",
               "", "## Índice alfabético", ""]
        letra = None
        for linea in texto.splitlines():
            if not linea.strip():
                continue
            termino = linea.split(";", 1)[0].strip()
            if not termino:
                continue
            inicial = termino[0].upper()
            if inicial != letra:
                letra = inicial
                out.append(f"### {letra}")
                out.append("")
            out.append(f"- {termino}")
        return "\n".join(out)

    def _extraer_secciones(self, texto):
        secciones = []
        cab_actual = None
        bloque_actual = []
        lineas = texto.splitlines()
        
        for i, linea in enumerate(lineas):
            stripped = linea.lstrip()
            if stripped.startswith("#") and not stripped.startswith("##"):
                if len(stripped) > 1 and stripped[1] != '#':
                    if cab_actual is not None:
                        secciones.append((cab_actual, "\n".join(bloque_actual).strip()))
                    cab_actual = stripped.strip()
                    bloque_actual = []
                    continue
            if cab_actual is not None:
                bloque_actual.append(linea)
        
        if cab_actual is not None:
            secciones.append((cab_actual, "\n".join(bloque_actual).strip()))
        
        return secciones

    def _generar_articulo_unico(self, cab, contenido, nombre, abstract_texto, page_size, lista_articulos):
        if abstract_texto:
            contenido_final = f"{cab}\n\n{abstract_texto}\n\n{contenido}"
        else:
            contenido_final = f"{cab}\n\n{contenido}"

        class Ficticio:
            def __init__(self, path, contenido):
                self.md = Path(path)
                self._contenido = contenido
                self.nombre = self.md.stem
            def obtener_contenido_completo(self):
                return self._contenido

        doc_ficticio = Ficticio(f"{nombre}.md", contenido_final)
        md_obj = Md(doc_ficticio)

        try:
            html_obj = md_obj.html()
            html_obj.carpeta_salida = "articulos/htmls"
            html_obj.save()
        except Exception as e:
            print(f"   ❌ Error al generar HTML para {nombre}: {e}")
            return

        try:
            pdf_obj = html_obj.pdf(page_size=page_size)
            pdf_obj.carpeta_salida = "articulos/pdfs"
            pdf_obj.save()
        except Exception as e:
            print(f"   ❌ Error al generar PDF para {nombre}: {e}")

        try:
            docx_obj = html_obj.docx()
            docx_obj.carpeta_salida = "articulos/docxs"
            docx_obj.save()
        except Exception as e:
            print(f"   ❌ Error al generar DOCX para {nombre}: {e}")

        try:
            odt_obj = html_obj.odt()
            odt_obj.carpeta_salida = "articulos/odts"
            odt_obj.save()
        except Exception as e:
            print(f"   ❌ Error al generar ODT para {nombre}: {e}")

        lista_articulos.append(md_obj)

    def _obtener_base_y_idioma(self):
        stem = self.md.stem
        m = re.match(r'^([A-Z]{2})_(.+)', stem)
        if m:
            return m.group(2), m.group(1)
        else:
            return stem, "ES"

    def generar_articulos_individuales(self, output_dir="articulos",
                                       abstract_lang=None,
                                       page_size="6x9"):
        output_dir = Path(output_dir)
        output_dir.mkdir(parents=True, exist_ok=True)

        master_contenido = self.md.read_text(encoding="utf-8", errors="replace")
        print(f"📄 Longitud del contenido C: {len(master_contenido)} caracteres")

        print("\n📄 Primeras 20 líneas del contenido C:")
        lineas_muestra = master_contenido.splitlines()[:20]
        for i, linea in enumerate(lineas_muestra, 1):
            print(f"   {i:2d}: {repr(linea[:80])}")
        print()

        print("🔍 Líneas que comienzan con '#' (posibles encabezados):")
        todas_lineas = master_contenido.splitlines()
        for i, linea in enumerate(todas_lineas, 1):
            if linea.lstrip().startswith("#"):
                print(f"   Línea {i}: {repr(linea[:80])}")
        print()

        base_name, idioma_libro = self._obtener_base_y_idioma()
        print(f"📖 Libro: base='{base_name}', idioma contenido='{idioma_libro}'")

        all_abstracts = list(self.md.parent.glob("*.abstract"))
        abstract_files = []
        for f in all_abstracts:
            stem = f.stem
            if re.match(r'^[A-Z]{2}_', stem):
                if "_TOT_" in stem or not re.search(r'_\d+_', stem):
                    abstract_files.append(f)
        if not abstract_files:
            default_abstract = self.md.with_suffix(".abstract")
            if default_abstract.exists():
                abstract_files.append(default_abstract)

        print(f"📄 Archivos .abstract generales seleccionados: {[f.name for f in abstract_files]}")

        abstracts_by_num = {}
        for abs_file in abstract_files:
            stem = abs_file.stem
            lang_match = re.match(r'^([A-Z]{2})_', stem)
            lang = lang_match.group(1) if lang_match else 'default'

            contenido_abs = abs_file.read_text(encoding="utf-8", errors="replace")
            secciones_abs = self._extraer_secciones(contenido_abs)
            for cab, texto in secciones_abs:
                m = re.match(r'^#\s*[A-Z]{2}_(\d+)', cab)
                if m:
                    num = m.group(1)
                    if num not in abstracts_by_num:
                        abstracts_by_num[num] = {}
                    abstracts_by_num[num][lang] = texto
                    print(f"      → Indexado abstract para número {num} en idioma {lang}")

        arts = self._extraer_secciones(master_contenido)
        print(f"\n📊 Secciones encontradas en C: {len(arts)}")
        if not arts:
            print("❌ No se encontraron secciones. Verifica los encabezados '# ES_N:' o '# EN_N:'")
            return []

        print("🔹 Encabezados detectados (primeros 20):")
        for i, (cab, _) in enumerate(arts[:20]):
            print(f"   {i+1}: {cab[:80]}")
        if len(arts) > 20:
            print(f"   ... y {len(arts)-20} más")

        articulos_generados = []

        for cab, contenido in arts:
            m_base = re.match(r'^#\s*([A-Z]{2}_(\d+))', cab)
            if not m_base:
                print(f"⚠️ Encabezado sin código base: {cab[:50]}... (se omite)")
                continue
            codigo_base = m_base.group(1)
            num = m_base.group(2)

            if num in abstracts_by_num:
                idiomas_disponibles = list(abstracts_by_num[num].keys())
            else:
                idiomas_disponibles = []

            if abstract_lang:
                if abstract_lang in idiomas_disponibles:
                    idiomas_disponibles = [abstract_lang]
                else:
                    print(f"⚠️ No se encontró abstract en {abstract_lang} para el número {num}")
                    idiomas_disponibles = []

            if not idiomas_disponibles:
                print(f"📝 {codigo_base}: sin abstract, generando solo contenido")
                try:
                    self._generar_articulo_unico(cab, contenido, codigo_base, None, page_size, articulos_generados)
                except Exception as e:
                    print(f"   ❌ Error generando {codigo_base}: {e}")
                continue

            for lang in idiomas_disponibles:
                abstract_texto = abstracts_by_num[num][lang]
                nombre_completo = f"{codigo_base}_{lang}" if lang != 'default' else codigo_base
                print(f"✅ Generando {nombre_completo} (abstract en {lang})")
                try:
                    self._generar_articulo_unico(cab, contenido, nombre_completo, abstract_texto, page_size, articulos_generados)
                except Exception as e:
                    print(f"   ❌ Error generando {nombre_completo}: {e}")

        print(f"✅ Generados {len(articulos_generados)} artículos")
        return articulos_generados

    def __str__(self):
        return f"LIBRO     {self.nombre}"