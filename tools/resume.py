#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Generador de READMEs e índices para Einstein-VED
Solo procesa documentos fuente válidos (ES_<n>*.md o EN_<n>*.md)
Genera únicamente README_ES.md, README_EN.md, INDICE_ES.md, INDEX_EN.md
"""

import re
import argparse
from pathlib import Path
from datetime import datetime

# ===================== CONFIG =====================

AUTOR = "Víctor Estrada Díaz"
ORCID = "https://orcid.org/0000-0002-XXXX-XXXX"
WEB = "https://estradad.es"
GITHUB_UNIHOLOG = "https://github.com/quark-cha/UNIHOLOG"
GITHUB_EINSTEIN_VED = "https://github.com/quark-cha/Einstein-VED"
DOI_BASE = "10.5281/zenodo.17172925"

# ===================== FUNCIÓN DE VALIDACIÓN =====================

def es_documento_valido(nombre_archivo):
    """Comprueba si el archivo sigue el patrón ES_<n>*.md o EN_<n>*.md (con n dígito)"""
    return bool(re.match(r'^(ES|EN)_\d+', nombre_archivo, re.IGNORECASE))

# ===================== CABECERA =====================

def generar_cabecera(idioma):
    """Genera cabecera con toda la información del autor y enlaces."""
    
    lines = []
    lines.append("<hr>")
    lines.append(f"author: {AUTOR}")
    lines.append(f"orcid: {ORCID}")
    lines.append(f"web: {WEB}")
    lines.append(f"github: {GITHUB_EINSTEIN_VED}")
    lines.append(f"date: {datetime.now().strftime('%Y-%m-%d')}")
    lines.append(f"lang: {idioma}")
    lines.append(f"doi: {DOI_BASE}")
    lines.append("<hr>")
    lines.append("")
    
    lines.append(f"**Autor:** {AUTOR} · [ORCID]({ORCID}) · [Web]({WEB})")
    lines.append(f"**GitHub:** [UNIHOLOG]({GITHUB_UNIHOLOG}) · [Einstein-VED]({GITHUB_EINSTEIN_VED})")
    lines.append(f"**DOI:** [{DOI_BASE}](https://doi.org/{DOI_BASE})")
    
    lines.append("")
    lines.append("<hr>")
    lines.append("")
    
    return "\n".join(lines)

# ===================== EXTRACTOR =====================

class ExtractorDocumento:
    
    def __init__(self, directorio):
        self.directorio = Path(directorio)
        print(f"\n🔍 Buscando archivos .desc en: {self.directorio.absolute()}/desc")
        self.descripciones = self.cargar_descripciones()
        print(f"📊 Total descripciones cargadas: {len(self.descripciones)}")
        
        self.docs_con_desc = []
        self.docs_sin_desc = []

    def analizar(self, archivo):
        try:
            contenido = archivo.read_text(encoding='utf-8')
            numero = self.extraer_numero(archivo.name)
            titulo = self.extraer_titulo(contenido, archivo)
            descripcion = self.obtener_descripcion(archivo.name)
            prefijo = self.extraer_prefijo_base(archivo.name) or f"{'ES' if archivo.name.startswith('ES_') else 'EN'}_{numero:02d}"
            
            doc_info = {
                'numero': numero,
                'prefijo': prefijo,
                'titulo': titulo,
                'archivo': archivo.name,
                'descripcion': descripcion,
                'formulas': self.extraer_formulas(contenido),
                'conceptos': self.extraer_conceptos(contenido),
                'idioma': 'es' if archivo.name.startswith('ES_') else 'en',
                'tiene_desc': bool(descripcion)
            }
            
            if descripcion:
                self.docs_con_desc.append(doc_info)
            else:
                self.docs_sin_desc.append(doc_info)
            
            return doc_info
        except Exception as e:
            print(f"Error analizando {archivo.name}: {e}")
            return None
    
    def cargar_descripciones(self):
        """Carga todas las descripciones de los archivos .desc desde el directorio 'desc'"""
        descripciones = {}
        
        desc_dir = self.directorio / "desc"
        archivos_desc = []
        
        if desc_dir.exists():
            archivos_desc.extend(desc_dir.glob("*.desc"))
            print(f"📁 Buscando en: {desc_dir.absolute()}")
        else:
            print(f"⚠️ No existe el directorio {desc_dir}")
        
        archivos_desc_principal = list(self.directorio.glob("*.desc"))
        if archivos_desc_principal:
            print(f"📁 También buscando en directorio principal: {self.directorio.absolute()}")
            archivos_desc.extend(archivos_desc_principal)
        
        print(f"📄 Archivos .desc encontrados: {len(archivos_desc)}")
        
        if archivos_desc:
            print("📋 Lista de archivos .desc:")
            for archivo in archivos_desc:
                print(f"   - {archivo}")
        
        for archivo in archivos_desc:
            try:
                contenido = archivo.read_text(encoding='utf-8').strip()
                nombre_base = archivo.stem
                descripciones[nombre_base] = contenido
                print(f"  ✓ Cargada: {archivo.name}")
            except Exception as e:
                print(f"  ✗ Error cargando {archivo.name}: {e}")
        
        return descripciones
    
    def extraer_prefijo_base(self, nombre):
        match = re.search(r'(ES|EN)_(\d+)', nombre)
        if match:
            prefijo = match.group(1)
            numero = int(match.group(2))
            return f"{prefijo}_{numero:02d}"
        return None
    
    def extraer_numero(self, nombre):
        match = re.search(r'[A-Z]+_(\d+)', nombre)
        if match:
            return int(match.group(1))
        return 0
    
    def extraer_titulo(self, contenido, archivo):
        match = re.search(r'^#\s+(.+)$', contenido, re.MULTILINE)
        if match:
            titulo = match.group(1).strip()
            titulo = re.sub(r'^[A-Z]+_\d+:\s*', '', titulo)
            return titulo
        return archivo.stem.replace('_', ' ')
    
    def obtener_descripcion(self, nombre_archivo):
        prefijo = self.extraer_prefijo_base(nombre_archivo)
        if prefijo:
            if prefijo in self.descripciones:
                return self.descripciones[prefijo]
            for key, value in self.descripciones.items():
                if key.upper() == prefijo.upper():
                    return value
            print(f"  ⚠️ No se encontró descripción para {prefijo} (necesita archivo {prefijo}.desc)")
        else:
            print(f"  ⚠️ No se pudo extraer prefijo de {nombre_archivo}")
        return ""
    
    def extraer_formulas(self, contenido, max_formulas=2):
        formulas = []
        bloques = re.findall(r'\$\$\s*([\s\S]+?)\s*\$\$', contenido, re.DOTALL)
        for b in bloques:
            formula = b.strip()
            if formula and len(formula) < 200:
                formulas.append(formula)
            if len(formulas) >= max_formulas:
                break
        return formulas
        
    def extraer_conceptos(self, contenido, max_conceptos=8):
        conceptos_cientificos = {
            'gravedad', 'gravitacion', 'newton', 'einstein', 'relatividad', 
            'cuantica', 'mecanica', 'fisica', 'onda', 'frecuencia', 'longitud',
            'masa', 'energia', 'espacio', 'tiempo', 'geometria', 'topologia',
            'determinismo', 'incertidumbre', 'heisenberg', 'proton', 'neutron',
            'electron', 'particula', 'nucleo', 'atomo', 'orbital', 'superficie',
            'volumen', 'dimension', 'escala', 'constante', 'universal',
            'fundamental', 'radio', 'diametro', 'schwarzschild', 'compton',
            'planck', 'bohr', 'cooper', 'ved', '3s+t', 'holografico', 'dual',
            'colapso', 'contorno', 'gravity', 'quantum', 'electron', 'proton',
            'neutron', 'atom', 'nucleus', 'surface', 'volume', 'scale',
            'constant', 'universal', 'fundamental', 'radius', 'diameter',
            'schwarzschild', 'compton', 'planck', 'bohr', 'cooper', 'ved',
            'holographic', 'dual', 'collapse', 'boundary'
        }
        encontrados = []
        contenido_lower = contenido.lower()
        for termino in conceptos_cientificos:
            if termino in contenido_lower and termino not in encontrados:
                encontrados.append(termino)
                if len(encontrados) >= max_conceptos:
                    break
        return encontrados
    
    def mostrar_resumen_descripciones(self):
        print("\n" + "=" * 60)
        print("📊 RESUMEN DE DESCRIPCIONES")
        print("=" * 60)
        
        print(f"\n✅ Documentos CON descripción ({len(self.docs_con_desc)}):")
        for doc in sorted(self.docs_con_desc, key=lambda x: (x['idioma'], x['numero'])):
            emoji = "🇪🇸" if doc['idioma'] == 'es' else "🇬🇧"
            print(f"  ✓ {doc['prefijo']}: {emoji} {doc['titulo'][:60]}...")
        
        if self.docs_sin_desc:
            print(f"\n❌ Documentos SIN descripción ({len(self.docs_sin_desc)}):")
            for doc in sorted(self.docs_sin_desc, key=lambda x: (x['idioma'], x['numero'])):
                print(f"  ✗ {doc['prefijo']}: {doc['titulo']}")
                print(f"    → Necesita archivo: {doc['prefijo']}.desc")
        else:
            print(f"\n✅ ¡Todos los documentos tienen descripción!")
        print("\n" + "=" * 60)

# ===================== GENERADORES =====================

def generar_readme_es(documentos):
    docs_es = sorted([d for d in documentos if d['idioma'] == 'es'], key=lambda x: x['numero'])
    lines = []
    lines.append(generar_cabecera('es'))
    lines.append("# Documento Base ES\n")
    lines.append("Este documento reúne los artículos fundamentales de Einstein-VED.\n")
    
    for doc in docs_es:
        lines.append(f"## {doc['titulo']}")
        lines.append(f"*{doc['prefijo']}*\n")
        if doc['descripcion']:
            lines.append(doc['descripcion'])
        else:
            lines.append("*Sin descripción disponible*\n")
        if doc['conceptos']:
            lines.append(f"**Conceptos:** {', '.join(doc['conceptos'])}")
        if doc['formulas']:
            lines.append("\n**Fórmulas:**")
            for i, f in enumerate(doc['formulas']):
                lines.append(f"$$\n{f}\n$$")
                if i < len(doc['formulas']) - 1:
                    lines.append("\n")
            lines.append("\n")
        lines.append(f"\n[📄 Documento .md]({doc['archivo']})")
        lines.append("\n<hr>\n")
    return "\n".join(lines)

def generar_readme_en(documentos):
    docs_en = sorted([d for d in documentos if d['idioma'] == 'en'], key=lambda x: x['numero'])
    lines = []
    lines.append(generar_cabecera('en'))
    lines.append("# Base Document EN\n")
    lines.append("This document compiles the fundamental papers of Einstein-VED.\n")
    
    for doc in docs_en:
        lines.append(f"## {doc['titulo']}")
        lines.append(f"*{doc['prefijo']}*\n")
        if doc['descripcion']:
            lines.append(doc['descripcion'])
        else:
            lines.append("*No description available*\n")
        if doc['conceptos']:
            lines.append(f"**Concepts:** {', '.join(doc['conceptos'])}")
        if doc['formulas']:
            lines.append("\n**Formulas:**")
            for i, f in enumerate(doc['formulas']):
                lines.append(f"$$\n{f}\n$$")
                if i < len(doc['formulas']) - 1:
                    lines.append("\n")
            lines.append("\n")
        lines.append(f"\n[📄 Document .md]({doc['archivo']})")
        lines.append("\n<hr>\n")
    return "\n".join(lines)

def generar_indice_es(documentos):
    docs_es = sorted([d for d in documentos if d['idioma'] == 'es'], key=lambda x: x['numero'])
    lines = []
    lines.append("<hr>")
    lines.append(f"author: {AUTOR}")
    lines.append(f"orcid: {ORCID}")
    lines.append(f"web: {WEB}")
    lines.append(f"github: {GITHUB_EINSTEIN_VED}")
    lines.append(f"date: {datetime.now().strftime('%Y-%m-%d')}")
    lines.append(f"lang: es")
    lines.append("<hr>\n")
    lines.append("# Índice Conceptual ES\n")
    
    for doc in docs_es:
        lines.append(f"**{doc['prefijo']}:** [{doc['titulo']}]({doc['archivo']})")
        if doc['conceptos']:
            lines.append(f"    {', '.join(doc['conceptos'])}")
        else:
            lines.append(f"    *sin conceptos*")
        lines.append("")
    return "\n".join(lines)

def generar_indice_en(documentos):
    docs_en = sorted([d for d in documentos if d['idioma'] == 'en'], key=lambda x: x['numero'])
    lines = []
    lines.append("<hr>")
    lines.append(f"author: {AUTOR}")
    lines.append(f"orcid: {ORCID}")
    lines.append(f"web: {WEB}")
    lines.append(f"github: {GITHUB_EINSTEIN_VED}")
    lines.append(f"date: {datetime.now().strftime('%Y-%m-%d')}")
    lines.append(f"lang: en")
    lines.append("<hr>\n")
    lines.append("# Conceptual Index EN\n")
    
    for doc in docs_en:
        lines.append(f"**{doc['prefijo']}:** [{doc['titulo']}]({doc['archivo']})")
        if doc['conceptos']:
            lines.append(f"    {', '.join(doc['conceptos'])}")
        else:
            lines.append(f"    *no concepts*")
        lines.append("")
    return "\n".join(lines)

def generar_validacion(documentos_es, documentos_en):
    lines = []
    lines.append("<hr>")
    lines.append(f"author: {AUTOR}")
    lines.append(f"orcid: {ORCID}")
    lines.append(f"web: {WEB}")
    lines.append(f"github: {GITHUB_EINSTEIN_VED}")
    lines.append(f"date: {datetime.now().strftime('%Y-%m-%d')}")
    lines.append("<hr>\n")
    lines.append("# Validación de Traducciones\n")
    
    docs_en_dict = {doc['numero']: doc for doc in documentos_en}
    total = 0
    ok = 0
    
    for doc_es in sorted(documentos_es, key=lambda x: x['numero']):
        total += 1
        doc_en = docs_en_dict.get(doc_es['numero'])
        if doc_en:
            ok += 1
            lines.append(f"## ✅ ES_{doc_es['numero']:02d} / EN_{doc_en['numero']:02d}")
        else:
            lines.append(f"## ❌ ES_{doc_es['numero']:02d} / *FALTA*")
        lines.append(f"- **ES:** [{doc_es['archivo']}]({doc_es['archivo']})")
        if doc_en:
            lines.append(f"- **EN:** [{doc_en['archivo']}]({doc_en['archivo']})")
        else:
            lines.append(f"- **EN:** *No encontrado*")
        lines.append(f"- **Título ES:** {doc_es['titulo']}")
        if doc_en:
            lines.append(f"- **Título EN:** {doc_en['titulo']}")
        lines.append("")
    
    lines.append(f"<hr>\n")
    lines.append(f"**Total documentos ES:** {total}")
    lines.append(f"**Traducciones EN encontradas:** {ok}")
    if total > 0:
        lines.append(f"**Completitud:** {ok/total*100:.1f}%\n")
    return "\n".join(lines)

def generar_plantilla_descripciones(documentos):
    lines = []
    lines.append("# ARCHIVOS DE DESCRIPCIÓN PARA EINSTEIN-VED")
    lines.append("# Crea un archivo .desc para cada documento con su descripción")
    lines.append("# Ejemplo: ES_01.desc, EN_05.desc, etc.\n")
    for doc in sorted(documentos, key=lambda x: (x['idioma'], x['numero'])):
        lines.append(f"# {doc['archivo']}")
        lines.append(f"# Título: {doc['titulo']}")
        lines.append(f"# Crea el archivo: {doc['prefijo']}.desc")
        lines.append("# Descripción sugerida:")
        if doc['idioma'] == 'es':
            if doc['numero'] == 0:
                lines.append("# Resumen general de los principios fundamentales de Einstein-VED.")
            else:
                lines.append(f"# Artículo {doc['numero']} sobre geometría fundamental y sus aplicaciones en física.")
        else:
            if doc['numero'] == 0:
                lines.append("# General summary of the fundamental principles of Einstein-VED.")
            else:
                lines.append(f"# Paper {doc['numero']} on fundamental geometry and its applications in physics.")
        lines.append("\n" + "-"*40 + "\n")
    return "\n".join(lines)

def generar_informe_descripciones(extractor):
    lines = []
    lines.append("# INFORME DE DESCRIPCIONES EINSTEIN-VED\n")
    lines.append(f"**Fecha:** {datetime.now().strftime('%Y-%m-%d %H:%M')}\n")
    
    total_docs = len(extractor.docs_con_desc) + len(extractor.docs_sin_desc)
    lines.append(f"**Total documentos:** {total_docs}")
    lines.append(f"**Con descripción:** {len(extractor.docs_con_desc)}")
    lines.append(f"**Sin descripción:** {len(extractor.docs_sin_desc)}")
    if total_docs > 0:
        porcentaje = (len(extractor.docs_con_desc) / total_docs) * 100
        lines.append(f"**Completitud:** {porcentaje:.1f}%\n")
    
    if extractor.docs_sin_desc:
        lines.append("## ❌ Documentos SIN DESCRIPCIÓN\n")
        lines.append("| Prefijo | Título | Archivo necesario |")
        lines.append("|<hr><hr><hr>|<hr><hr>--|<hr><hr><hr><hr><hr><hr>-|")
        for doc in sorted(extractor.docs_sin_desc, key=lambda x: (x['idioma'], x['numero'])):
            lines.append(f"| {doc['prefijo']} | {doc['titulo']} | `{doc['prefijo']}.desc` |")
        lines.append("")
        for doc in sorted(extractor.docs_sin_desc, key=lambda x: (x['idioma'], x['numero'])):
            lines.append(f"- **{doc['prefijo']}:** {doc['titulo']}")
            lines.append(f"  - Crear archivo: `{doc['prefijo']}.desc`")
        lines.append("")
    
    if extractor.docs_con_desc:
        lines.append("## ✅ Documentos CON DESCRIPCIÓN\n")
        lines.append("| Prefijo | Título | Descripción |")
        lines.append("|<hr><hr><hr>|<hr><hr>--|<hr><hr><hr><hr>-|")
        for doc in sorted(extractor.docs_con_desc, key=lambda x: (x['idioma'], x['numero'])):
            desc_corta = doc['descripcion'][:60] + "..." if len(doc['descripcion']) > 60 else doc['descripcion']
            lines.append(f"| {doc['prefijo']} | {doc['titulo']} | {desc_corta} |")
        lines.append("")
    return "\n".join(lines)

# ===================== MAIN =====================

def main():
    parser = argparse.ArgumentParser(description='Generador Einstein-VED (solo READMEs e índices)')
    parser.add_argument('directorio', nargs='?', default='.', help='Directorio con documentos')
    parser.add_argument('--validar', action='store_true', help='Generar validación')
    parser.add_argument('--plantilla', action='store_true', help='Generar plantilla de descripciones')
    parser.add_argument('--informe-desc', action='store_true', help='Generar informe de descripciones')
    args = parser.parse_args()
    
    directorio = Path(args.directorio)
    
    print("=" * 60)
    print("GENERADOR EINSTEIN-VED (solo READMEs e índices)")
    print("=" * 60)
    print(f"Directorio de trabajo: {directorio.absolute()}")
    
    if args.plantilla:
        print("\n📝 Generando plantilla de descripciones...")
        docs_para_plantilla = []
        for archivo in sorted(directorio.glob("*.md")):
            if es_documento_valido(archivo.name):
                contenido = archivo.read_text(encoding='utf-8')
                match = re.search(r'^#\s+(.+)$', contenido, re.MULTILINE)
                titulo = match.group(1).strip() if match else archivo.stem.replace('_', ' ')
                titulo = re.sub(r'^[A-Z]+_\d+:\s*', '', titulo)
                numero = 0
                match_num = re.search(r'[A-Z]+_(\d+)', archivo.name)
                if match_num:
                    numero = int(match_num.group(1))
                idioma = 'es' if archivo.name.startswith('ES_') else 'en'
                match_prefijo = re.search(r'(ES|EN)_(\d+)', archivo.name)
                if match_prefijo:
                    p = match_prefijo.group(1)
                    n = int(match_prefijo.group(2))
                    prefijo = f"{p}_{n:02d}"
                else:
                    prefijo = f"{'ES' if idioma == 'es' else 'EN'}_{numero:02d}"
                docs_para_plantilla.append({
                    'archivo': archivo.name,
                    'titulo': titulo,
                    'numero': numero,
                    'prefijo': prefijo,
                    'idioma': idioma
                })
        plantilla = directorio / "DESCRIPCIONES.md"
        plantilla.write_text(generar_plantilla_descripciones(docs_para_plantilla), encoding='utf-8')
        print(f"  ✓ {plantilla.name}")
        print("\nCrea archivos .desc para cada documento basándote en esta plantilla")
        print("Ejemplo: ES_01.desc, EN_05.desc, etc.")
        return
    
    extractor = ExtractorDocumento(directorio)
    
    print("\n📂 Analizando documentos...")
    documentos = []
    for archivo in sorted(directorio.glob("*.md")):
        if es_documento_valido(archivo.name):
            doc = extractor.analizar(archivo)
            if doc:
                documentos.append(doc)
                print(f"  ✓ {archivo.name} → {doc['prefijo']}")
        else:
            print(f"  ⚠️ Ignorando {archivo.name} (no es documento fuente válido)")
    
    docs_es = [d for d in documentos if d['idioma'] == 'es']
    docs_en = [d for d in documentos if d['idioma'] == 'en']
    
    print(f"\n📊 Documentos: ES={len(docs_es)}, EN={len(docs_en)}")
    print(f"📝 Descripciones cargadas: {len(extractor.descripciones)}")
    
    extractor.mostrar_resumen_descripciones()
    
    if args.informe_desc:
        print("\n📊 Generando informe de descripciones...")
        informe_desc = directorio / "INFORME_DESCRIPCIONES.md"
        informe_desc.write_text(generar_informe_descripciones(extractor), encoding='utf-8')
        print(f"  ✓ {informe_desc.name}")
    
    if not docs_es:
        print("❌ No hay documentos ES")
        return
    
    print("\n📝 Generando READMEs...")
    readme_es = directorio / "README_ES.md"
    readme_es.write_text(generar_readme_es(documentos), encoding='utf-8')
    print(f"  ✓ {readme_es.name}")
    
    if docs_en:
        readme_en = directorio / "README_EN.md"
        readme_en.write_text(generar_readme_en(documentos), encoding='utf-8')
        print(f"  ✓ {readme_en.name}")
    
    print("\n📑 Generando índices conceptuales...")
    indice_es = directorio / "INDICE_ES.md"
    indice_es.write_text(generar_indice_es(documentos), encoding='utf-8')
    print(f"  ✓ {indice_es.name}")
    
    if docs_en:
        indice_en = directorio / "INDEX_EN.md"
        indice_en.write_text(generar_indice_en(documentos), encoding='utf-8')
        print(f"  ✓ {indice_en.name}")
    
    if args.validar and docs_es:
        print("\n🔍 Generando validación...")
        validacion = directorio / "VALIDACION.md"
        validacion.write_text(generar_validacion(docs_es, docs_en), encoding='utf-8')
        print(f"  ✓ {validacion.name}")
    
    print("\n" + "=" * 60)
    print("✅ READMEs e índices generados correctamente")
    print("📌 Ejecuta 'python md_to_pdf.py todos' para convertirlos a PDF/DOCX/ODT")
    print("=" * 60)

if __name__ == "__main__":
    main()