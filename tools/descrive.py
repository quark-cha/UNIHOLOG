#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script para generar archivos .desc a partir de la primera línea de archivos .md
Busca archivos con patrón ES_<numero>...md o EN_<numero>...md
Extrae el número y la descripción de la primera línea.
"""

import re
from pathlib import Path

def extraer_numero_desde_nombre(nombre):
    """
    Extrae el número del nombre del archivo.
    Patrones válidos:
      ES_20_Einstein-VED.md → 20
      ES_21_Desintegracion_isotopos.md → 21
      ES_22_isotopos_estabilidad.md → 22
      ES_2_determinismo.md → 2
      ES_27_isotopos.md → 27
      EN_0_resumen.md → 0
    Devuelve (prefijo, numero) o (None, None)
    """
    # Buscar ES_<numero> o EN_<numero> al inicio del nombre
    match = re.match(r'(ES|EN)_(\d+)', nombre, re.IGNORECASE)
    if match:
        prefijo = match.group(1).upper()  # "ES" o "EN"
        numero = match.group(2)           # "20", "2", etc.
        return prefijo, numero
    return None, None

def extraer_descripcion(md_path, prefijo, numero):
    """
    Extrae la descripción de la primera línea del archivo .md.
    Si la primera línea tiene el formato esperado, usa esa descripción.
    Si no, usa una descripción por defecto.
    """
    try:
        with open(md_path, 'r', encoding='utf-8') as f:
            primera_linea = f.readline().strip()
    except Exception as e:
        print(f"  ⚠️ Error al leer {md_path.name}: {e}")
        return f"Documento {prefijo}_{numero} del marco Einstein-VED"
    
    # Eliminar la almohadilla inicial y espacios
    if primera_linea.startswith('#'):
        primera_linea = primera_linea[1:].strip()
    
    # Buscar patrón: ES_<numero> o EN_<numero> seguido de : o espacio
    # Ejemplos:
    #   "ES_27: Einstein-VED — Stability..."
    #   "ES_24 isotopos predicion: Predicción..."
    match = re.match(r'(ES_\d+|EN_\d+)\s*:?\s*(.*)', primera_linea)
    
    if match:
        descripcion = match.group(2).strip()
        if descripcion:
            return descripcion
    
    # Si no se encontró una descripción en la línea, usar por defecto
    return f"Documento {prefijo}_{numero} del marco Einstein-VED"

def generar_descripciones(directorio_md=".", directorio_desc="desc", sobrescribir=False):
    """
    Busca archivos .md con patrón ES_<numero>* o EN_<numero>*,
    extrae su descripción, y guarda los archivos .desc en directorio_desc.
    """
    directorio_md = Path(directorio_md)
    directorio_desc = Path(directorio_desc)
    
    # Crear directorio desc si no existe
    directorio_desc.mkdir(exist_ok=True)
    
    # Buscar archivos que contengan ES_ o EN_ (mayúsculas o minúsculas)
    archivos_md = list(directorio_md.glob("ES_*.md")) + list(directorio_md.glob("EN_*.md"))
    archivos_md += list(directorio_md.glob("es_*.md")) + list(directorio_md.glob("en_*.md"))
    # Eliminar duplicados (en caso de que glob devuelva los mismos)
    archivos_md = list(set(archivos_md))
    
    # Filtrar y extraer números
    archivos_validos = []
    for f in archivos_md:
        prefijo, numero = extraer_numero_desde_nombre(f.name)
        if prefijo and numero:
            archivos_validos.append((f, prefijo, numero))
    
    if not archivos_validos:
        print(f"⚠️ No se encontraron archivos con patrón ES_<numero> o EN_<numero> en {directorio_md}")
        print("   Ejemplos válidos: ES_20_Einstein-VED.md, ES_2_determinismo.md, EN_0_resumen.md")
        return
    
    creados = 0
    existentes = 0
    errores = 0
    
    print(f"\n📄 Procesando {len(archivos_validos)} archivos .md...\n")
    
    for md_path, prefijo, numero in sorted(archivos_validos, key=lambda x: (x[1], int(x[2]))):
        nombre_base = f"{prefijo}_{numero}"
        descripcion = extraer_descripcion(md_path, prefijo, numero)
        
        desc_file = directorio_desc / f"{nombre_base}.desc"
        
        if desc_file.exists() and not sobrescribir:
            print(f"  ↪ Ya existe: {desc_file.name} (use --sobrescribir para reemplazar)")
            existentes += 1
            continue
        
        desc_file.write_text(descripcion, encoding='utf-8')
        print(f"  ✓ Creado: {desc_file.name} → \"{descripcion[:60]}{'...' if len(descripcion)>60 else ''}\"")
        creados += 1
    
    print(f"\n✅ Creados {creados} archivos .desc")
    if existentes:
        print(f"📌 Ya existían {existentes} archivos .desc (no sobrescritos)")
    if errores:
        print(f"⚠️ {errores} archivos con error")

def mostrar_ayuda():
    print("""
GENERADOR DE DESCRIPCIONES DESDE ARCHIVOS .md

Uso:
    python generar_descripciones.py [opciones]

Opciones:
    --sobrescribir    Sobrescribe los archivos .desc existentes
    --directorio MD   Directorio donde buscar los .md (por defecto: .)
    --salida DIR      Directorio donde guardar los .desc (por defecto: desc)
    --help            Muestra esta ayuda

Patrones de archivo reconocidos:
    ES_20_Einstein-VED.md
    ES_21_Desintegracion_isotopos.md
    ES_2_determinismo.md
    ES_27_isotopos.md
    EN_0_resumen.md

La primera línea del archivo .md puede tener el formato:
    # ES_27: Einstein-VED — Stability...
    # ES_24 isotopos predicion: Predicción...
    # EN_00: General summary...

Si la primera línea no contiene una descripción, se usa una por defecto.
    """)

if __name__ == "__main__":
    import sys
    import argparse
    
    parser = argparse.ArgumentParser(description="Generar archivos .desc desde .md", add_help=False)
    parser.add_argument("--sobrescribir", action="store_true", help="Sobrescribir archivos .desc existentes")
    parser.add_argument("--directorio", "-d", default=".", help="Directorio donde buscar los .md (default: .)")
    parser.add_argument("--salida", "-o", default="desc", help="Directorio donde guardar los .desc (default: desc)")
    parser.add_argument("--help", "-h", action="store_true", help="Mostrar ayuda")
    
    args, unknown = parser.parse_known_args()
    
    if args.help:
        mostrar_ayuda()
        sys.exit(0)
    
    print("="*60)
    print("GENERADOR DE DESCRIPCIONES DESDE ARCHIVOS .md")
    print("="*60)
    print(f"Directorio .md: {args.directorio}")
    print(f"Directorio .desc: {args.salida}")
    print(f"Sobrescribir: {'Sí' if args.sobrescribir else 'No'}")
    
    generar_descripciones(
        directorio_md=args.directorio,
        directorio_desc=args.salida,
        sobrescribir=args.sobrescribir
    )