"""Componentes visuais compartilhados do Jokenpô RPG Adventure."""

import tkinter as tk
from tkinter import ttk, messagebox
import os
import webbrowser
from pathlib import Path
from recursos import recurso_caminho
from sobre_autor import abrir_janela_sobre_autor

ASSETS = recurso_caminho("assets")

# Identidade visual: fantasia medieval com interface moderna.
BG = "#0D1422"
BG_LIGHT = "#121D2E"
PANEL = "#19263A"
PANEL_HI = "#22334C"
BORDER = "#344B68"
GOLD = "#F4C76A"
TEXT = "#F4F6FA"
MUTED = "#AAB6C8"
GREEN = "#39D98A"
RED = "#FF637D"
BLUE = "#70B7FF"
PURPLE = "#B69CFF"
TEAL = "#64D8D0"

_imagens = {}


def carregar_imagem(nome, tamanho=(180, 240)):
    caminho = Path(nome)
    if not caminho.is_absolute():
        caminho = ASSETS / caminho

    if not caminho.exists():
        print(f"IMAGEM NÃO ENCONTRADA: {caminho}")
        return None

    try:
        img = tk.PhotoImage(file=str(caminho))
        largura, altura = img.width(), img.height()
        fator = max(
            1,
            (largura + tamanho[0] - 1) // tamanho[0],
            (altura + tamanho[1] - 1) // tamanho[1],
        )
        if fator > 1:
            img = img.subsample(fator, fator)
        return img
    except Exception as erro:
        print(f"Erro ao carregar {nome}: {erro}")
        return None


def imagem(nome, tamanho=(180, 240)):
    chave = f"{nome}:{tamanho[0]}x{tamanho[1]}"
    if chave not in _imagens:
        _imagens[chave] = carregar_imagem(nome, tamanho)
    return _imagens[chave]


def texto(pai, valor, tamanho=10, cor=TEXT, peso="normal", fundo=PANEL, **kwargs):
    return tk.Label(
        pai,
        text=valor,
        bg=fundo,
        fg=cor,
        font=("Segoe UI", tamanho, peso),
        **kwargs,
    )


def botao(pai, valor, comando, cor, fg=TEXT, tamanho=9, padx=8, pady=9):
    return tk.Button(
        pai,
        text=valor,
        command=comando,
        bg=cor,
        fg=fg,
        activebackground="#FFFFFF",
        activeforeground=BG,
        relief="flat",
        bd=0,
        cursor="hand2",
        font=("Segoe UI", tamanho, "bold"),
        padx=padx,
        pady=pady,
    )


# ───────────────────── Tela inicial e apresentação ─────────────────────
def criar_tela_inicio(janela, iniciar, abrir_manual, abrir_manual_simples):
    """Monta a seleção de personagem e a janela Sobre o Criador."""
    # A janela Sobre o Criador pertence à tela inicial.
    def abrir_sobre_criador():
        abrir_janela_sobre_autor(tela_inicio)
    # ───────────────────── Seleção de personagem ─────────────────────
    tela_inicio = tk.Frame(janela, bg=BG)
    tela_inicio.pack(fill="both", expand=True, padx=18, pady=(12, 10))

    # ===== TOPO COM IMAGEM + TEXTO =====
    intro = tk.Frame(tela_inicio, bg=BG)
    intro.pack(fill="x", pady=(5, 10))

    # Coluna da imagem
    lado_esquerdo = tk.Frame(intro, bg=BG)
    lado_esquerdo.pack(side="left", padx=(10, 25))

    #img_logo = imagem("Designer.png", (180, 180))
    caminho_logo = os.path.join(os.path.dirname(__file__), "Designer.png")

