import base64
import time
from pathlib import Path
import streamlit as st
from enemies import INIMIGOS
from web.config_web import ASSETS, SOUNDS, CLASSES_INFO, CHEFES_DETALHES, MAOS_JOGADOR, MAOS_INIMIGO
from web.engine_web import processar_turno, usar_pocao_turno, avancar_proximo_chefe

def _img_b64(caminho: Path) -> str:
    if not caminho.exists():
        return ""
    return base64.b64encode(caminho.read_bytes()).decode("utf-8")

def _tocar_audio_web():
    som = st.session_state.get("ultimo_som")
    if som:
        caminho = SOUNDS / som
        if caminho.exists():
            st.session_state["audio_atual_bytes"] = caminho.read_bytes()
            st.session_state["audio_atual_id"] = time.time()
        st.session_state["ultimo_som"] = None

    audio_bytes = st.session_state.get("audio_atual_bytes")
    if audio_bytes:
        st.audio(audio_bytes, format="audio/wav", autoplay=True)

def render_arena():
    heroi = st.session_state["heroi"]
    estado = st.session_state["estado_jogo"]
    idx = st.session_state["chefe_idx"]
    chefe = INIMIGOS[idx]
    nome_chefe = chefe["nome"]

    info_classe = CLASSES_INFO[heroi.classe]
    info_chefe = CHEFES_DETALHES[nome_chefe]

    # Faixa Superior Compacta de Status
    st.markdown(
        f"""
        <div style="background:#19263A; border:1px solid #344B68; border-radius:8px; padding:6px 14px; margin-bottom:10px; display:flex; justify-content:space-between; flex-wrap:wrap; gap:10px; font-size:13px;">
            <span>🧙 <b>{heroi.nome}</b> ({heroi.classe} • Nv.{heroi.nivel})</span>
            <span>❤️ <b>HP:</b> {heroi.hp}/{heroi.hp_max}</span>
            <span>🧪 <b>Poções:</b> {heroi.pocoes}</span>
            <span>🪙 <b>Ouro:</b> {heroi.ouro}g</span>
            <span>🏆 <b>Campanha:</b> Chefe {idx + 1} de {len(INIMIGOS)}</span>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # TELA DE VITÓRIA FINAL
    if estado == "vitoria_final":
        _tocar_audio_web()
        st.balloons()
        c_v1, c_v2 = st.columns([1, 2.5])
        with c_v1:
            img_vit = ASSETS / "vitoria.png"
            if img_vit.exists():
                st.image(str(img_vit), width=170)
        with c_v2:
            st.success(f"👑 **GLÓRIA ETERNA, {heroi.nome.upper()}!** Você derrotou o Rei Demônio e libertou o Reino Sombrio!")
            st.write(f"**Resumo:** Classe **{heroi.classe}** | Nível **{heroi.nivel}** | Ouro **{heroi.ouro}g**")
            if st.button("🔄 Jogar Novamente", type="primary"):
                st.session_state.clear()
                st.rerun()
        return

    # TELA DE GAME OVER
    if estado == "game_over":
        _tocar_audio_web()
        c_g1, c_g2 = st.columns([1, 2.5])
        with c_g1:
            img_go = ASSETS / "game_over.png"
            if img_go.exists():
                st.image(str(img_go), width=170)
        with c_g2:
            st.error(f"💀 **{heroi.nome} caiu em combate diante de {nome_chefe}!**")
            if st.button("🔄 Tentar Novamente", type="primary"):
                st.session_state.clear()
                st.rerun()
        return

    # TELA DE LOJA DO MERCADOR
    if estado == "loja":
        _tocar_audio_web()
        st.markdown(f"#### ⛺ Acampamento & Mercador (Próximo: **{INIMIGOS[idx + 1]['nome']}**)")
        st.info(f"🪙 Você possui **{heroi.ouro} moedas de ouro**. Reforce seus equipamentos antes do próximo combate!")

        c_l1, c_l2, c_l3 = st.columns(3)
        with c_l1:
            st.markdown("**🧪 Poção (+30 HP)** — 25g")
            if st.button("Comprar Poção (25g)", disabled=heroi.ouro < 25, use_container_width=True):
                heroi.ouro -= 25
                heroi.pocoes += 1
                st.session_state["ultimo_som"] = "moeda.wav"
                st.rerun()
        with c_l2:
            st.markdown("**⚔️ Arma (+4 Atq)** — 45g")
            if st.button("Melhorar Ataque (45g)", disabled=heroi.ouro < 45, use_container_width=True):
                heroi.ouro -= 45
                heroi.bonus_ataque += 4
                st.session_state["ultimo_som"] = "moeda.wav"
                st.rerun()
        with c_l3:
            st.markdown("**🛡️ Escudo (+3 Def)** — 45g")
            if st.button("Melhorar Defesa (45g)", disabled=heroi.ouro < 45, use_container_width=True):
                heroi.ouro -= 45
                heroi.armadura += 3
                st.session_state["ultimo_som"] = "moeda.wav"
                st.rerun()

        if st.button(f"🔥 Enfrentar Próximo Chefe: {INIMIGOS[idx + 1]['nome']} →", type="primary", use_container_width=True):
            avancar_proximo_chefe()
            st.rerun()
        return

    # ARENA COMPACTA LATERAL (CABE EM 100% DE ZOOM)
    col_esq, col_dir = st.columns(2, gap="medium")

    with col_esq:
        st.markdown(f"**🛡️ {heroi.nome}** ({heroi.classe})")
        st.progress(max(0.0, heroi.hp / heroi.hp_max), text=f"HP: {heroi.hp} / {heroi.hp_max}")

        c_hi, c_hm = st.columns([1, 1])
        with c_hi:
            b64_p = _img_b64(ASSETS / info_classe["imagem"])
            if b64_p:
                st.markdown(f'<div class="portrait-box" style="height:105px; margin:2px 0;"><img src="data:image/png;base64,{b64_p}" style="max-height:92px;"></div>', unsafe_allow_html=True)
            st.caption(f"⚔️ +{heroi.bonus_ataque} Atq | 🛡️ +{heroi.armadura} Def")
        with c_hm:
            jog_p = st.session_state.get("ultima_jogada_player")
            if jog_p:
                p_mao = ASSETS / MAOS_JOGADOR[jog_p]
                if p_mao.exists():
                    st.image(str(p_mao), caption=f"Você: {jog_p}", width=80)
            else:
                st.caption("Escolha sua jogada abaixo")

        # Fragmento isolado: atualiza apenas os botões sem cortar o áudio!
        @st.fragment(run_every="1s")
        def render_controles_combate():
            fala_ate = st.session_state.get("fala_chefe_ate", 0.0)
            chefe_falando = time.time() < fala_ate

            usar_esp = False
            c_opt1, c_opt2 = st.columns([1.3, 1])
            with c_opt1:
                if heroi.cooldown == 0:
                    usar_esp = st.checkbox(f"✨ {info_classe['especial']}", value=False, disabled=chefe_falando)
                else:
                    st.caption(f"⏳ Especial em {heroi.cooldown} turno(s)")
            with c_opt2:
                if st.button(f"🧪 Poção ({heroi.pocoes})", disabled=chefe_falando or heroi.pocoes <= 0 or heroi.hp >= heroi.hp_max, use_container_width=True):
                    usar_pocao_turno()
                    st.rerun()

            if chefe_falando:
                restante = int(max(1, fala_ate - time.time()))
                c_aviso, c_pular = st.columns([2.3, 1])
                with c_aviso:
                    st.warning(f"🔊 Ouça **{nome_chefe}** ({restante}s)...")
                with c_pular:
                    if st.button("⏩ Liberar", use_container_width=True):
                        st.session_state["fala_chefe_ate"] = 0.0
                        st.rerun()

            b1, b2, b3 = st.columns(3)
            with b1:
                if st.button("✊ PEDRA", type="primary", disabled=chefe_falando, use_container_width=True):
                    processar_turno("Pedra", usar_esp)
                    st.rerun()
            with b2:
                if st.button("✋ PAPEL", type="primary", disabled=chefe_falando, use_container_width=True):
                    processar_turno("Papel", usar_esp)
                    st.rerun()
            with b3:
                if st.button("✌️ TESOURA", type="primary", disabled=chefe_falando, use_container_width=True):
                    processar_turno("Tesoura", usar_esp)
                    st.rerun()

        render_controles_combate()

    with col_dir:
        st.markdown(f"**👹 {nome_chefe}** — *{info_chefe['titulo']}*")
        hp_c = st.session_state["chefe_hp"]
        hp_c_max = st.session_state["chefe_hp_max"]
        st.progress(max(0.0, hp_c / hp_c_max), text=f"HP: {hp_c} / {hp_c_max}")

        c_ci, c_cm = st.columns([1, 1])
        with c_ci:
            b64_c = _img_b64(ASSETS / info_chefe["imagem"])
            if b64_c:
                st.markdown(f'<div class="portrait-box" style="height:105px; margin:2px 0;"><img src="data:image/png;base64,{b64_c}" style="max-height:92px;"></div>', unsafe_allow_html=True)
        with c_cm:
            jog_c = st.session_state.get("ultima_jogada_chefe")
            if jog_c:
                c_mao = ASSETS / MAOS_INIMIGO[jog_c]
                if c_mao.exists():
                    st.image(str(c_mao), caption=f"Chefe: {jog_c}", width=80)

        _tocar_audio_web()

        st.markdown("**📜 Crônicas da Batalha**")
        for linha in st.session_state.get("logs_batalha", [])[:2]:
            st.markdown(f"<div class='log-box' style='padding:6px 10px; font-size:12.5px;'>{linha}</div>", unsafe_allow_html=True)

        if st.button("🏳️ Abandonar Partida", use_container_width=True):
            st.session_state.clear()
            st.rerun()
