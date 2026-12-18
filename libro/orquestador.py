# libro_builder.py
import subprocess
import os
from pathlib import Path

# 1. Primero, usar su script para procesar cada .md individualmente (si lo necesita)
# Esto garantiza que las fórmulas e imágenes se procesen correctamente
# python md_to_pdf.py capitulos/*.md

# 2. Luego, usar Pandoc para unificar todo en un solo PDF de libro
def build_book():
    # 🔧 FIX: asegurar que el script se ejecuta desde su propia carpeta (/libro)
    BASE_DIR = Path(__file__).resolve().parent
    os.chdir(BASE_DIR)

    # Comando Pandoc que une todos los archivos
    cmd = [
        "pandoc",
        "libro_maestro.md",
        "-o", "Einstein_VED_Libro_Completo.pdf",
        "--from", "markdown+tex_math_dollars",
        "--toc", "--toc-depth", "3",
        "--number-sections",
        "--metadata", "title=El Sueño Geométrico de Einstein",
        "--metadata", "author=Víctor Estrada Díaz",
        "--metadata", "date=2024"
    ]
        
    # Añadir todos los archivos de capítulos
    chapters = sorted(Path("capitulos").glob("*.md"))
    for chapter in chapters:
        cmd.insert(1, str(chapter))
    
    print("Ejecutando:", " ".join(cmd[:5]), "...")
    result = subprocess.run(cmd, capture_output=True, text=True)
    
    if result.returncode == 0:
        print("✓ Libro compilado exitosamente: Einstein_VED_Libro_Completo.pdf")
        print(f"Tamaño: {os.path.getsize('Einstein_VED_Libro_Completo.pdf') / 1024 / 1024:.1f} MB")
    else:
        print("✗ Error en la compilación:")
        print(result.stderr)

if __name__ == "__main__":
    build_book()