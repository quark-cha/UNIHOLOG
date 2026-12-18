#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Gestor interactivo de documentación Einstein-VED
<hr><hr><hr><hr><hr><hr><hr><hr><hr><hr><hr><hr><hr><hr><hr><hr>
Permite:
1. Detectar documentos faltantes en inglés
2. Generar README (ES/EN)
3. Generar índices (conceptual, temático, palabras clave)
4. Añadir proyectos relacionados
"""

import os
from pathlib import Path
from datetime import datetime

# ================= CONFIGURACIÓN =================
PROYECTOS_DIR = Path("../")  # Carpeta principal de proyectos
AUTOR = "Victor Estrada Díaz"
ORCID = "0000-0001-9942-1021"
LICENCIA = "CC BY-SA 4.0"

# Proyectos relacionados externos
PROYECTOS_RELACIONADOS = [
    Path("../materia_oscura"),
    Path("../UNIHOLOG")
]

# ================= FUNCIONES =================

def listar_documentos(proyecto_path):
    return [f for f in proyecto_path.glob("*.md") if f.is_file()]

def detectar_faltantes(documentos_es, documentos_en):
    nombres_es = {f.name for f in documentos_es}
    nombres_en = {f.name for f in documentos_en}
    faltantes = []
    for nombre in nombres_es:
        en_name = nombre.replace("ES_", "EN_")
        if en_name not in nombres_en:
            faltantes.append(en_name)
    return faltantes

def generar_readme(proyecto_name, documentos_es, documentos_en, faltantes_en, idioma="ES"):
    fecha = datetime.now().strftime("%Y-%m-%d")
    contenido = f"# {proyecto_name} ({'Español' if idioma=='ES' else 'English'})\n\n"
    contenido += f"*Generado el {fecha}*\n\n"
    contenido += "## Documentos disponibles\n\n"
    docs = documentos_es if idioma=="ES" else documentos_en
    for doc in docs:
        contenido += f"- [{doc.name}]({doc.name})\n"
    if idioma=="EN" and faltantes_en:
        contenido += "\n## Documentos pendientes de traducción\n\n"
        for doc_name in faltantes_en:
            doc_es = doc_name.replace("EN_", "ES_")
            contenido += f"- [{doc_es}]({doc_es})\n"
    contenido += f"\n## Autor\n- {AUTOR}\n- ORCID: {ORCID}\n- Licencia: {LICENCIA}\n"
    return contenido

def generar_indice_conceptual(documentos):
    indice = "# Índice Conceptual\n\n"
    for doc in documentos:
        indice += f"- [{doc.name}]({doc.name})\n"
    return indice

def generar_indice_tematico(documentos):
    indice = "# Índice Temático\n\n"
    for doc in documentos:
        indice += f"- [{doc.name}]({doc.name})\n"
    return indice

def generar_indice_palabras_clave(documentos):
    indice = "# Índice de Palabras Clave\n\n"
    for doc in documentos:
        indice += f"- [{doc.name}]({doc.name})\n"
    return indice

def procesar_proyecto(proyecto_path):
    proyecto_name = proyecto_path.name
    documentos_es = listar_documentos(proyecto_path)
    documentos_en = [f for f in documentos_es if "EN_" in f.name]
    faltantes_en = detectar_faltantes(documentos_es, documentos_en)
    return {
        "proyecto": proyecto_name,
        "documentos_es": documentos_es,
        "documentos_en": documentos_en,
        "faltantes_en": faltantes_en
    }

def generar_todo(proyecto_path):
    res = procesar_proyecto(proyecto_path)
    # README ES
    readme_es = generar_readme(res["proyecto"], res["documentos_es"], res["documentos_en"], res["faltantes_en"], "ES")
    with open(proyecto_path / "README_ES.md", "w", encoding="utf-8") as f:
        f.write(readme_es)
    # README EN
    readme_en = generar_readme(res["proyecto"], res["documentos_es"], res["documentos_en"], res["faltantes_en"], "EN")
    with open(proyecto_path / "README_EN.md", "w", encoding="utf-8") as f:
        f.write(readme_en)
    # Índices
    with open(proyecto_path / "INDICE_CONCEPTUAL.md", "w", encoding="utf-8") as f:
        f.write(generar_indice_conceptual(res["documentos_es"]))
    with open(proyecto_path / "INDICE_FINAL_TEMATICO.md", "w", encoding="utf-8") as f:
        f.write(generar_indice_tematico(res["documentos_es"]))
    with open(proyecto_path / "INDICE_PALABRAS_CLAVE.md", "w", encoding="utf-8") as f:
        f.write(generar_indice_palabras_clave(res["documentos_es"]))
    print(f"Documentos generados para proyecto: {res['proyecto']}")

# ================= MENÚ INTERACTIVO =================

def menu():
    while True:
        print("\n===== MENÚ GESTOR EINSTEIN-VED =====")
        print("1. Mostrar documentos faltantes en inglés")
        print("2. Generar README e índices para todos los proyectos")
        print("3. Salir")
        opcion = input("Selecciona una opción (1-3): ").strip()
        
        if opcion == "1":
            mostrar_faltantes()
        elif opcion == "2":
            generar_todo_proyectos()
        elif opcion == "3":
            print("Saliendo...")
            break
        else:
            print("Opción no válida, intenta de nuevo.")

def mostrar_faltantes():
    proyectos = [p for p in PROYECTOS_DIR.iterdir() if p.is_dir()]
    for p in PROYECTOS_RELACIONADOS:
        if p.exists() and p.is_dir():
            proyectos.append(p)
    print("\n<hr> DOCUMENTOS FALTANTES EN INGLÉS <hr>")
    for proyecto_path in proyectos:
        res = procesar_proyecto(proyecto_path)
        if res["faltantes_en"]:
            print(f"\nProyecto: {res['proyecto']}")
            for f in res["faltantes_en"]:
                link = f"[{f.replace('EN_', 'ES_')}]({proyecto_path / f.replace('EN_', 'ES_')})"
                print(f"- {link}")
        else:
            print(f"\nProyecto: {res['proyecto']} -> No hay documentos faltantes.")

def generar_todo_proyectos():
    proyectos = [p for p in PROYECTOS_DIR.iterdir() if p.is_dir()]
    for p in PROYECTOS_RELACIONADOS:
        if p.exists() and p.is_dir():
            proyectos.append(p)
    for proyecto_path in proyectos:
        generar_todo(proyecto_path)
    print("\nProceso completado: README e índices generados para todos los proyectos.")

# ================= EJECUCIÓN =================
if __name__ == "__main__":
    menu()
