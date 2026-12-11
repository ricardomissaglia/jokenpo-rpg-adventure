import json
import sys
from pathlib import Path

if getattr(sys, "frozen", False):
    BASE_SAVE = Path(sys.executable).resolve().parent
else:
    BASE_SAVE = Path(__file__).resolve().parent

PASTA_SAVES = BASE_SAVE / "saves"
PASTA_SAVES.mkdir(exist_ok=True)
ARQUIVO_SAVE = PASTA_SAVES / "save.json"


def salvar(player):
    """Salva o estado atual do herói em saves/save.json."""
    dados = {
        "nome": getattr(player, "nome", ""),
        "classe": getattr(player, "classe", ""),
        "nivel": getattr(player, "nivel", 1),
        "xp": getattr(player, "xp", 0),
        "hp": getattr(player, "hp", 100),
        "hp_max": getattr(player, "hp_max", 100),
        "ouro": getattr(player, "ouro", 0),
        "pocoes": getattr(player, "pocoes", 3),
        "cooldown": getattr(player, "cooldown", 0),
    }
    with open(ARQUIVO_SAVE, "w", encoding="utf-8") as f:
        json.dump(dados, f, ensure_ascii=False, indent=4)


def carregar():
    """Carrega o progresso salvo, caso exista."""
    if not ARQUIVO_SAVE.exists():
        return None
    try:
        with open(ARQUIVO_SAVE, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return None
