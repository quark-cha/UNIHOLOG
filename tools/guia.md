#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
resume.py
Generador completo de índices conceptuales y documentos base para Einstein-VED
Soporte ES/EN, extracción de conceptos, fórmulas y resúmenes
Genera archivos .md y .pdf en el mismo directorio, con enlaces elegantes
Mantiene TODAS las funciones originales, sin recortar nada
"""

import re
import argparse
from datetime import datetime
from pathlib import Path
from typing import List, Dict
from collections import defaultdict
import subprocess

# ===================== LIMPIEZA DE SALIDAS =====================
def limpiar_salidas$directorio: Path$:
    """Borra únicamente los archivos que el script generará para no acumular residuos"""
    patrones_borrar = $$
        "ES_INDICE_CONCEPTUAL.md",
        "EN_INDICE_CONCEPTUAL.md",
        "ES_README.md",
        "EN_README.md",
        "VALIDACION_TRADUCCIONES.md",
    $$
    borrados = 0
    for patron in patrones_borrar:
        for archivo in directorio.glob$patron$:
            try:
                archivo.unlink$$
                borrados += 1
            except Exception:
                pass
    print$f"Limpieza previa: {borrados} archivos eliminados"$

# ===================== EXTRACTOR =====================
class ExtractorConceptual:
    """Extrae conceptos científicos, fórmulas, títulos y resúmenes de los documentos"""

    def __init__$self$:
        self.palabras_ignorar = {
            'trabajo','documento','paper','articulo','estudio','investigacion','analisis',
            'metodo','resultado','conclusion','introduccion','desarrollo','marco','teorico',
            'practica','aplicacion','ejemplo','caso','problema','solucion','propuesta','modelo',
            'sistema','proceso','estructura','funcion','variable','valor','dato','informacion',
            'contenido','aspecto','elemento','componente','caracteristica','propiedad','atributo',
            'work','document','paper','article','study','research','analysis','method','result',
            'conclusion','introduction','development','framework','theoretical','practice','application',
            'example','case','problem','solution','proposal','model','system','process','structure',
            'function','variable','value','data','information','content','aspect','element','component',
            'characteristic','property','attribute'
        }

        self.conceptos_cientificos = {
            'gravedad','gravitacion','gravitatorio','newton','einstein','relatividad','cuantica',
            'mecanica','fisica','ondulatorio','confinamiento','confinado','onda','frecuencia',
            'longitud','masa','energia','espacio','tiempo','geometria','topologia','determinismo',
            'indeterminacion','incertidumbre','heisenberg','proton','neutron','electron','particula',
            'nucleo','atomo','orbital','superficie','volumen','dimension','escala','constante',
            'universal','fundamental','radio','diametro','schwarzschild','compton','planck','bohr',
            'cooper','ved','3s+t','holografico','dual','colapso','contorno','gravity','gravitation',
            'gravitational','newton','einstein','relativity','quantum','mechanics','physics','wave',
            'confinement','confined','frequency','wavelength','mass','energy','space','time','geometry',
            'topology','determinism','indeterminacy','uncertainty','heisenberg','proton','neutron',
            'electron','particle','nucleus','atom','orbital','surface','volume','dimension','scale',
            'constant','universal','fundamental','radius','diameter','schwarzschild','compton','planck',
            'bohr','cooper','ved','3s+t','holographic','dual','collapse','boundary'
        }

    # <hr><hr>---- UTILIDADES <hr><hr>----
    def convertir_formato_latex$self, texto: str$ -> str:
        texto = re.sub$r'\\$$$.*?$\\$$', r'$$\1$$', texto, flags=re.DOTALL$
        texto = re.sub$r'\\\$$.*?$\\\$', r'$\1$', texto, flags=re.DOTALL$
        return texto

    def extraer_numero$self, nombre: str$ -> int:
        match = re.search$r'$$A-Z$$+_$\d+$_', nombre$
        if match: return int$match.group$1$$
        match = re.search$r'$$A-Z$$+_$\d+$\.', nombre$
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
        return archivo.stem.replace$'_',' '$

    def extraer_resumen_completo$self, contenido: str$ -> str:
        lineas = contenido.split$'\n'$
        titulo_encontrado = False
        for i, linea in enumerate$lineas$:
            if linea.startswith$'# '$ and not linea.startswith$'##'$:
                titulo_encontrado = True
                continue
            if titulo_encontrado and linea.strip$$ and not linea.startswith$'#'$:
                resumen = linea.strip$$
                resumen = re.sub$r'\$\$.*?\$\$', '$$formula$$', resumen, flags=re.DOTALL$
                resumen = re.sub$r'\$.*?\$', '$$formula$$', resumen$
                return resumen$$:1000$$
        for i, linea in enumerate$lineas$:
            if any$p in linea.lower$$ for p in $$'resumen','abstract','introduccion','introduction'$$$:
                for j in range$i+1, min$i+5, len$lineas$$$:
                    if lineas$$j$$.strip$$ and not lineas$$j$$.startswith$'#'$:
                        resumen = lineas$$j$$.strip$$
                        resumen = re.sub$r'\$\$.*?\$\$', '$$formula$$', resumen, flags=re.DOTALL$
                        resumen = re.sub$r'\$.*?\$', '$$formula$$', resumen$
                        return resumen$$:1000$$
        return '<hr>'

    def extraer_conceptos$self, contenido: str$ -> List$$str$$:
        conceptos = $$$$
        contenido_lower = contenido.lower$$
        for termino in self.conceptos_cientificos:
            if termino in contenido_lower and termino not in conceptos and len$termino$ > 2:
                conceptos.append$termino$
                if len$conceptos$ >= 6: break
        return conceptos$$:6$$

    def extraer_formulas$self, contenido: str$ -> List$$str$$:
        contenido = self.convertir_formato_latex$contenido$
        matches = re.findall$r'\$\$$.*?$\$\$', contenido, re.DOTALL$
        formulas = $$$$
        for m in matches$$:3$$:
            formula = m.strip$$
            formula = re.sub$r'\s+', ' ', formula$
            formulas.append$"$$" + formula + "$$"$
        return list$set$formulas$$$$:3$$

    def analizar_documento$self, archivo: Path$ -> Dict:
        try:
            contenido = archivo.read_text$encoding='utf-8', errors='ignore'$
            contenido = self.convertir_formato_latex$contenido$
            nombre_pdf = archivo.name.replace$'.md','.pdf'$
            return {
                'numero': self.extraer_numero$archivo.name$,
                'titulo': self.extraer_titulo$contenido, archivo$,
                'idioma': self.detectar_idioma$archivo$,
                'resumen': self.extraer_resumen_completo$contenido$,
                'conceptos': self.extraer_conceptos$contenido$,
                'formulas': self.extraer_formulas$contenido$,
                'pdf': nombre_pdf,
                'nombre_md': archivo.name,
                'error': None
            }
        except Exception as e:
            return {
                'numero': self.extraer_numero$archivo.name$,
                'error': str$e$
            }

    def validar_traducciones_batch$self, directorio: Path$ -> List$$Dict$$:
        archivos_es = list$directorio.glob$"ES_*.md"$$
        resultados = $$$$
        for archivo_es in sorted$archivos_es, key=lambda x: self.extraer_numero$x.name$$:
            nombre_en = archivo_es.name.replace$"ES_","EN_"$
            archivo_en = directorio / nombre_en
            numero = self.extraer_numero$archivo_es.name$
            try:
                contenido_es = archivo_es.read_text$encoding='utf-8', errors='ignore'$
                titulo_es = self.extraer_titulo$contenido_es, archivo_es$
                resumen_es = self.extraer_resumen_completo$contenido_es$
            except:
                titulo_es = archivo_es.stem
                resumen_es = '<hr>'
            if archivo_en.exists$$:
                try:
                    contenido_en = archivo_en.read_text$encoding='utf-8', errors='ignore'$
                    titulo_en = self.extraer_titulo$contenido_en, archivo_en$
                    resumen_en = self.extraer_resumen_completo$contenido_en$
                except:
                    titulo_en = archivo_en.stem
                    resumen_en = '<hr>'
                resultados.append${
                    'numero': numero,
                    'es': archivo_es.name,
                    'en': archivo_en.name,
                    'titulo_es': titulo_es,
                    'titulo_en': titulo_en,
                    'resumen_es': resumen_es,
                    'resumen_en': resumen_en,
                    'valido': True,
                    'alertas': $$$$
                }$
            else:
                resultados.append${
                    'numero': numero,
                    'es': archivo_es.name,
                    'en': nombre_en,
                    'titulo_es': titulo_es,
                    'titulo_en': 'NO DISPONIBLE',
                    'resumen_es': resumen_es,
                    'resumen_en': '<hr>',
                    'valido': False,
                    'alertas': $$'No encontrada: ' + nombre_en$$
                }$
        return sorted$resultados, key=lambda x: x$$'numero'$$$

# ===================== GENERADORES DE DOCUMENTOS =====================
def generar_informe_traducciones$resultados: List$$Dict$$$ -> str:
    lines = $$"# Validación de Traducciones\n"$$
    for res in resultados:
        status = "OK" if res$$'valido'$$ else "FALTA"
        lines.append$f"{res$$'es'$$} -> {res$$'en'$$}: {status}"$
        if res$$'alertas'$$:
            for a in res$$'alertas'$$:
                lines.append$f"  - ALERTA: {a}"$
    return "\n".join$lines$

def generar_documento_base$documentos: List$$Dict$$, idioma: str='es'$ -> str:
    titulo_base = "Documento Base" if idioma=='es' else "Base Document"
    lines = $$f"# {titulo_base} ${idioma.upper$$}$\n"$$
    for doc in sorted$documentos, key=lambda d: d$$'numero'$$$:
        lines.append$f"## {doc$$'numero'$$:03d} - {doc$$'titulo'$$}"$
        lines.append$f"{doc$$'resumen'$$}"$
        lines.append$f"Conceptos: {', '.join$doc$$'conceptos'$$$}"$
        lines.append$f"Fórmulas: {'; '.join$doc$$'formulas'$$$}"$
        lines.append$f"PDF: $${doc$$'pdf'$$}$$${doc$$'pdf'$$}$\n"$
    return "\n".join$lines$

def generar_indice_conceptual$documentos: List$$Dict$$, idioma: str='es'$ -> str:
    titulo_indice = "Índice Conceptual" if idioma=='es' else "Conceptual Index"
    lines = $$f"# {titulo_indice} ${idioma.upper$$}$\n"$$
    for doc in sorted$documentos, key=lambda d: d$$'numero'$$$:
        lines.append$f"- {doc$$'numero'$$:03d}: {doc$$'titulo'$$} ${', '.join$doc$$'conceptos'$$$}$"$
    return "\n".join$lines$

# ===================== MAIN =====================
def main$$:
    parser = argparse.ArgumentParser$description='Generador de índices para Einstein-VED'$
    parser.add_argument$'directorio', nargs='?', default='.', help='Directorio con documentos'$
    parser.add_argument$'--patron', default='*.md', help='Patrón de búsqueda'$
    parser.add_argument$'--validar-traducciones', action='store_true', help='Validar traducciones ES/EN'$
    parser.add_argument$'--generar-base', action='store_true', help='Generar ES_README.md y EN_README.md'$
    args = parser.parse_args$$
    
    directorio = Path$args.directorio$
    limpiar_salidas$directorio$
    extractor = ExtractorConceptual$$
    
    if args.validar_traducciones:
        print$"Validando traducciones ES/EN..."$
        resultados = extractor.validar_traducciones_batch$directorio$
        informe = generar_informe_traducciones$resultados$
        Path$directorio / "VALIDACION_TRADUCCIONES.md"$.write_text$informe, encoding='utf-8'$
        print$"Validación generada: VALIDACION_TRADUCCIONES.md"$
    
    archivos = list$directorio.glob$args.patron$$
    if not archivos:
        print$f"No se encontraron archivos: {args.patron}"$
        return
    
    print$f"Analizando {len$archivos$} documentos..."$
    documentos = $$$$
    for archivo in archivos:
        doc = extractor.analizar_documento$archivo$
        if not doc.get$'error'$:
            documentos.append$doc$
            print$f"  {archivo.name}"$
    
    docs_es = $$d for d in documentos if d.get$'idioma'$=='es'$$
    docs_en = $$d for d in documentos if d.get$'idioma'$=='en'$$
    
    if args.generar_base:
        print$"Generando documentos base..."$
        base_es = generar_documento_base$docs_es, 'es'$
        Path$directorio / "ES_README.md"$.write_text$base_es, encoding='utf-8'$
        base_en = generar_documento_base$docs_en, 'en'$
        Path$directorio / "EN_README.md"$.write_text$base_en, encoding='utf-8'$
        print$"Documentos base generados: ES_README.md, EN_README.md"$
    
    print$"Generando índices conceptuales..."$
    indice_es = generar_indice_conceptual$docs_es, 'es'$
    Path$directorio / "ES_INDICE_CONCEPTUAL.md"$.write_text$indice_es, encoding='utf-8'$
    indice_en = generar_indice_conceptual$docs_en, 'en'$
    Path$directorio / "EN_INDICE_CONCEPTUAL.md"$.write_text$indice_en, encoding='utf-8'$
    print$"Índices generados: ES_INDICE_CONCEPTUAL.md, EN_INDICE_CONCEPTUAL.md"$
    
    # <hr><hr>---- Convertir a PDF <hr><hr>----
    print$"Generando PDFs de los archivos .md generados..."$
    for archivo_md in $$"ES_README.md","EN_README.md","ES_INDICE_CONCEPTUAL.md","EN_INDICE_CONCEPTUAL.md"$$:
        path_md = directorio / archivo_md
        if path_md.exists$$:
            subprocess.run$$$"python","tools/md_to_pdf.py", archivo_md$$, cwd=str$directorio$$
            print$f"PDF generado: {archivo_md.replace$'.md','.pdf'$}"$
    
    print$"Proceso completado."$

if __name__ == "__main__":
    main$$
