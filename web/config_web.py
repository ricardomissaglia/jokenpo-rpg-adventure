import base64
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
SOUNDS = ROOT / "sounds"

CLASSES_INFO = {
    "Guerreiro": {
        "imagem": "guerreiro.png",
        "subtitulo": "FORÇA E RESISTÊNCIA",
        "hp": 140,
        "cor": "#F4C76A",
        "descricao": "Golpe poderoso e defesa equilibrada.",
        "especial": "Golpe Devastador",
        "dano_base": (18, 26),
        "dano_especial": (34, 46),
        "cooldown_especial": 3,
    },
    "Arqueiro": {
        "imagem": "arqueiro.png",
        "subtitulo": "PRECISÃO E AGILIDADE",
        "hp": 120,
        "cor": "#39D98A",
        "descricao": "Ataques rápidos com alto dano crítico.",
        "especial": "Flecha Explosiva",
        "dano_base": (16, 30),
        "dano_especial": (36, 52),
        "cooldown_especial": 3,
    },
    "Mago": {
        "imagem": "mago.png",
        "subtitulo": "PODER ARCANO",
        "hp": 110,
        "cor": "#B69CFF",
        "descricao": "Magia ofensiva com poder devastador.",
        "especial": "Explosão Arcana",
        "dano_base": (20, 32),
        "dano_especial": (42, 60),
        "cooldown_especial": 3,
    },
}

CHEFES_DETALHES = {
    "Goblin": {
        "imagem": "goblin.png",
        "voz": "chefe_goblin.wav",
        "dano": (10, 16),
        "xp": 60,
        "ouro": 40,
        "titulo": "Saqueador das Cavernas",
    },
    "Orc": {
        "imagem": "orc.png",
        "voz": "chefe_orc.wav",
        "dano": (14, 22),
        "xp": 85,
        "ouro": 65,
        "titulo": "Brutamontes da Horda",
    },
    "Cavaleiro Negro": {
        "imagem": "cavaleiro_negro.png",
        "voz": "chefe_cavaleiro.wav",
        "dano": (18, 28),
        "xp": 110,
        "ouro": 95,
        "titulo": "Guardião da Fortaleza",
    },
    "Dragão": {
        "imagem": "dragao.png",
        "voz": "chefe_dragao.wav",
        "dano": (24, 36),
        "xp": 150,
        "ouro": 140,
        "titulo": "Senhor das Chamas",
    },
    "Rei Demônio": {
        "imagem": "rei_demonio.png",
        "voz": "chefe_rei_demonio.wav",
        "dano": (30, 45),
        "xp": 250,
        "ouro": 300,
        "titulo": "Soberano do Reino Sombrio",
    },
}

MAOS_JOGADOR = {
    "Pedra": "mao_pedra_arena.png",
    "Papel": "mao_papel_arena.png",
    "Tesoura": "mao_tesoura_arena.png",
}

MAOS_INIMIGO = {
    "Pedra": "mao_pedra_inimigo.png",
    "Papel": "mao_papel_inimigo.png",
    "Tesoura": "mao_tesoura_inimigo.png",
}

def gerar_estilo_rpg_css(com_fundo_batalha: bool = False) -> str:
    fundo_css = ""
    if com_fundo_batalha:
        caminho_fundo = ASSETS / "fundo_batalha.png"
        if caminho_fundo.exists():
            b64 = base64.b64encode(caminho_fundo.read_bytes()).decode("utf-8")
            fundo_css = f"""
            [data-testid="stAppViewContainer"] {{
                background-image: linear-gradient(rgba(13, 20, 34, 0.80), rgba(13, 20, 34, 0.85)),
                                  url("data:image/png;base64,{b64}");
                background-size: cover;
                background-position: center;
                background-attachment: fixed;
            }}
            """

    return f"""
    <style>
        {fundo_css}
        .block-container {{ padding-top: 3.4rem; padding-bottom: 1.5rem; max-width: 1220px; }}
        .rpg-banner {{
            background: linear-gradient(135deg, rgba(13, 20, 34, 0.92) 0%, rgba(25, 38, 58, 0.92) 100%);
            border: 1px solid #344B68;
            border-radius: 12px;
            padding: 12px 20px;
            margin-bottom: 16px;
            display: flex;
            justify-content: space-between;
            align-items: center;
            flex-wrap: wrap;
            gap: 8px;
        }}
        .rpg-title {{ font-size: 20px; font-weight: 800; color: #F4C76A; letter-spacing: 0.4px; }}
        .rpg-sub {{ font-size: 12px; color: #AAB6C8; }}
        .rpg-card {{
            background: rgba(25, 38, 58, 0.92);
            border: 1px solid #344B68;
            border-radius: 12px;
            padding: 12px;
            text-align: center;
            margin-bottom: 8px;
            height: 295px;
            display: flex;
            flex-direction: column;
            justify-content: space-between;
        }}
        .card-sub {{
            font-size: 10px;
            font-weight: 700;
            letter-spacing: 0.6px;
            height: 16px;
            overflow: hidden;
            white-space: nowrap;
        }}
        .portrait-box {{
            background: rgba(18, 29, 46, 0.82);
            backdrop-filter: blur(4px);
            border: 1px solid #344B68;
            border-radius: 10px;
            height: 150px;
            display: flex;
            align-items: center;
            justify-content: center;
            padding: 6px;
            margin: 4px 0;
        }}
        .portrait-box img {{
            max-height: 136px;
            max-width: 100%;
            width: auto;
            height: auto;
            object-fit: contain;
        }}
        .log-box {{
            background: rgba(18, 29, 46, 0.88);
            backdrop-filter: blur(4px);
            border-left: 3px solid #F4C76A;
            padding: 8px 12px;
            border-radius: 6px;
            margin-bottom: 6px;
            font-size: 13px;
            color: #F4F6FA;
        }}
    </style>
    """
