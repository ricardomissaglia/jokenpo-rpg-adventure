import tkinter as tk
from tkinter import ttk, messagebox
from pathlib import Path
from manual import abrir_janela_manual
from PIL import Image, ImageTk

import random
import os
import subprocess
import webbrowser
import wave

from player import Player
from enemies import INIMIGOS
from battle import resultado, jogada_inimigo
from save_system import salvar
from audio import tocar
from recursos import recurso_caminho
from interface import criar_tela_inicio

BASE = Path(__file__).resolve().parent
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

player = None
fase = 0
hp_inimigo = INIMIGOS[0]["hp"]
imagens = {}
icone = str(recurso_caminho("Jokenpo.ico"))

janela = tk.Tk()
janela.title("Jokenpô RPG Adventure")
janela.geometry("980x680")
janela.minsize(900, 650)
janela.configure(bg=BG)
janela.iconbitmap(icone)

style = ttk.Style()
style.theme_use("clam")
style.configure(
    "Player.Horizontal.TProgressbar", troughcolor="#303E53",
    background=GREEN, bordercolor="#303E53", lightcolor=GREEN,
    darkcolor=GREEN, thickness=12
)
style.configure(
    "Enemy.Horizontal.TProgressbar", troughcolor="#303E53",
    background=RED, bordercolor="#303E53", lightcolor=RED,
    darkcolor=RED, thickness=12
)


def carregar_imagem(nome, tamanho=(180, 240)):
    caminho = ASSETS / nome
    if not caminho.exists():
        print(f"IMAGEM NÃO ENCONTRADA: {caminho}")
        return None
    try:
        img = tk.PhotoImage(file=str(caminho))
        largura = img.width()
        altura = img.height()

        fator = max(
            1,
            (largura + tamanho[0] - 1) // tamanho[0],
            (altura + tamanho[1] - 1) // tamanho[1]
        )
        if fator > 1:
            img = img.subsample(fator, fator)
        return img
    except Exception as erro:
        print(f"Erro ao carregar {nome}: {erro}")
        return None


def carregar_imagem_exata(nome, largura, altura):
    """Redimensiona qualquer PNG para o tamanho exato sem distorcer."""
    caminho = ASSETS / nome
    if not caminho.exists():
        return None
    try:
        img = Image.open(caminho).convert("RGBA")
        img = img.resize((largura, altura), Image.Resampling.LANCZOS)
        return ImageTk.PhotoImage(img)
    except Exception as erro:
        print(f"Erro ao redimensionar {nome}: {erro}")
        return None


def carregar_sprite_limpo(nome, largura_max, altura_max, limpar_fundo=False):
    """Carrega PNG, remove fundo escuro sólido e redimensiona mantendo proporção."""
    caminho = ASSETS / nome
    if not caminho.exists():
        return None
    try:
        img = Image.open(caminho).convert("RGBA")
        if limpar_fundo:
            dados = img.getdata()
            r_bg, g_bg, b_bg, _ = dados[0]
            novos = []
            for r, g, b, a in dados:
                dist = ((r - r_bg) ** 2 + (g - g_bg) ** 2 + (b - b_bg) ** 2) ** 0.5
                if dist < 28:
                    novos.append((r, g, b, 0))
                elif dist < 44:
                    alfa = int(((dist - 28) / 16) * 255)
                    novos.append((r, g, b, alfa))
                else:
                    novos.append((r, g, b, a))
            img.putdata(novos)
            caixa = img.getbbox()
            if caixa:
                img = img.crop(caixa)

        img.thumbnail((largura_max, altura_max), Image.Resampling.LANCZOS)
        return ImageTk.PhotoImage(img)
    except Exception as erro:
        print(f"Erro ao carregar sprite {nome}: {erro}")
        return None


def abrir_manual():
    abrir_janela_manual(janela)


def abrir_manual_simples(event=None):
    abrir_janela_manual(janela)


def imagem(nome, tamanho=(180, 240)):
    chave = f"{nome}:{tamanho[0]}x{tamanho[1]}"
    if chave not in imagens:
        imagens[chave] = carregar_imagem(nome, tamanho)
    return imagens[chave]


