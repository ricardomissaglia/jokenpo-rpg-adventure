import tkinter as tk
from tkinter import scrolledtext
from recursos import recurso_caminho

# Mesma paleta de cores do main.py para manter a identidade visual
BG = "#0D1422"
BG_LIGHT = "#121D2E"
PANEL = "#19263A"
PANEL_HI = "#22334C"
BORDER = "#344B68"
GOLD = "#F4C76A"
TEXT = "#F4F6FA"
MUTED = "#AAB6C8"
GREEN = "#39D98A"

MANUAL_JOGO = {
    "1. Apresentação": """JOKENPÔ RPG ADVENTURE

Manual do Jogador e Guia de Funcionalidades
Versão: Modernizada  |  Plataforma: Windows / Python
Gênero: RPG de fantasia medieval com combate Pedra, Papel e Tesoura

1. APRESENTAÇÃO DO JOGO
Jokenpô RPG Adventure é um jogo de aventura inspirado no universo medieval fantástico, que combina elementos tradicionais de RPG com a mecânica clássica de Pedra, Papel e Tesoura.

O jogador escolhe um herói, desenvolve suas habilidades, enfrenta inimigos cada vez mais poderosos e percorre uma sequência de batalhas contra cinco grandes chefes.

O diferencial do jogo está na combinação de estratégia, sorte, gerenciamento de recursos e utilização inteligente de habilidades especiais.

Durante a aventura, o jogador poderá:
  ✦  Escolher entre três classes de heróis.
  ✦  Utilizar ataques convencionais e habilidades especiais.
  ✦  Recuperar pontos de vida utilizando poções.
  ✦  Acumular experiência (XP) e evoluir de nível.
  ✦  Ganhar ouro após derrotar chefes.
  ✦  Acompanhar o histórico dos acontecimentos.
  ✦  Continuar sua aventura com salvamento automático.""",

    "2. Personagens": """2. ESCOLHENDO SEU PERSONAGEM

O jogo apresenta três classes de personagens. Cada uma possui características próprias de resistência e ataque.

2.1 GUERREIRO
  • Perfil: Especializado em combate direto e resistência.
  • Pontos de vida iniciais: 140 HP.
  • Habilidade especial: Ataque poderoso que causa 35 pontos de dano.
  • Característica: Maior quantidade inicial de vida entre as três classes.

2.2 ARQUEIRO
  • Perfil: Combina precisão e ataques de intensidade variável.
  • Pontos de vida iniciais: 120 HP.
  • Habilidade especial: Ataque que causa entre 20 e 45 pontos de dano.
  • Característica: Equilíbrio entre resistência e potencial ofensivo.

2.3 MAGO
  • Perfil: Especializado em poderes mágicos e ataques de grande intensidade.
  • Pontos de vida iniciais: 110 HP.
  • Habilidade especial: Ataque mágico que causa 50 pontos de dano.
  • Característica: Maior dano fixo entre as habilidades especiais.""",

    "3. Os Cinco Chefes": """3. OS CINCO GRANDES CHEFES

A aventura apresenta cinco chefes que devem ser enfrentados em sequência.

Progressão da campanha:
  1. Goblin
  2. Orc
  3. Cavaleiro Negro
  4. Dragão
  5. Rei Demônio

Cada vitória permite avançar para o próximo desafio. Derrotar os cinco chefes representa a conclusão da campanha e a vitória final do jogador.""",

    "4. Sistema de Combate": """4. COMO FUNCIONA O SISTEMA DE COMBATE

O sistema de batalha utiliza as regras tradicionais de Pedra, Papel e Tesoura:

  ✦  PEDRA vence de TESOURA
  ✦  PAPEL vence de PEDRA
  ✦  TESOURA vence de PAPEL

Regras de Dano:
  • Quando uma jogada vence, o ataque causa dano ao adversário.
  • O dano de uma jogada convencional varia aleatoriamente entre 10 e 25 pontos.
  • Quando ocorre um empate, nenhum dos lados recebe dano naquela jogada.""",

    "5. Habilidades Especiais": """5. HABILIDADES ESPECIAIS

Cada personagem possui uma habilidade exclusiva que permite causar danos superiores aos ataques convencionais.

  • Guerreiro: Ataque especial (35 de dano)
  • Arqueiro: Ataque especial (20 a 45 de dano)
  • Mago: Ataque mágico (50 de dano)

Recarga das habilidades:
Após utilizar uma habilidade especial, é necessário aguardar TRÊS TURNOS para utilizá-la novamente. Escolha o momento certo para ativar seu poder!""",

    "6. Poções e Cura": """6. POÇÕES E RECUPERAÇÃO DE VIDA

Durante a batalha, o jogador pode utilizar poções para recuperar pontos de vida. A aventura inicia com 3 poções disponíveis.

Recomendações:
  • Acompanhe constantemente sua barra de vida.
  • Evite desperdiçar poções quando sua vida estiver quase completa.
  • Utilize a recuperação estrategicamente.
  • Preserve recursos para os chefes mais desafiadores.""",

    "7. XP, Níveis e Ouro": """7. SISTEMA DE EXPERIÊNCIA, NÍVEIS E OURO

Experiência (XP):
  • Ao derrotar um chefe, o jogador recebe 50 pontos de experiência.
  • A interface apresenta o progresso de XP em relação a 100 pontos.

Evolução de nível:
  • O sistema possui mecânica de ganho de experiência e evolução de nível conforme a progressão da campanha.

Ouro:
  • Cada chefe derrotado concede 25 moedas de ouro como recompensa.""",

    "8. Telas e Comandos": """8. CONHECENDO AS TELAS DO JOGO

8.1 Tela de Seleção de Personagem
Ponto de partida onde você escolhe entre Guerreiro, Arqueiro ou Mago.

8.2 Tela Principal de Batalha
Exibe retratos dos combatentes, barras de vida, indicadores de progresso, controles e o registro de acontecimentos.

8.3 Área de Comandos
  • PEDRA: Realiza uma jogada utilizando pedra.
  • PAPEL: Realiza uma jogada utilizando papel.
  • TESOURA: Realiza uma jogada utilizando tesoura.
  • HABILIDADE: Ativa o poder especial da classe (respeitando a recarga).
  • POÇÃO: Utiliza uma poção para recuperar vida.

8.4 Barras de Vida e 

8.5 Registro da Aventura
As barras atualizam a cada dano. O Registro da Aventura funciona como um diário mostrando horários, jogadas, danos, empates, curas e XP recebido.""",

    "9. Áudio e Efeitos": """9. EFEITOS VISUAIS E SONOROS

Efeitos Visuais:
O jogo utiliza imagens PNG dedicadas para representar Fogo, Cura e Explosão durante as ações de combate.

Efeitos Sonoros:
Utiliza arquivos WAV originais. No Windows, a reprodução usa o módulo nativo 'winsound' (e 'pygame' como alternativa em outros sistemas). O jogo funciona normalmente mesmo sem áudio.""",

    "10. Salvamento": """10. SISTEMA DE SALVAMENTO AUTOMÁTICO

O progresso da aventura é salvo automaticamente no arquivo:
  saves/save.json

O módulo 'save_system.py' gerencia esses dados sem exigir salvamento manual a cada turno. Mantenha a pasta 'saves/' junto ao diretório do jogo.""",

    "11. Vitória e Derrota": """11. COMO VENCER A AVENTURA

  ✦  Condição de Vitória: Derrotar os cinco chefes em sequência, culminando na vitória contra o Rei Demônio.
  ✦  Condição de Derrota: Se os pontos de vida do herói chegarem a zero, a aventura termina em Game Over.""",

    "12. Estrutura do Projeto": """12. ORGANIZAÇÃO DOS ARQUIVOS

  • main.py: Interface, batalhas e efeitos visuais
  • player.py: Dados e funcionalidades do jogador
  • enemies.py: Dados dos inimigos
  • battle.py: Regras e lógica de combate
  • save_system.py: Sistema de salvamento
  • audio.py: Reprodução de sons
  • manual.py: Manual interativo do jogador
  • assets/, sounds/, saves/: Recursos e dados do jogo""",

    "13. CONSIDERAÇÕES FINAIS": """13. CONSIDERAÇÕES FINAIS 
    ✦Prepare seu herói, escolha sua estratégia e enfrente os cinco grandes chefes de Jokenpô RPG Adventure! Boa aventura!"""
}

