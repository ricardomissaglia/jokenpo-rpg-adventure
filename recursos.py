import sys
from pathlib import Path

def recurso_caminho(relativo):
    if hasattr(sys, "_MEIPASS"):
        base = Path(sys._MEIPASS)
    else:
        base = Path(__file__).resolve().parent
    return base / relativo