def arquivo_personagem(nome):
    return {
        "Guerreiro": "guerreiro.png",
        "Arqueiro": "arqueiro.png",
        "Mago": "mago.png",
        "Goblin": "goblin.png",
        "Orc": "orc.png",
        "Cavaleiro Negro": "cavaleiro_negro.png",
        "Dragão": "dragao.png",
        "Rei Demônio": "rei_demonio.png",
    }.get(nome, "guerreiro.png")


def tocar_som(nome):
    tocar(nome)


def duracao_wav_ms(nome_arquivo):
    """Calcula a duração exata de um ficheiro WAV em milissegundos."""
    if not nome_arquivo.endswith(".wav"):
        nome_arquivo += ".wav"
    caminho = ASSETS.parent / "sounds" / nome_arquivo
    if not caminho.exists():
        return 1500
    try:
        with wave.open(str(caminho), "rb") as w:
            frames = w.getnframes()
            taxa = w.getframerate()
            return int((frames / float(taxa)) * 1000)
    except Exception:
        return 2000


VOZES_CHEFES = {
    "Goblin": "chefe_goblin.wav",
    "Orc": "chefe_orc.wav",
    "Cavaleiro Negro": "chefe_cavaleiro.wav",
    "Dragão": "chefe_dragao.wav",
    "Rei Demônio": "chefe_rei_demonio.wav",
}


def tocar_fala_chefe(indice_fase):
    """Toca a fala do chefe e libera os botões somente ao término do áudio."""
    if 0 <= indice_fase < len(INIMIGOS):
        nome_chefe = INIMIGOS[indice_fase]["nome"]
        arquivo_som = VOZES_CHEFES.get(nome_chefe)
        if arquivo_som:
            definir_botoes_ativos(False)
            tocar_som(arquivo_som)
            tempo_ms = duracao_wav_ms(arquivo_som) + 150
            janela.after(tempo_ms, lambda: definir_botoes_ativos(True))


def texto(pai, valor, tamanho=10, cor=TEXT, peso="normal", fundo=PANEL, **kwargs):
    return tk.Label(
        pai, text=valor, bg=fundo, fg=cor,
        font=("Segoe UI", tamanho, peso), **kwargs
    )


def log(valor):
    if "historico" not in globals():
        print(valor)
        return

    from datetime import datetime

    try:
        historico.configure(state="normal")
        horario = datetime.now().strftime("%H:%M:%S")
        historico.insert("end", f"  {horario}  ✦  {valor}\n")
        linhas = int(historico.index("end-1c").split(".")[0])
        if linhas > 200:
            historico.delete("1.0", "101.0")
        historico.see("end")
        historico.configure(state="disabled")
    except tk.TclError as erro:
        print(f"Erro no registro: {erro}")


def efeito_flash(cor):
    camada = tk.Frame(janela, bg=cor)
    camada.place(relx=0, rely=0, relwidth=1, relheight=1)
    camada.lift()
    janela.after(85, camada.destroy)


def efeito_visual(nome, duracao=650):
    """Exibe o PNG de efeito sobre o centro da arena sem bloquear os comandos."""
    img = imagem(nome + ".png")
    if img is None:
        log(f"Efeito visual indisponível: {nome}.png")
        return
    efeito = tk.Label(janela, image=img, bg=BG, bd=0, highlightthickness=0)
    efeito.image = img
    efeito.place(relx=0.5, rely=0.50, anchor="center")
    efeito.lift()
    janela.after(duracao, efeito.destroy)


def texto_flutuante(valor, cor=GOLD):
    lbl = tk.Label(
        janela, text=valor, bg=BG, fg=cor,
        font=("Segoe UI", 17, "bold"), padx=12, pady=5
    )
    lbl.place(relx=0.5, rely=0.48, anchor="center")

    def subir(passo=0):
        if passo >= 13:
            lbl.destroy()
            return
        lbl.place_configure(rely=0.48 - passo * 0.010)
        janela.after(32, lambda: subir(passo + 1))

    subir()