def abrir_janela_manual(root_pai=None):
    """Abre uma janela gráfica integrada ao estilo do jogo com o manual."""
    janela = tk.Toplevel(root_pai) if root_pai else tk.Tk()
    janela.title("Manual do Jogador — Jokenpô RPG Adventure")
    janela.geometry("820x540")
    janela.minsize(720, 460)
    janela.configure(bg=BG)

    # Tenta aplicar o mesmo ícone do jogo
    try:
        icone = str(recurso_caminho("Jokenpo.ico"))
        janela.iconbitmap(icone)
    except Exception:
        pass

    # Cabeçalho superior
    header = tk.Frame(janela, bg=PANEL, highlightbackground=BORDER, highlightthickness=1)
    header.pack(fill="x", padx=14, pady=(14, 8))

    tk.Label(
        header, text="📖  MANUAL DO JOGADOR E GUIA DE FUNCIONALIDADES",
        bg=PANEL, fg=GOLD, font=("Segoe UI", 12, "bold"), pady=10, padx=14
    ).pack(side="left")

    tk.Button(
        header, text="FECHAR", command=janela.destroy,
        bg="#344B68", fg=TEXT, activebackground="#FFFFFF",
        activeforeground=BG, relief="flat", bd=0,
        cursor="hand2", font=("Segoe UI", 9, "bold"), padx=14, pady=6
    ).pack(side="right", padx=12)

    # Container principal
    corpo = tk.Frame(janela, bg=BG)
    corpo.pack(fill="both", expand=True, padx=14, pady=(0, 14))

    # Menu lateral de capítulos
    frame_menu = tk.Frame(corpo, bg=PANEL, width=220, highlightbackground=BORDER, highlightthickness=1)
    frame_menu.pack(side="left", fill="y", padx=(0, 10))
    frame_menu.pack_propagate(False)

    tk.Label(
        frame_menu, text="SEÇÕES DO GUIA", bg=PANEL_HI, fg=GOLD,
        font=("Segoe UI", 9, "bold"), pady=8
    ).pack(fill="x")

    lista_topicos = tk.Listbox(
        frame_menu, bg=PANEL, fg=TEXT, selectbackground=GOLD,
        selectforeground=BG, font=("Segoe UI", 10, "bold"),
        borderwidth=0, highlightthickness=0, activestyle="none",
        cursor="hand2"
    )
    lista_topicos.pack(fill="both", expand=True, padx=8, pady=8)

    for titulo in MANUAL_JOGO.keys():
        lista_topicos.insert(tk.END, f"  {titulo}")

    # Área de leitura à direita
    frame_texto = tk.Frame(corpo, bg=PANEL, highlightbackground=BORDER, highlightthickness=1)
    frame_texto.pack(side="right", fill="both", expand=True)

    area_texto = scrolledtext.ScrolledText(
        frame_texto, wrap=tk.WORD, bg=BG_LIGHT, fg=TEXT,
        font=("Segoe UI", 11), padx=20, pady=18,
        borderwidth=0, highlightthickness=0
    )
    area_texto.pack(fill="both", expand=True, padx=2, pady=2)

    def mostrar_capitulo(event=None):
        selecao = lista_topicos.curselection()
        if selecao:
            chave = lista_topicos.get(selecao[0]).strip()
            area_texto.configure(state="normal")
            area_texto.delete("1.0", tk.END)
            area_texto.insert(tk.END, MANUAL_JOGO[chave])
            area_texto.configure(state="disabled")

    lista_topicos.bind("<<ListboxSelect>>", mostrar_capitulo)

    # Seleciona o primeiro tópico ao abrir
    lista_topicos.selection_set(0)
    mostrar_capitulo()

    # Foca na janela do manual
