import base64
from pathlib import Path
import streamlit as st
from web.config_web import ROOT, ASSETS, CLASSES_INFO
from web.engine_web import iniciar_novo_jogo
from web.ui_sobre import render_como_jogar_e_autor

def _img_b64(caminho: Path) -> str:
    if not caminho.exists():
        return ""
    return base64.b64encode(caminho.read_bytes()).decode("utf-8")

def render_tela_inicio():
    col_esq, col_dir = st.columns([1.0, 2.2], gap="medium")

    # LADO ESQUERDO: Logo compacta, Nome do Herói e Menus Fechados
    with col_esq:
        logo_path = ROOT / "Designer.png"
        if not logo_path.exists():
            logo_path = ASSETS / "Designer.png"
        if logo_path.exists():
            st.image(str(logo_path), width=155)

        st.markdown("#### 🧙‍♂️ Crie seu Herói(na)")
        nome_heroi = st.text_input(
            "Nome na Aventura:",
            placeholder="Ex: Sir Ricardo, Lady Elena...",
            max_chars=24,
        )

        render_como_jogar_e_autor()

    # LADO DIREITO: Os 3 Cards das Classes milimetricamente alinhados
    with col_dir:
        st.markdown("#### 🛡️ Escolha sua Classe de Combate")
        cols = st.columns(3, gap="small")

        for idx, (classe, info) in enumerate(CLASSES_INFO.items()):
            with cols[idx]:
                b64 = _img_b64(ASSETS / info["imagem"])
                img_html = f'<img src="data:image/png;base64,{b64}" alt="{classe}">' if b64 else ""

                st.markdown(
                    f"""
                    <div class="rpg-card" style="border-top: 3px solid {info['cor']};">
                        <div>
                            <div class="card-sub" style="color:{info['cor']};">{info['subtitulo']}</div>
                            <div style="margin: 2px 0; color:white; font-size:17px; font-weight:800;">{classe.upper()}</div>
                        </div>
                        <div class="portrait-box">{img_html}</div>
                        <div>
                            <p style="color:#AAB6C8; font-size:12px; margin-bottom:6px; line-height:1.3;">{info['descricao']}</p>
                            <div style="color:{info['cor']}; font-weight:700; font-size:12px;">❤️ {info['hp']} HP • ✨ {info['especial']}</div>
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

                if st.button(f"⚔️ Escolher {classe}", key=f"btn_{classe}", type="primary", use_container_width=True):
                    iniciar_novo_jogo(nome_heroi, classe)
                    st.rerun()
