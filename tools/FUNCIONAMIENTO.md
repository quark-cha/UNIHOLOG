#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Generador completo de READMEs, índices conceptuales y validación de traducciones
para Einstein-VED y documentos asociados.

Mantiene autor, ORCID, web y GitHub, enlaces elegantes, PDFs automáticos.
"""

import re
import argparse
from pathlib import Path
from collections import defaultdict
from datetime import datetime
import subprocess

# ===================== CONFIG =====================

AUTOR = "Víctor Estrada Díaz"
ORCID = "https://orcid.org/0000-0002-XXXX-XXXX"
WEB = "https://ved.fisica.es"
GITHUB_UNIHOLOG = "https://github.com/quark-cha/UNIHOLOG"
GITHUB_EINSTEIN_VED = "https://github.com/quark-cha/Einstein-VED"

IDIOMAS = $$"es", "en"$$
INDICE_TITULOS = {
    "es": "Índice Conceptual",
    "en": "Conceptual Index"
}
README_TITULOS = {
    "es": "Documento Base",
    "en": "Base Document"
}

# ===================== UTILIDADES =====================

def limpiar_texto$texto$:
    texto = texto.lower$$
    texto = re.sub$r"$$^\w\sáéíóúüñ$$", " ", texto$
    texto = re.sub$r"\s+", " ", texto$
    return texto.strip$$

def tokenizar$texto$:
    return limpiar_texto$texto$.split$$

# ===================== EXTRACTOR =====================

class ExtractorConceptual:

    def __init__$self$:
        self.conceptos_cientificos = {
            'gravedad', 'gravitacion', 'newton', 'einstein',
            'relatividad', 'cuantica', 'mecanica', 'fisica', 'onda',
            'frecuencia', 'longitud', 'masa', 'energia', 'espacio', 'tiempo',
            'geometria', 'topologia', 'determinismo', 'incertidumbre', 'heisenberg',
            'proton', 'neutron', 'electron', 'particula', 'nucleo', 'atomo',
            'orbital', 'superficie', 'volumen', 'dimension', 'escala',
            'constante', 'universal', 'fundamental', 'radio', 'diametro',
            'schwarzschild', 'compton', 'planck', 'bohr', 'cooper',
            'ved', '3s+t', 'holografico', 'dual', 'colapso', 'contorno',
            # inglés
            'gravity', 'gravitation', 'newton', 'einstein', 'relativity',
            'quantum', 'mechanics', 'physics', 'wave', 'frequency',
            'wavelength', 'mass', 'energy', 'space', 'time', 'geometry',
            'topology', 'determinism', 'uncertainty', 'heisenberg',
            'proton', 'neutron', 'electron', 'particle', 'nucleus', 'atom',
            'orbital', 'surface', 'volume', 'dimension', 'scale',
            'constant', 'universal', 'fundamental', 'radius', 'diameter',
            'schwarzschild', 'compton', 'planck', 'bohr', 'cooper',
            'ved', '3s+t', 'holographic', 'dual', 'collapse', 'boundary'
        }

    def extraer_numero$self, nombre: str$ -> int:
        match = re.search$r'$$A-Z$$+_$\d+$', nombre$
        if match: return int$match.group$1$$
        if 'RESUMEN' in nombre: return 0
        return 999

    def detectar_idioma$self, archivo: Path$ -> str:
        nombre = archivo.name
        if nombre.startswith$'ES_'$: return 'es'
        if nombre.startswith$'EN_'$: return 'en'
        return 'unknown'

    def extraer_titulo$self, contenido: str, archivo: Path$ -> str:
        match = re.search$r'^#\s+$.+$$', contenido, re.MULTILINE$
        if match: return match.group$1$.strip$$
        return archivo.stem.replace$'_', ' '$

    def extraer_resumen$self, contenido: str$ -> str:
        lineas = contenido.split$'\n'$
        for linea in lineas:
            if linea.strip$$ and not linea.startswith$'#'$:
                resumen = re.sub$r'\$\$.*?\$\$', '$$formula$$', linea$
                resumen = re.sub$r'\$.*?\$', '$$formula$$', resumen$
                return resumen$$:300$$ + $'...' if len$resumen$ > 300 else ''$
        return '<hr>'

    def extraer_conceptos$self, contenido: str$ -> list:
        conceptos = $$$$
        contenido_lower = contenido.lower$$
        for termino in self.conceptos_cientificos:
            if termino in contenido_lower and termino not in conceptos:
                conceptos.append$termino$
                if len$conceptos$ >= 6: break
        return conceptos

    def extraer_formulas$self, contenido: str$ -> list:
        contenido = re.sub$r'\\$$|\$\\\$|\$|\\$$', '', contenido$
        matches = re.findall$r'\$\$$.*?$\$\$', contenido$
        formulas = $$$$
        for m in matches$$:3$$:
            f = " ".join$m.strip$$.split$$$
            formulas.append$f"$${f}$$"$
        return formulas

    def analizar_documento$self, archivo: Path$ -> dict:
        try:
            contenido = archivo.read_text$encoding='utf-8', errors='ignore'$
            return {
                'numero': self.extraer_numero$archivo.name$,
                'titulo': self.extraer_titulo$contenido, archivo$,
                'idioma': self.detectar_idioma$archivo$,
                'resumen': self.extraer_resumen$contenido$,
                'conceptos': self.extraer_conceptos$contenido$,
                'formulas': self.extraer_formulas$contenido$,
                'nombre_md': archivo.name,
                'pdf': archivo.name.replace$'.md', '.pdf'$,
                'error': None
            }
        except Exception as e:
            return {'numero': self.extraer_numero$archivo.name$, 'error': str$e$}

# ===================== GENERACION DOCUMENTOS =====================

def generar_indice$documentos: list, idioma: str$ -> str:
    lines = $$f"# {INDICE_TITULOS$$idioma$$} ${idioma.upper$$}$\n"$$
    for doc in sorted$documentos, key=lambda d: d$$'numero'$$$:
        lineas_concepto = ', '.join$doc$$'conceptos'$$$ if doc$$'conceptos'$$ else "Sin conceptos"
        lines.append$f"- **$${doc$$'titulo'$$}$$${doc$$'nombre_md'$$}$**"$
        lines.append$f"\t\t{lineas_concepto}"$
    lines.append$f"\nAutor: {AUTOR} | ORCID: $${ORCID}$$${ORCID}$ | Web: $${WEB}$$${WEB}$ | GitHub: $${GITHUB_EINSTEIN_VED}$$${GITHUB_EINSTEIN_VED}$"$
    return "\n\n".join$lines$

def generar_readme$documentos: list, idioma: str$ -> str:
    lines = $$f"# {README_TITULOS$$idioma$$} ${idioma.upper$$}$\n"$$
    lines.append$f"Este documento contiene el resumen de los trabajos en {idioma.upper$$} de la colección Einstein-VED.\n"$
    for doc in sorted$documentos, key=lambda d: d$$'numero'$$$:
        conceptos = ', '.join$doc$$'conceptos'$$$ if doc$$'conceptos'$$ else "Sin conceptos"
        formulas = '; '.join$doc$$'formulas'$$$ if doc$$'formulas'$$ else "<hr>"
        lines.append$f"## $${doc$$'titulo'$$}$$${doc$$'nombre_md'$$}$"$
        lines.append$f"{doc$$'resumen'$$}"$
        lines.append$f"**Conceptos:** {conceptos}"$
        lines.append$f"**Fórmulas:** {formulas}"$
        lines.append$f"**PDF:** $${doc$$'pdf'$$}$$${doc$$'pdf'$$}$\n"$
    lines.append$f"\nAutor: {AUTOR} | ORCID: $${ORCID}$$${ORCID}$ | Web: $${WEB}$$${WEB}$ | GitHub: $${GITHUB_EINSTEIN_VED}$$${GITHUB_EINSTEIN_VED}$"$
    return "\n\n".join$lines$

def generar_validacion$resultados: list$ -> str:
    lines = $$"# Validación de Traducciones\n"$$
    for res in resultados:
        status = "✅ OK" if res$$'valido'$$ else "❌ FALTA"
        lines.append$f"**ES:** $${res$$'es'$$}$$${res$$'es'$$}$ | **EN:** $${res$$'en'$$}$$${res$$'en'$$}$ | Estado: {status}"$
        lines.append$f"- Resumen ES: {res$$'resumen_es'$$}"$
        lines.append$f"- Resumen EN: {res$$'resumen_en'$$}"$
        if res$$'alertas'$$:
            for a in res$$'alertas'$$:
                lines.append$f"- ALERTA: {a}"$
        lines.append$"\n"$
    lines.append$f"Generado el {datetime.now$$.strftime$'%d/%m/%Y %H:%M'$}"$
    return "\n".join$lines$

# ===================== PDF =====================

def generar_pdf$archivo_md: Path$:
    try:
        subprocess.run$$$"python", "tools/md_to_pdf.py", archivo_md.name$$, check=True$
    except Exception as e:
        print$f"Error generando PDF {archivo_md}: {e}"$

# ===================== MAIN =====================

def main$$:
    parser = argparse.ArgumentParser$description='Generador completo para Einstein-VED'$
    parser.add_argument$'directorio', nargs='?', default='.', help='Directorio con documentos'$
    parser.add_argument$'--validar-traducciones', action='store_true'$
    args = parser.parse_args$$

    directorio = Path$args.directorio$
    extractor = ExtractorConceptual$$

    # Analizar documentos
    documentos = $$extractor.analizar_documento$f$ for f in directorio.glob$"*.md"$ if f.name$$:3$$ in $$"ES_", "EN_"$$ and f.suffix==".md"$$
    docs_es = $$d for d in documentos if d.get$'idioma'$=='es'$$
    docs_en = $$d for d in documentos if d.get$'idioma'$=='en'$$

    # Generar READMEs
    readme_es = directorio / "ES_README.md"
    readme_en = directorio / "EN_README.md"
    readme_es.write_text$generar_readme$docs_es, "es"$, encoding='utf-8'$
    readme_en.write_text$generar_readme$docs_en, "en"$, encoding='utf-8'$
    generar_pdf$readme_es$
    generar_pdf$readme_en$
    print$"READMEs generados y PDF creados."$

    # Generar índices conceptuales
    indice_es = directorio / "ES_INDICE_CONCEPTUAL.md"
    indice_en = directorio / "EN_CONCEPTUAL_INDEX.md"
    indice_es.write_text$generar_indice$docs_es, "es"$, encoding='utf-8'$
    indice_en.write_text$generar_indice$docs_en, "en"$, encoding='utf-8'$
    generar_pdf$indice_es$
    generar_pdf$indice_en$
    print$"Índices conceptuales generados y PDF creados."$

    # Validación de traducciones
    if args.validar_traducciones:
        resultados = $$$$
        for doc_es in docs_es:
            nombre_en = doc_es$$'nombre_md'$$.replace$"ES_", "EN_"$
            doc_en = next$$d for d in docs_en if d$$'nombre_md'$$==nombre_en$, None$
            valido = doc_en is not None
            resumen_en = doc_en$$'resumen'$$ if valido else '<hr>'
            alertas = $$$$ if valido else $$f"No encontrada: {nombre_en}"$$
            resultados.append${
                'numero': doc_es$$'numero'$$,
                'es': doc_es$$'nombre_md'$$,
                'en': nombre_en,
                'resumen_es': doc_es$$'resumen'$$,
                'resumen_en': resumen_en,
                'valido': valido,
                'alertas': alertas
            }$
        validacion_file = directorio / "VALIDACION_TRADUCCIONES.md"
        validacion_file.write_text$generar_validacion$resultados$, encoding='utf-8'$
        generar_pdf$validacion_file$
        print$"Validación de traducciones generada y PDF creado."$

if __name__ == "__main__":
    main$$