def atualizar():
    if player is None:
        return

    inimigo = INIMIGOS[fase]
    barra_player.configure(maximum=max(1, player.hp_max), value=max(0, player.hp))
    barra_enemy.configure(maximum=inimigo["hp"], value=max(0, hp_inimigo))

    hp_player_lbl.configure(text=f"{max(0, player.hp)} / {player.hp_max} HP")
    hp_enemy_lbl.configure(text=f"{max(0, hp_inimigo)} / {inimigo['hp']} HP")
    nome_player_lbl.configure(text=f"{player.nome} • {player.classe}")
    nome_enemy_lbl.configure(text=inimigo["nome"].upper())

    nivel_txt.configure(text=f"NÍVEL {player.nivel}")
    xp_txt.configure(text=f"{player.xp} / 100 XP")
    ouro_txt.configure(text=f"◈  {player.ouro} OURO")
    fase_txt.configure(text=f"CHEFE {fase + 1} / {len(INIMIGOS)}")
    pocoes_txt.configure(text=f"✚  POÇÕES: {player.pocoes}")

    if player.cooldown <= 0:
        cooldown_txt.configure(text="✦ HABILIDADE PRONTA", fg=GREEN)
        habilidade_btn.configure(state="normal", bg="#5A4787")
    else:
        cooldown_txt.configure(text=f"RECARGA: {player.cooldown} TURNO(S)", fg=MUTED)
        habilidade_btn.configure(state="normal", bg="#3A3450")

    img_p = carregar_sprite_limpo(arquivo_personagem(player.classe), 185, 225, limpar_fundo=False)
    img_e = carregar_sprite_limpo(arquivo_personagem(inimigo["nome"]), 185, 225, limpar_fundo=False)

    if img_p:
        arena.itemconfigure(retrato_player_id, image=img_p)
        arena.img_player_atual = img_p
    if img_e:
        arena.itemconfigure(retrato_enemy_id, image=img_e)
        arena.img_enemy_atual = img_e

    try:
        salvar(player)
    except Exception as erro:
        print(f"Não foi possível salvar o progresso: {erro}")


def exibir_confronto(escolha_p, escolha_e, resultado_rodada, dano):
    """Atualiza os medalhões centrais com as mãos jogadas, o banner e o dano."""
    mapa_p = {
        "Pedra": "mao_pedra_arena.png",
        "Papel": "mao_papel_arena.png",
        "Tesoura": "mao_tesoura_arena.png",
    }
    mapa_e = {
        "Pedra": "mao_pedra_inimigo.png",
        "Papel": "mao_papel_inimigo.png",
        "Tesoura": "mao_tesoura_inimigo.png",
    }

    img_p = carregar_imagem_exata(mapa_p.get(escolha_p, ""), 86, 86)
    img_e = carregar_imagem_exata(mapa_e.get(escolha_e, ""), 86, 86)

    if img_p:
        mao_player_lbl.configure(image=img_p, text="")
        mao_player_lbl.image = img_p
    else:
        mao_player_lbl.configure(image="", text=escolha_p.upper())

    if img_e:
        mao_enemy_lbl.configure(image=img_e, text="")
        mao_enemy_lbl.image = img_e
    else:
        mao_enemy_lbl.configure(image="", text=escolha_e.upper())

    placa_player_txt.configure(text=escolha_p.upper())
    placa_enemy_txt.configure(text=escolha_e.upper())

    if resultado_rodada == "vitoria":
        banner_resultado.configure(text=f"VITÓRIA! {escolha_p.upper()} VENCE {escolha_e.upper()}!", fg="#1E5E20")
        banner_dano.configure(text=f"⚔  -{dano} HP", fg=GOLD, bg="#4A151B")
    elif resultado_rodada == "derrota":
        banner_resultado.configure(text=f"DERROTA! {escolha_e.upper()} VENCE {escolha_p.upper()}!", fg="#7A1616")
        banner_dano.configure(text=f"⚔  -{dano} HP", fg=RED, bg="#4A151B")
    else:
        banner_resultado.configure(text=f"EMPATE ({escolha_p.upper()})!", fg="#153B66")
        banner_dano.configure(text="✦  PÔÔÔ! SEM DANO", fg=BLUE, bg=PANEL_HI)


def resetar_confronto():
    """Limpa as mãos jogadas ao iniciar nova batalha contra outro chefe."""
    mao_player_lbl.configure(image="", text="?")
    mao_enemy_lbl.configure(image="", text="?")
    placa_player_txt.configure(text="AGUARDANDO")
    placa_enemy_txt.configure(text="AGUARDANDO")
    banner_resultado.configure(text="ESCOLHA SUA JOGADA!", fg="#2B1805")
    banner_dano.configure(text="⚔  PRONTO PARA O DUELO", fg=GOLD, bg="#4A151B")


