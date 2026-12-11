import random
import time
import wave
import streamlit as st
from player import Player
from enemies import INIMIGOS
from battle import resultado, jogada_inimigo
from web.config_web import SOUNDS, CLASSES_INFO, CHEFES_DETALHES

def _duracao_wav(nome_arquivo: str) -> float:
    """Lê a duração exata em segundos de um arquivo .wav."""
    caminho = SOUNDS / nome_arquivo
    if not caminho.exists():
        return 0.0
    try:
        with wave.open(str(caminho), "rb") as wf:
            frames = wf.getnframes()
            rate = wf.getframerate()
            return round(frames / float(rate), 2)
    except Exception:
        return 3.0

def _ativar_fala_chefe(nome_chefe: str):
    voz = CHEFES_DETALHES[nome_chefe]["voz"]
    duracao = _duracao_wav(voz)
    st.session_state["ultimo_som"] = voz
    st.session_state["fala_chefe_ate"] = time.time() + duracao + 0.4

def iniciar_novo_jogo(nome: str, classe: str):
    """Cria o herói e inicializa a campanha contra os 5 chefes."""
    heroi = Player(nome.strip() or "Aventureiro(a)", classe)
    heroi.bonus_ataque = 0
    heroi.armadura = 0

    primeiro_chefe = INIMIGOS[0]
    st.session_state["heroi"] = heroi
    st.session_state["chefe_idx"] = 0
    st.session_state["chefe_hp"] = primeiro_chefe["hp"]
    st.session_state["chefe_hp_max"] = primeiro_chefe["hp"]
    st.session_state["ultima_jogada_player"] = None
    st.session_state["ultima_jogada_chefe"] = None
    _ativar_fala_chefe(primeiro_chefe["nome"])
    st.session_state["logs_batalha"] = [
        f"⚔️ **{heroi.nome}** ({heroi.classe}) entrou na arena! Desafio: **{primeiro_chefe['nome']}**!"
    ]
    st.session_state["estado_jogo"] = "batalha"

def processar_turno(escolha_player: str, usar_especial: bool = False):
    """Executa uma rodada completa de Jokenpô RPG."""
    heroi: Player = st.session_state["heroi"]
    idx = st.session_state["chefe_idx"]
    chefe = INIMIGOS[idx]
    nome_chefe = chefe["nome"]

    info_classe = CLASSES_INFO[heroi.classe]
    info_chefe = CHEFES_DETALHES[nome_chefe]

    escolha_cpu = jogada_inimigo()
    st.session_state["ultima_jogada_player"] = escolha_player
    st.session_state["ultima_jogada_chefe"] = escolha_cpu

    desfecho = resultado(escolha_player, escolha_cpu)

    if not usar_especial and heroi.cooldown > 0:
        heroi.cooldown -= 1

    if desfecho == "empate":
        st.session_state["ultimo_som"] = "empate_po.wav"
        st.session_state["logs_batalha"].insert(
            0,
            f"🤝 **Empate!** Ambos escolheram **{escolha_player}**. Ninguém sofreu dano.",
        )
        return

    if desfecho == "vitoria":
        if usar_especial and heroi.cooldown == 0:
            dano_min, dano_max = info_classe["dano_especial"]
            dano = random.randint(dano_min, dano_max) + heroi.bonus_ataque + (heroi.nivel * 3)
            heroi.cooldown = info_classe["cooldown_especial"]
            st.session_state["ultimo_som"] = "magic.wav" if heroi.classe == "Mago" else "explosao.wav"
            ataque_txt = f"✨ **{info_classe['especial']}!**"
        else:
            dano_min, dano_max = info_classe["dano_base"]
            dano = random.randint(dano_min, dano_max) + heroi.bonus_ataque + (heroi.nivel * 2)
            st.session_state["ultimo_som"] = "attack.wav"
            ataque_txt = "⚔️ Ataque preciso!"

        st.session_state["chefe_hp"] = max(0, st.session_state["chefe_hp"] - dano)
        st.session_state["logs_batalha"].insert(
            0,
            f"✅ **{escolha_player}** vence **{escolha_cpu}**! {ataque_txt} Causou **{dano} de dano** em **{nome_chefe}**.",
        )

        if st.session_state["chefe_hp"] <= 0:
            nivel_antes = heroi.nivel
            heroi.ganhar_xp(info_chefe["xp"])
            heroi.ouro += info_chefe["ouro"]
            subiu = heroi.nivel > nivel_antes

            msg_vitoria = (
                f"🏆 **{nome_chefe} derrotado!** +**{info_chefe['xp']} XP** e +**{info_chefe['ouro']} Ouro**."
            )
            if subiu:
                msg_vitoria += f" 🌟 **LEVEL UP! Nv.{heroi.nivel}** (HP restaurado!)."
                st.session_state["ultimo_som"] = "level_up.wav"
            else:
                st.session_state["ultimo_som"] = "win.wav"

            st.session_state["logs_batalha"].insert(0, msg_vitoria)

            if idx + 1 >= len(INIMIGOS):
                st.session_state["estado_jogo"] = "vitoria_final"
            else:
                st.session_state["estado_jogo"] = "loja"
        return

    dano_chefe_min, dano_chefe_max = info_chefe["dano"]
    dano_bruto = random.randint(dano_chefe_min, dano_chefe_max)
    dano_recebido = max(4, dano_bruto - heroi.armadura)
    heroi.hp = max(0, heroi.hp - dano_recebido)
    st.session_state["ultimo_som"] = "jokenpo_impacto.wav"

    st.session_state["logs_batalha"].insert(
        0,
        f"💥 **{escolha_cpu}** vence **{escolha_player}**! **{nome_chefe}** causou **{dano_recebido} de dano**.",
    )

    if heroi.hp <= 0:
        st.session_state["ultimo_som"] = "lose.wav"
        st.session_state["estado_jogo"] = "game_over"

def usar_pocao_turno():
    heroi: Player = st.session_state["heroi"]
    if heroi.usar_pocao():
        st.session_state["ultimo_som"] = "cura.wav"
        st.session_state["logs_batalha"].insert(
            0,
            f"🧪 **{heroi.nome}** usou Poção e recuperou **+30 HP**!",
        )
        return True
    return False

def avancar_proximo_chefe():
    proximo_idx = st.session_state["chefe_idx"] + 1
    proximo_chefe = INIMIGOS[proximo_idx]
    st.session_state["chefe_idx"] = proximo_idx
    st.session_state["chefe_hp"] = proximo_chefe["hp"]
    st.session_state["chefe_hp_max"] = proximo_chefe["hp"]
    st.session_state["ultima_jogada_player"] = None
    st.session_state["ultima_jogada_chefe"] = None
    _ativar_fala_chefe(proximo_chefe["nome"])
    st.session_state["logs_batalha"].insert(
        0,
        f"🔥 Novo desafio: **{proximo_chefe['nome']}** ({CHEFES_DETALHES[proximo_chefe['nome']]['titulo']})!",
    )
    st.session_state["estado_jogo"] = "batalha"
