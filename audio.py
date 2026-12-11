from pathlib import Path
import sys
import threading

BASE = Path(__file__).resolve().parent
SOUNDS = BASE / "sounds"

def tocar(nome):
    """Toca WAV sem bloquear a interface. Usa winsound no Windows ou pygame, se instalado."""
    caminho = SOUNDS / nome
    if not caminho.exists():
        return
    try:
        if sys.platform == "win32":
            import winsound
            winsound.PlaySound(str(caminho), winsound.SND_FILENAME | winsound.SND_ASYNC)
        else:
            try:
                import pygame
                if not pygame.mixer.get_init():
                    pygame.mixer.init()
                pygame.mixer.Sound(str(caminho)).play()
            except Exception:
                # Áudio é opcional; o jogo continua normalmente sem backend instalado.
                pass
    except Exception:
        pass