def iniciar(classe):
    global player
    nome = entrada_nome.get().strip()
    if not nome:
        messagebox.showwarning("Nome do herói", "Digite o nome do seu herói antes de começar.")
        entrada_nome.after(10, entrada_nome.focus_force)
        return
    player = Player(nome, classe)
    tela_inicio.pack_forget()
    tela_jogo.pack(fill="both", expand=True, padx=20, pady=(0, 12))
    resetar_confronto()
    log(f"Bem-vindo, {nome}! Classe escolhida: {classe}.")
    log(f"Sua jornada começa. Primeiro chefe: {INIMIGOS[0]['nome']}.")
    log("Escolha Pedra, Papel ou Tesoura para iniciar a batalha.")
    atualizar()
    definir_botoes_ativos(False)
    janela.after(450, lambda: tocar_fala_chefe(0))


def definir_botoes_ativos(ativo=True):
    """Habilita ou desabilita todos os botões de combate."""
    estado = "normal" if ativo else "disabled"
    for widget in acoes.winfo_children():
        if isinstance(widget, tk.Button):
            widget.configure(state=estado)
    if ativo:
        atualizar()


def exibir_tela_final(vitoria=True):
    """Exibe uma janela visual temática de Vitória (Trono) ou Derrota (Game Over) centralizada."""
    largura_modal = 560
    altura_modal = 470

    modal = tk.Toplevel(janela)
    modal.title("Vitória Lendária!" if vitoria else "Fim de Jogo")
    modal.configure(bg=BG)
    modal.resizable(False, False)

    janela.update_idletasks()
    x = janela.winfo_rootx() + (janela.winfo_width() - largura_modal) // 2
    y = janela.winfo_rooty() + (janela.winfo_height() - altura_modal) // 2
    modal.geometry(f"{largura_modal}x{altura_modal}+{max(0, x)}+{max(0, y)}")

    modal.transient(janela)
    modal.grab_set()

    cor_tema = GOLD if vitoria else RED
    faixa = tk.Frame(modal, bg=cor_tema, height=5)
    faixa.pack(fill="x")

    titulo = "👑  O TRONO É SEU!  👑" if vitoria else "💀  DERROTADO EM BATALHA  💀"
    tk.Label(modal, text=titulo, bg=BG, fg=cor_tema, font=("Segoe UI", 16, "bold")).pack(pady=(16, 10))

    if vitoria:
        img_final = carregar_imagem_exata("trono.png", 460, 250)
    else:
        img_final = carregar_imagem_exata("game_over.png", 230, 230)

    if img_final:
        moldura_img = tk.Frame(modal, bg=cor_tema, padx=2, pady=2)
        moldura_img.pack(pady=4)
        lbl_img = tk.Label(moldura_img, image=img_final, bg=BG, bd=0)
        lbl_img.image = img_final
        lbl_img.pack()

    mensagem = (
        f"Parabéns, {player.nome}!\nVocê derrotou o Rei Demônio e conquistou a glória eterna!"
        if vitoria else
        f"O herói {player.nome} tombou diante dos inimigos.\nPrepare sua estratégia e tente novamente!"
    )
    tk.Label(modal, text=mensagem, bg=BG, fg=TEXT, font=("Segoe UI", 10), justify="center").pack(pady=(12, 14))

    def encerrar():
        modal.destroy()
        janela.destroy()

    modal.protocol("WM_DELETE_WINDOW", encerrar)

    tk.Button(
        modal, text="CONCLUIR AVENTURA", command=encerrar,
        bg=cor_tema, fg=BG if vitoria else TEXT,
        activebackground="#FFFFFF", activeforeground=BG,
        font=("Segoe UI", 10, "bold"), relief="flat", bd=0,
        padx=22, pady=9, cursor="hand2"
    ).pack()