#   print("Arquivo existe?", os.path.exists(caminho_logo))
#   print("Caminho:", caminho_logo)

    img_logo = imagem(caminho_logo, (280, 280))

    lbl_logo = tk.Label(
        lado_esquerdo,
        image=img_logo if img_logo else "",
        bg=BG,
        bd=0,
        cursor="hand2"
    )
    lbl_logo.image = img_logo
    lbl_logo.pack()
    lbl_logo.bind("<Button-1>", abrir_manual_simples)

    dica_manual = tk.Label(
        lado_esquerdo,
        text="📖 Clique na imagem para abrir o Manual Rápido",
        bg=BG,
        fg=GREEN,
        font=("Segoe UI", 8, "italic")
    )

    dica_manual.pack(pady=(5, 0))


    # Coluna dos textos
    lado_direito = tk.Frame(intro, bg=BG)
    lado_direito.pack(side="left", fill="both", expand=True)

    texto(
        lado_direito,
        "Escolha seu HERÓI(NA)",
        18,
        MUTED,
        "bold",
        BG
    ).pack(anchor="w", pady=(25, 4))

    texto(
        lado_direito,
        "Escolha uma classe, prepare suas habilidades "
        "e enfrente 5 Chefes Lendários do Reino Sombrio.",
        8,
        MUTED,
        "normal",
        BG
    ).pack(anchor="w")

    # Linha com classes + botão Como Jogar
    linha_info = tk.Frame(lado_direito, bg=BG)
    linha_info.pack(fill="x", pady=(15, 0))

    texto(
        linha_info,
        "⚔ Guerreiro • 🏹 Arqueiro • 🔮 Mago",
        10,
        GOLD,
        "bold",
        BG
    ).pack(side="left")

    btn_sobre = botao(
        linha_info,
        "Sobre o Autor",
        abrir_sobre_criador,
        GOLD,
        "#0B2F69",
        9, 10, 3
    )

    btn_sobre.pack(side="right", padx=(0, 10))

    btn_manual = tk.Button(
        linha_info,
        text="❓ Como Jogar",
        command=abrir_manual,
        bg=BORDER,
        fg="#35AB0B",
        font=("Segoe UI", 9, "bold"),
        relief="flat",
        cursor="hand2",
        padx=10,
        pady=3
    )

    btn_manual.pack(side="right", padx=(0, 20))

    nome_area = tk.Frame(lado_direito, bg=BG)
    nome_area.pack(anchor="w", pady=(15, 0))

    linha_nome = tk.Frame(nome_area, bg=BG)
    linha_nome.pack(anchor="w")

    texto(
        linha_nome,
        "Escolha seu nome na aventura",
        12,
        GOLD,
        "bold",
        BG
    ).pack(side="left", padx=(0, 10))

    entrada_nome = tk.Entry(
        linha_nome,
        font=("Segoe UI", 11, "bold"),
        bg=PANEL_HI,
        fg=TEXT,
        insertbackground=GOLD,
        relief="flat",
        justify="center",
        width=24,
        bd=0
    )

    entrada_nome.pack(side="left", ipady=7, ipadx=12)

    entrada_nome.bind("<Return>", lambda event: iniciar("Guerreiro"))

    classes_area = tk.Frame(tela_inicio, bg=BG)
    classes_area.pack(fill="both", expand=True, pady=(2, 0))

    dados_classes = [
        ("Guerreiro", "guerreiro.png", "FORÇA E RESISTÊNCIA", "140 HP", "Golpe poderoso e defesa equilibrada.", GOLD, "Golpe devastador"),
        ("Arqueiro", "arqueiro.png", "PRECISÃO E AGILIDADE", "120 HP", "Ataques rápidos e dano variável.", GREEN, "Flecha explosiva"),
        ("Mago", "mago.png", "PODER ARCANO", "110 HP", "Magia ofensiva com alto dano.", PURPLE, "Explosão arcana"),
    ]

    for classe, png, subtitulo, hp, descricao, cor, especial in dados_classes:
        card = tk.Frame(
            classes_area, bg=PANEL, width=270, height=420,
            highlightthickness=1, highlightbackground=BORDER
        )
        card.pack(side="left", fill="both", expand=True, padx=8, pady=5)
        card.pack_propagate(False)


        botao(
            card, "ESCOLHER CLASSE  →",
            lambda c=classe: iniciar(c),
            cor, "#142033", 12, 12, 12
        ).pack(side="bottom", fill="x", padx=8, pady=10)


        faixa = tk.Frame(card, bg=cor, height=4)
        faixa.pack(fill="x")
        faixa.pack_propagate(False)

        texto(card, subtitulo, 8, cor, "bold", PANEL).pack(pady=(9, 0))
        img = imagem(png, (140, 185))
        retrato = tk.Label(card, image=img if img else "", text="" if img else "⚔",
                           bg=PANEL, fg=cor, font=("Segoe UI", 42), bd=0)
        retrato.image = img
        retrato.pack(pady=(0, 0))

        texto(card, classe.upper(), 13, TEXT, "bold", PANEL).pack(pady=(0, 2))
        texto(card, descricao, 8, MUTED, "normal", PANEL).pack()
        linha = tk.Frame(card, bg=PANEL)
        linha.pack(fill="x", padx=14, pady=(7, 4))
        texto(linha, hp, 10, cor, "bold", PANEL).pack(side="left")
        texto(linha, "✦ " + especial, 8, MUTED, "normal", PANEL).pack(side="right")

    # Rodapé da tela inicial
    rodape_inicio = tk.Frame(tela_inicio, bg=BG)
    rodape_inicio.pack(fill="x", padx=12, pady=(7, 4))

    texto(
        rodape_inicio,
        "CAMPANHA: 5 CHEFES  •  Evolua seu Personagem   •  CONQUISTE O REINO",
        8, MUTED, "bold", BG
    ).pack(side="left", pady=5)



    return tela_inicio, entrada_nome
