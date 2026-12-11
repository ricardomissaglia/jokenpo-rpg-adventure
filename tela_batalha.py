"""Montagem da tela de batalha do Jokenpô RPG Adventure."""

import tkinter as tk
from tkinter import ttk
from PIL import Image, ImageTk
from recursos import recurso_caminho

ASSETS = recurso_caminho("assets")


def _carregar_png(nome, largura, altura):
    """Carrega e redimensiona um PNG da pasta assets com qualidade."""
    caminho = ASSETS / nome
    if not caminho.exists():
        return None
    try:
        img = Image.open(caminho).convert("RGBA")
        img = img.resize((largura, altura), Image.Resampling.LANCZOS)
        return ImageTk.PhotoImage(img)
    except Exception as erro:
        print(f"Erro ao carregar {nome}: {erro}")
        return None


def criar_tela_batalha(
    janela, cores, texto, botao, jogar, habilidade, usar_pocao
):
    """Cria a arena unificada e devolve os widgets que serão atualizados pelo jogo."""
    BG = cores["BG"]
    BG_LIGHT = cores.get("BG_LIGHT", "#121D2E")
    PANEL = cores["PANEL"]
    PANEL_HI = cores.get("PANEL_HI", "#22334C")
    BORDER = cores["BORDER"]
    GOLD = cores["GOLD"]
    TEXT = cores["TEXT"]
    MUTED = cores["MUTED"]
    GREEN = cores["GREEN"]
    RED = cores["RED"]
    BLUE = cores["BLUE"]
    PURPLE = cores["PURPLE"]

    style = ttk.Style()
    style.configure(
        "Player.Horizontal.TProgressbar",
        troughcolor="#303E53",
        background=GREEN,
        bordercolor="#303E53",
        lightcolor=GREEN,
        darkcolor=GREEN,
        thickness=12,
    )
    style.configure(
        "Enemy.Horizontal.TProgressbar",
        troughcolor="#303E53",
        background=RED,
        bordercolor="#303E53",
        lightcolor=RED,
        darkcolor=RED,
        thickness=12,
    )

    tela_jogo = tk.Frame(janela, bg=BG)

    # Cabeçalho de progresso
    linha_info = tk.Frame(tela_jogo, bg=PANEL, padx=12, pady=7)
    linha_info.pack(fill="x", pady=(0, 8))

    nivel_txt = texto(linha_info, "NÍVEL 1", 9, GOLD, "bold", PANEL)
    nivel_txt.pack(side="left")
    xp_txt = texto(linha_info, "0 / 100 XP", 9, MUTED, "bold", PANEL)
    xp_txt.pack(side="left", padx=18)
    fase_txt = texto(linha_info, "CHEFE 1 / 5", 9, RED, "bold", PANEL)
    fase_txt.pack(side="right", padx=14)
    ouro_txt = texto(linha_info, "◈ 0 OURO", 9, GOLD, "bold", PANEL)
    ouro_txt.pack(side="right")

    # Arena Unificada com Fundo
    arena = tk.Frame(
        tela_jogo,
        bg=BG_LIGHT,
        padx=12,
        pady=10,
        highlightthickness=1,
        highlightbackground=BORDER,
    )
    arena.pack(fill="both", expand=True)

    img_fundo = _carregar_png("fundo_batalha.png", 940, 340)
    if img_fundo:
        lbl_fundo = tk.Label(arena, image=img_fundo, bg=BG_LIGHT, bd=0)
        lbl_fundo.image = img_fundo
        lbl_fundo.place(x=-12, y=-10, relwidth=1.03, relheight=1.07)
        lbl_fundo.lower()

    arena.grid_columnconfigure(0, weight=1)
    arena.grid_columnconfigure(1, weight=2)
    arena.grid_columnconfigure(2, weight=1)
    arena.grid_rowconfigure(0, weight=1)

    def painel_personagem(coluna, cabecalho, cor, estilo_barra):
        card = tk.Frame(arena, bg=BG_LIGHT, padx=6, pady=4)
        card.grid(row=0, column=coluna, sticky="nsew")

        texto(card, cabecalho, 8, cor, "bold", BG_LIGHT).pack()
        nome = texto(card, "—", 11, TEXT, "bold", BG_LIGHT)
        nome.pack(pady=(2, 2))

        retrato = tk.Label(
            card, bg=BG_LIGHT, fg=cor, font=("Segoe UI", 46), bd=0
        )
        retrato.pack(expand=True)

        linha_hp = tk.Frame(card, bg=BG_LIGHT)
        linha_hp.pack(fill="x", pady=(2, 2))
        hp_texto = texto(linha_hp, "0 / 0 HP", 9, TEXT, "bold", BG_LIGHT)
        hp_texto.pack(side="left")
        dano_lbl = texto(linha_hp, "", 9, RED, "bold", BG_LIGHT)
        dano_lbl.pack(side="right")

        barra = ttk.Progressbar(
            card, style=estilo_barra, mode="determinate"
        )
        barra.pack(fill="x", pady=(0, 2))
        return nome, retrato, hp_texto, dano_lbl, barra

    # Coluna 0: Herói
    nome_player, retrato_player, hp_player_txt, dano_player_lbl, barra_player = (
        painel_personagem(0, "✦ SEU HERÓI", BLUE, "Player.Horizontal.TProgressbar")
    )

    # Coluna 1: Centro de Confronto (Mãos + VS + Banner)
    centro = tk.Frame(arena, bg=BG_LIGHT)
    centro.grid(row=0, column=1, sticky="nsew", padx=6)
    centro.grid_columnconfigure(0, weight=1)
    centro.grid_columnconfigure(1, weight=0)
    centro.grid_columnconfigure(2, weight=1)
    centro.grid_rowconfigure(0, weight=1)

    # Medalhão Azul (Jogador)
    box_mao_p = tk.Frame(centro, bg=BG_LIGHT)
    box_mao_p.grid(row=0, column=0, sticky="s", pady=(10, 6))

    moldura_p = tk.Frame(
        box_mao_p,
        bg=PANEL,
        width=116,
        height=116,
        highlightthickness=2,
        highlightbackground=BLUE,
    )
    moldura_p.pack()
    moldura_p.pack_propagate(False)
    mao_player_lbl = tk.Label(
        moldura_p, text="?", bg=PANEL, fg=BLUE, font=("Segoe UI", 22, "bold")
    )
    mao_player_lbl.pack(expand=True, fill="both")

    placa_player_txt = tk.Label(
        box_mao_p,
        text="AGUARDANDO",
        bg=PANEL_HI,
        fg=TEXT,
        font=("Segoe UI", 8, "bold"),
        padx=10,
        pady=3,
        highlightthickness=1,
        highlightbackground=BLUE,
    )
    placa_player_txt.pack(pady=(5, 0))

    # Emblema VS Central
    box_vs = tk.Frame(centro, bg=BG_LIGHT)
    box_vs.grid(row=0, column=1, padx=8)
    img_vs = _carregar_png("vs_limpo.png", 120, 120)
    if img_vs:
        lbl_vs = tk.Label(box_vs, image=img_vs, bg=BG_LIGHT, bd=0)
        lbl_vs.image = img_vs
        lbl_vs.pack()
    else:
        texto(box_vs, "VS", 26, GOLD, "bold", BG_LIGHT).pack()

    # Medalhão Vermelho (Inimigo)
    box_mao_e = tk.Frame(centro, bg=BG_LIGHT)
    box_mao_e.grid(row=0, column=2, sticky="s", pady=(10, 6))

    moldura_e = tk.Frame(
        box_mao_e,
        bg=PANEL,
        width=116,
        height=116,
        highlightthickness=2,
        highlightbackground=RED,
    )
    moldura_e.pack()
    moldura_e.pack_propagate(False)
    mao_enemy_lbl = tk.Label(
        moldura_e, text="?", bg=PANEL, fg=RED, font=("Segoe UI", 22, "bold")
    )
    mao_enemy_lbl.pack(expand=True, fill="both")

    placa_enemy_txt = tk.Label(
        box_mao_e,
        text="AGUARDANDO",
        bg=PANEL_HI,
        fg=TEXT,
        font=("Segoe UI", 8, "bold"),
        padx=10,
        pady=3,
        highlightthickness=1,
        highlightbackground=RED,
    )
    placa_enemy_txt.pack(pady=(5, 0))

    # Faixa inferior do centro: Resultado e Dano
    box_resultado = tk.Frame(centro, bg=BG_LIGHT)
    box_resultado.grid(row=1, column=0, columnspan=3, pady=(4, 2))

    banner_resultado = tk.Label(
        box_resultado,
        text="ESCOLHA SUA JOGADA!",
        bg=BG_LIGHT,
        fg=GOLD,
        font=("Segoe UI", 11, "bold"),
    )
    banner_resultado.pack()

    banner_dano = tk.Label(
        box_resultado,
        text="⚔  PRONTO PARA O DUELO",
        bg=PANEL,
        fg=MUTED,
        font=("Segoe UI", 9, "bold"),
        padx=14,
        pady=3,
        highlightthickness=1,
        highlightbackground=BORDER,
    )
    banner_dano.pack(pady=(3, 0))

    # Coluna 2: Chefe Inimigo
    nome_enemy, retrato_enemy, hp_enemy_txt, dano_enemy_lbl, barra_enemy = (
        painel_personagem(2, "CHEFE INIMIGO", RED, "Enemy.Horizontal.TProgressbar")
    )

    # Ações e estado
    painel_baixo = tk.Frame(tela_jogo, bg=BG)
    painel_baixo.pack(fill="x", pady=(8, 0))

    status = tk.Frame(painel_baixo, bg=PANEL, padx=11, pady=5)
    status.pack(fill="x", pady=(0, 6))
    pocoes_txt = texto(status, "✚ POÇÕES: 3", 8, GREEN, "bold", PANEL)
    pocoes_txt.pack(side="left")
    cooldown_txt = texto(
        status, "✦ HABILIDADE PRONTA", 8, GREEN, "bold", PANEL
    )
    cooldown_txt.pack(side="right")

    acoes = tk.Frame(painel_baixo, bg=BG)
    acoes.pack(fill="x")

    def botao_ilustrado(pai, rotulo, comando, cor, arquivo_icone):
        icone = _carregar_png(arquivo_icone, 24, 24)
        btn = tk.Button(
            pai,
            text=f"  {rotulo}",
            image=icone if icone else "",
            compound="left" if icone else "none",
            command=comando,
            bg=cor,
            fg=TEXT,
            activebackground="#FFFFFF",
            activeforeground=BG,
            relief="flat",
            bd=0,
            cursor="hand2",
            font=("Segoe UI", 9, "bold"),
            padx=8,
            pady=7,
        )
        if icone:
            btn.image = icone
        return btn

    botao_ilustrado(acoes, "PEDRA", lambda: jogar("Pedra"), "#344B68", "mao_pedra_btn.png").pack(
        side="left", expand=True, fill="x", padx=3
    )
    botao_ilustrado(acoes, "PAPEL", lambda: jogar("Papel"), "#344B68", "mao_papel_btn.png").pack(
        side="left", expand=True, fill="x", padx=3
    )
    botao_ilustrado(acoes, "TESOURA", lambda: jogar("Tesoura"), "#344B68", "mao_tesoura_btn.png").pack(
        side="left", expand=True, fill="x", padx=3
    )

    habilidade_btn = botao_ilustrado(acoes, "HABILIDADE", habilidade, "#5A4787", "magia.png")
    habilidade_btn.pack(side="left", expand=True, fill="x", padx=3)

    botao_ilustrado(acoes, "POÇÃO", usar_pocao, "#28664F", "pocao.png").pack(
        side="left", expand=True, fill="x", padx=3
    )

    historico_box = tk.Frame(painel_baixo, bg=PANEL, padx=10, pady=6)
    historico_box.pack(fill="x", pady=(7, 0))
    texto(
        historico_box,
        "REGISTRO DA AVENTURA               Missaglia's ®️❤️🔑",
        8,
        GOLD,
        "bold",
        PANEL,
    ).pack(anchor="w")

    historico = tk.Text(
        historico_box,
        height=4,
        bg=PANEL,
        fg=MUTED,
        insertbackground=TEXT,
        relief="flat",
        wrap="word",
        font=("Consolas", 8),
        state="disabled",
    )
    historico.pack(fill="x", pady=(3, 0))

    return {
        "tela_jogo": tela_jogo,
        "nivel_txt": nivel_txt,
        "xp_txt": xp_txt,
        "fase_txt": fase_txt,
        "ouro_txt": ouro_txt,
        "nome_player": nome_player,
        "retrato_player": retrato_player,
        "hp_player_txt": hp_player_txt,
        "dano_player_lbl": dano_player_lbl,
        "barra_player": barra_player,
        "nome_enemy": nome_enemy,
        "retrato_enemy": retrato_enemy,
        "hp_enemy_txt": hp_enemy_txt,
        "dano_enemy_lbl": dano_enemy_lbl,
        "barra_enemy": barra_enemy,
        "mao_player_lbl": mao_player_lbl,
        "placa_player_txt": placa_player_txt,
        "mao_enemy_lbl": mao_enemy_lbl,
        "placa_enemy_txt": placa_enemy_txt,
        "banner_resultado": banner_resultado,
        "banner_dano": banner_dano,
        "acoes": acoes,
        "pocoes_txt": pocoes_txt,
        "cooldown_txt": cooldown_txt,
        "habilidade_btn": habilidade_btn,
        "historico": historico,
    }