def verificar():
    global fase, hp_inimigo
    if hp_inimigo <= 0:
        derrotado = INIMIGOS[fase]["nome"]
        tocar_som("win.wav")
        nivel_anterior = player.nivel
        player.ganhar_xp(50)
        player.ouro += 25
        log(f"{derrotado} derrotado! Recompensa: +50 XP e +25 ouro.")
        texto_flutuante("+50 XP     +25 OURO", GOLD)

        atraso_voz = 1300
        if player.nivel > nivel_anterior:
            tocar_som("level_up.wav")
            log(f"SUBIU DE NÍVEL! Agora você está no nível {player.nivel}.")
            atraso_voz = 1800

        fase += 1
        if fase >= len(INIMIGOS):
            try:
                salvar(player)
            except Exception:
                pass
            exibir_tela_final(vitoria=True)
            return

        hp_inimigo = INIMIGOS[fase]["hp"]
        resetar_confronto()
        log(f"Novo desafio: {INIMIGOS[fase]['nome']}!")
        efeito_flash("#245447")

        fase_atual = fase
        definir_botoes_ativos(False)
        janela.after(atraso_voz, lambda: tocar_fala_chefe(fase_atual))

    if player.hp <= 0:
        tocar_som("lose.wav")
        exibir_tela_final(vitoria=False)
        return
    atualizar()


def jogar(escolha):
    global hp_inimigo
    if player is None:
        return
    resposta = jogada_inimigo()
    resultado_rodada = resultado(escolha, resposta)
    dano = random.randint(10, 25)

    exibir_confronto(escolha, resposta, resultado_rodada, dano)

    if resultado_rodada == "vitoria":
        hp_inimigo -= dano
        tocar_som("attack.wav")
        efeito_flash("#245447")
        efeito_visual("explosao", 520)
        texto_flutuante(f"-{dano} HP", GREEN)
        log(f"Você venceu: {escolha} contra {resposta}. Causou {dano} de dano.")
    elif resultado_rodada == "derrota":
        player.hp -= dano
        tocar_som("lose.wav")
        efeito_flash("#572B3A")
        efeito_visual("fogo", 520)
        texto_flutuante(f"-{dano} HP", RED)
        log(f"Você perdeu: {escolha} contra {resposta}. Recebeu {dano} de dano.")
    else:
        log(f"Empate: {escolha} contra {resposta}. Ninguém sofreu dano.")
        tocar_som("empate_po.wav")
        texto_flutuante("EMPATE! PÔÔÔ!", BLUE)

    if player.cooldown > 0:
        player.cooldown -= 1
    verificar()


def habilidade():
    global hp_inimigo
    if player is None:
        return
    if player.cooldown > 0:
        log("Sua habilidade ainda está em recarga.")
        return

    if player.classe == "Guerreiro":
        dano = 35
        tocar_som("attack.wav")
        efeito_flash("#60451F")
        efeito_visual("fogo")
    elif player.classe == "Arqueiro":
        dano = random.randint(20, 45)
        tocar_som("magic.wav")
        efeito_flash("#244B65")
        efeito_visual("explosao")
    else:
        dano = 50
        tocar_som("magic.wav")
        efeito_flash("#49366D")
        efeito_visual("explosao")

    hp_inimigo -= dano
    player.cooldown = 3
    banner_resultado.configure(text=f"HABILIDADE DE {player.classe.upper()}!", fg="#4A1A7A")
    banner_dano.configure(text=f"✦  -{dano} HP", fg=PURPLE, bg="#2E2247")
    texto_flutuante(f"HABILIDADE  -{dano} HP", PURPLE)
    log(f"Habilidade especial de {player.classe}: {dano} de dano!")
    verificar()

def usar_pocao():
    if player is None:
        return
    hp_antes = player.hp
    if player.usar_pocao():
        recuperado = player.hp - hp_antes
        tocar_som("cura.wav")
        efeito_flash("#1D604A")
        efeito_visual("cura")
        texto_flutuante(f"+{recuperado} HP", GREEN)
        log(f"Poção utilizada: recuperou {recuperado} HP.")
        atualizar()
    else:
        log("Poção não utilizada: sua vida está cheia ou o estoque acabou.")
        atualizar()


topo = tk.Frame(janela, bg=BG_LIGHT, height=48)
topo.pack(fill="x")
topo.pack_propagate(False)
marca = tk.Frame(topo, bg=BG_LIGHT)
marca.pack(side="left", padx=20, fill="y")
texto(marca, "⚔", 19, GOLD, "bold", BG_LIGHT).pack(side="left", padx=(0, 8))
texto(marca, "JOKENPÔ            ", 15, GOLD, "bold", BG_LIGHT).pack(side="left")
texto(marca, "RPG ADVENTURE       ", 9, TEXT, "bold", BG_LIGHT).pack(side="left", padx=(8, 0), pady=(5, 0))
texto(marca, "Missaglia's ®️❤️🔑", 9, TEXT, "bold", BG_LIGHT).pack(side="left", padx=(8, 0), pady=(5, 0))
texto(topo, "PEDRA  •  PAPEL  •  TESOURA", 8, MUTED, "bold", BG_LIGHT).pack(side="right", padx=20)

