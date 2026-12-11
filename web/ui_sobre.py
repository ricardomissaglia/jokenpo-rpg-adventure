import streamlit as st
from manual import MANUAL_JOGO

def render_como_jogar_e_autor():
    """Renderiza os expanders fechados por padrão com o Manual Completo e Sobre o Autor."""
    with st.expander("📖 Como Jogar & Manual Completo", expanded=False):
        capitulos = list(MANUAL_JOGO.keys())
        cap_escolhido = st.selectbox("Selecione o capítulo do guia:", capitulos, key="sel_manual_cap")
        texto_formatado = MANUAL_JOGO[cap_escolhido].replace("\n", "  \n")
        st.markdown(f"<div style='font-size:13px; line-height:1.55; color:#D9E3EE;'>{texto_formatado}</div>", unsafe_allow_html=True)

    with st.expander("👤 Sobre o Autor — Ricardo Missaglia", expanded=False):
        st.markdown(
            """
            <div style="font-size:13px; line-height:1.55; color:#D9E3EE;">
            <strong>Ricardo Missaglia — Consultor de Transformação Digital & Governança de TI</strong><br><br>
            Mais de <strong>25 anos de experiência</strong> liderando projetos estratégicos na interseção entre Tecnologia, Negócios e Processos (CRM, ERP, BI, Cloud, FinOps e Automação).<br><br>
            O <strong>Jokenpô RPG Adventure</strong> une criatividade, engenharia de software modular em Python, áudio/voz sintetizada e design de interface para transformar a mecânica clássica de Pedra, Papel e Tesoura em uma experiência interativa de RPG.<br><br>
            🔗 <strong>Portfólio Oficial:</strong> <a href="https://www.itrustyou.com.br" target="_blank" style="color:#00D4FF;">www.itrustyou.com.br</a><br>
            🛠️ <strong>Stack:</strong> Python • Streamlit • Arquitetura Modular • Áudio WAV • Google Gemini & OpenAI
            </div>
            """,
            unsafe_allow_html=True,
        )
