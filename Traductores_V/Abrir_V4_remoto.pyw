"""Acceso compatible. Victor Estrada Diaz, HL3. https://estradad.es/licencia.php"""
from pathlib import Path
import runpy
import sys
if __name__ == "__main__":
    src = Path(__file__).resolve().parents[2] / "V-COMPUTACION" / "src"
    sys.path.insert(0, str(src))
    runpy.run_path(str(src / "Abrir_V4_remoto.pyw"), run_name="__main__")