tela_inicio, entrada_nome = criar_tela_inicio(janela, iniciar, abrir_manual, abrir_manual_simples)

tela_jogo = tk.Frame(janela, bg=BG)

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

arena = tk.Canvas(tela_jogo, bg=BG_LIGHT, height=345, highlightthickness=1, highlightbackground=BORDER, bd=0)
arena.pack(fill="both", expand=True)

img_fundo_arena = carregar_imagem_exata("fundo_batalha.png", 940, 355)
if img_fundo_arena:
    arena.create_image(0, 0, image=img_fundo_arena, anchor="nw")
    arena.image = img_fundo_arena

placa_topo_p = tk.Frame(arena, bg="#16325C", width=185, height=42, highlightthickness=2, highlightbackground=GOLD)
placa_topo_p.pack_propagate(False)
tk.Label(placa_topo_p, text="✦ SEU HERÓI", bg="#16325C", fg=GOLD, font=("Segoe UI", 8, "bold")).pack(pady=(2, 0))
nome_player_lbl = tk.Label(placa_topo_p, text="—", bg="#16325C", fg=TEXT, font=("Segoe UI", 9, "bold"))
nome_player_lbl.pack()
arena.create_window(135, 32, window=placa_topo_p)

retrato_player_id = arena.create_image(135, 175)

box_hp_p = tk.Frame(arena, bg=BG, padx=8, pady=4, highlightthickness=1, highlightbackground=BORDER)
hp_player_lbl = tk.Label(box_hp_p, text="0 / 0 HP", bg=BG, fg=TEXT, font=("Segoe UI", 8, "bold"))
hp_player_lbl.pack()
barra_player = ttk.Progressbar(box_hp_p, style="Player.Horizontal.TProgressbar", mode="determinate", length=165)
barra_player.pack(pady=(2, 0))
arena.create_window(135, 308, window=box_hp_p)

moldura_p = tk.Frame(arena, bg=PANEL, width=108, height=118, highlightthickness=2, highlightbackground=BLUE)
moldura_p.pack_propagate(False)
mao_player_lbl = tk.Label(moldura_p, text="?", bg=PANEL, fg=BLUE, font=("Segoe UI", 22, "bold"))
mao_player_lbl.pack(expand=True, fill="both")
placa_player_txt = tk.Label(moldura_p, text="AGUARDANDO", bg=PANEL_HI, fg=TEXT, font=("Segoe UI", 8, "bold"), pady=2)
placa_player_txt.pack(fill="x", side="bottom")
arena.create_window(345, 155, window=moldura_p)

img_vs = carregar_sprite_limpo("vs.png", 115, 115, limpar_fundo=True)
if img_vs:
    arena.create_image(470, 155, image=img_vs)
    arena.img_vs = img_vs
else:
    arena.create_text(470, 155, text="VS", fill=GOLD, font=("Segoe UI", 28, "bold"))

moldura_e = tk.Frame(arena, bg=PANEL, width=108, height=118, highlightthickness=2, highlightbackground=RED)
moldura_e.pack_propagate(False)
mao_enemy_lbl = tk.Label(moldura_e, text="?", bg=PANEL, fg=RED, font=("Segoe UI", 22, "bold"))
mao_enemy_lbl.pack(expand=True, fill="both")
placa_enemy_txt = tk.Label(moldura_e, text="AGUARDANDO", bg=PANEL_HI, fg=TEXT, font=("Segoe UI", 8, "bold"), pady=2)
placa_enemy_txt.pack(fill="x", side="bottom")
arena.create_window(595, 155, window=moldura_e)

pergaminho = tk.Frame(arena, bg="#D8B376", padx=18, pady=4, highlightthickness=2, highlightbackground="#6E471B")
banner_resultado = tk.Label(pergaminho, text="ESCOLHA SUA JOGADA!", bg="#D8B376", fg="#2B1805", font=("Segoe UI", 10, "bold"))
banner_resultado.pack()
arena.create_window(470, 256, window=pergaminho)

