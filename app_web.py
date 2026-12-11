import streamlit as st
from web.config_web import gerar_estilo_rpg_css
from web.ui_inicio import render_tela_inicio
from web.ui_arena import render_arena

st.set_page_config(
    page_title="Jokenpô RPG Adventure",
    page_icon="⚔️",
    layout="wide",
)

em_batalha = "estado_jogo" in st.session_state
st.markdown(gerar_estilo_rpg_css(com_fundo_batalha=em_batalha), unsafe_allow_html=True)

st.markdown(
    """
    <div class="rpg-banner">
        <div>
            <div class="rpg-title">⚔️ JOKENPÔ RPG ADVENTURE</div>
            <div class="rpg-sub">Campanha por Turnos • 3 Classes • 5 Chefes Lendários</div>
        </div>
        <div style="text-align:center;">
            <a href="https://www.itrustyou.com.br" target="_blank" rel="noopener noreferrer"
               style="color:#00D4FF; text-decoration:none; font-weight:700; font-size:14px; background:rgba(0, 212, 255, 0.12); padding:6px 14px; border-radius:20px; border:1px solid rgba(0, 212, 255, 0.35);">
               🌐 https://www.itrustyou.com.br
            </a>
        </div>
        <div style="color:#F4F6FA; font-weight:700; font-size:14px;">
            Missaglia's ® <span style="color:#F06B7B;">❤</span> <span style="color:#E7BD65;">🔑</span>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

if not em_batalha:
    render_tela_inicio()
else:
    render_arena()
