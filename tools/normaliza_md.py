#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Normaliza TODOS los archivos .md del directorio actual IN-PLACE.
Reemplaza caracteres Unicode (β, α, τ, ⁻, ⁺, etc.) por sus comandos LaTeX.
Ejecutar UNA SOLA VEZ antes de usar md_to_pdf.py o resume.py
"""

import sys
from pathlib import Path

# Mapeo Unicode → LaTeX (para todo el documento, dentro y fuera de fórmulas)
unicode_to_latex = {
    'β': r'$\beta$',
    'α': r'$\alpha$',
    'τ': r'$\tau$',
    'γ': r'$\gamma$',
    'δ': r'$\delta$',
    'Δ': r'$\Delta$',
    'π': r'$\pi$',
    'ℓ': r'$\ell$',
    'ħ': r'$\hbar$',
    '⁻': r'$^{-}$',    # superíndice menos
    '⁺': r'$^{+}$',    # superíndice más
    '·': r'$\cdot$',
    '√': r'$\sqrt{}$',
    '→': r'$\rightarrow$',
    '∞': r'$\infty$',
    '≈': r'$\approx$',
    'ℕ': r'$\mathbb{N}$',
    'ℤ': r'$\mathbb{Z}$',
    'ℝ': r'$\mathbb{R}$',
}

def normalizar_archivo(archivo):
    """Normaliza un archivo .md in-place"""
    try:
        original = archivo.read_text(encoding='utf-8')
    except Exception as e:
        print(f"  ❌ Error leyendo {archivo.name}: {e}")
        return False
    
    normalizado = original
    for unicode_char, latex_cmd in unicode_to_latex.items():
        normalizado = normalizado.replace(unicode_char, latex_cmd)
    
    if original != normalizado:
        try:
            archivo.write_text(normalizado, encoding='utf-8')
            print(f"  ✓ Normalizado: {archivo.name}")
            return True
        except Exception as e:
            print(f"  ❌ Error escribiendo {archivo.name}: {e}")
            return False
    else:
        print(f"  - Sin cambios: {archivo.name}")
        return False

def main():
    directorio = Path.cwd()
    
    # Buscar archivos .md relevantes (todos los que no son generados por resume.py)
    # pero para mantener compatibilidad, procesamos todos los .md
    archivos = list(directorio.glob("*.md"))
    
    # Excluir archivos generados automáticamente (opcional)
    excluir = {"README_ES.md", "README_EN.md", "INDICE_ES.md", "INDEX_EN.md", 
               "VALIDACION.md", "INFORME_DESCRIPCIONES.md", "DESCRIPCIONES.md"}
    archivos = [a for a in archivos if a.name not in excluir]
    
    if not archivos:
        print("❌ No se encontraron archivos .md para normalizar")
        return
    
    print(f"\n📝 Normalizando {len(archivos)} archivos .md IN-PLACE...\n")
    
    modificados = 0
    for archivo in sorted(archivos):
        if normalizar_archivo(archivo):
            modificados += 1
    
    print(f"\n✅ Normalización completada: {modificados} archivos modificados")
    print("\n📌 Ahora puedes ejecutar resume.py y md_to_pdf.py normalmente")

if __name__ == "__main__":
    main()