banner_dano = tk.Label(arena, text="⚔  PRONTO PARA O DUELO", bg="#4A151B", fg=GOLD, font=("Segoe UI", 9, "bold"), padx=16, pady=3, highlightthickness=2, highlightbackground=GOLD)
arena.create_window(470, 302, window=banner_dano)

placa_topo_e = tk.Frame(arena, bg="#5C161D", width=185, height=42, highlightthickness=2, highlightbackground=GOLD)
placa_topo_e.pack_propagate(False)
tk.Label(placa_topo_e, text="CHEFE INIMIGO", bg="#5C161D", fg=GOLD, font=("Segoe UI", 8, "bold")).pack(pady=(2, 0))
nome_enemy_lbl = tk.Label(placa_topo_e, text="—", bg="#5C161D", fg=TEXT, font=("Segoe UI", 9, "bold"))
nome_enemy_lbl.pack()
arena.create_window(805, 32, window=placa_topo_e)

retrato_enemy_id = arena.create_image(805, 175)

box_hp_e = tk.Frame(arena, bg=BG, padx=8, pady=4, highlightthickness=1, highlightbackground=BORDER)
hp_enemy_lbl = tk.Label(box_hp_e, text="0 / 0 HP", bg=BG, fg=TEXT, font=("Segoe UI", 8, "bold"))
hp_enemy_lbl.pack()
barra_enemy = ttk.Progressbar(box_hp_e, style="Enemy.Horizontal.TProgressbar", mode="determinate", length=165)
barra_enemy.pack(pady=(2, 0))
arena.create_window(805, 308, window=box_hp_e)

painel_baixo = tk.Frame(tela_jogo, bg=BG)
painel_baixo.pack(fill="x", pady=(8, 0))

status = tk.Frame(painel_baixo, bg=PANEL, padx=11, pady=5)
status.pack(fill="x", pady=(0, 6))
pocoes_txt = texto(status, "✚ POÇÕES: 3", 8, GREEN, "bold", PANEL)
pocoes_txt.pack(side="left")
cooldown_txt = texto(status, "✦ HABILIDADE PRONTA", 8, GREEN, "bold", PANEL)
cooldown_txt.pack(side="right")

acoes = tk.Frame(painel_baixo, bg=BG)
acoes.pack(fill="x")


def botao_ilustrado(pai, rotulo, comando, cor, arquivo_icone):
    icone = carregar_imagem_exata(arquivo_icone, 24, 24)
    btn = tk.Button(pai, text=f"  {rotulo}", image=icone if icone else "", compound="left" if icone else "none", command=comando, bg=cor, fg=TEXT, activebackground="#FFFFFF", activeforeground=BG, relief="flat", bd=0, cursor="hand2", font=("Segoe UI", 9, "bold"), padx=8, pady=7)
    if icone:
        btn.image = icone
    return btn


botao_ilustrado(acoes, "PEDRA", lambda: jogar("Pedra"), "#344B68", "mao_pedra_btn.png").pack(side="left", expand=True, fill="x", padx=3)
botao_ilustrado(acoes, "PAPEL", lambda: jogar("Papel"), "#344B68", "mao_papel_btn.png").pack(side="left", expand=True, fill="x", padx=3)
botao_ilustrado(acoes, "TESOURA", lambda: jogar("Tesoura"), "#344B68", "mao_tesoura_btn.png").pack(side="left", expand=True, fill="x", padx=3)

habilidade_btn = botao_ilustrado(acoes, "HABILIDADE", habilidade, "#5A4787", "magia.png")
habilidade_btn.pack(side="left", expand=True, fill="x", padx=3)

botao_ilustrado(acoes, "POÇÃO", usar_pocao, "#28664F", "pocao.png").pack(side="left", expand=True, fill="x", padx=3)

historico_box = tk.Frame(painel_baixo, bg=PANEL, padx=10, pady=6)
historico_box.pack(fill="x", pady=(7, 0))
texto(historico_box, "REGISTRO DA AVENTURA               Missaglia's ®️❤️🔑", 8, GOLD, "bold", PANEL).pack(anchor="w")
historico = tk.Text(historico_box, height=4, bg=PANEL, fg=MUTED, insertbackground=TEXT, relief="flat", wrap="word", font=("Consolas", 8), state="disabled")
historico.pack(fill="x", pady=(3, 0))

janela.after(350, lambda: tocar_som("jokenpo_impacto.wav"))

entrada_nome.focus_force()
janela.mainloop()

