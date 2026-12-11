import streamlit as st

MANUAL_WEB = {
    "1. Apresentação": """JOKENPÔ RPG ADVENTURE — Manual do Jogador
Gênero: RPG de fantasia medieval com combate Pedra, Papel e Tesoura

Jokenpô RPG Adventure combina elementos tradicionais de RPG com a mecânica clássica de Pedra, Papel e Tesoura. Você escolhe um herói, desenvolve suas habilidades e enfrenta cinco grandes chefes em sequência.

Durante a aventura, você poderá:
• Escolher entre três classes de heróis (Guerreiro, Arqueiro ou Mago).
• Utilizar ataques convencionais e habilidades especiais.
• Recuperar pontos de vida utilizando poções.
• Acumular experiência (XP), evoluir de nível e ganhar ouro.""",

    "2. Personagens": """ESCOLHENDO SEU PERSONAGEM

• GUERREIRO: Especializado em combate direto e resistência (140 HP iniciais). Habilidade Especial: Golpe Devastador.
• ARQUEIRO: Combina precisão e ataques rápidos de alto dano crítico (120 HP iniciais). Habilidade Especial: Flecha Explosiva.
• MAGO: Especializado em poderes arcanos de grande intensidade (110 HP iniciais). Habilidade Especial: Explosão Arcana.""",

    "3. Os Cinco Chefes": """OS CINCO GRANDES CHEFES DA CAMPANHA

1. Goblin — Saqueador das Cavernas
2. Orc — Brutamontes da Horda
3. Cavaleiro Negro — Guardião da Fortaleza
4. Dragão — Senhor das Chamas
5. Rei Demônio — Soberano do Reino Sombrio

Cada vitória permite avançar ao acampamento do Mercador e enfrentar o próximo desafio.""",

    "4. Sistema de Combate & Especiais": """COMO FUNCIONA O COMBATE

• PEDRA vence TESOURA | TESOURA vence PAPEL | PAPEL vence PEDRA.
• Vitória no turno: Você ataca o chefe com o poder da sua classe + bônus de nível e arma.
• Habilidade Especial: Marque a caixa do golpe especial antes de jogar. Se vencer a rodada, causa dano massivo (recarga de 3 turnos).
• Empate: Ninguém sofre dano.
• Derrota no turno: O chefe contra-ataca e reduz seu HP.""",

    "5. Poções, XP & Mercador": """RECURSOS E EVOLUÇÃO

• Poções: Você inicia com 3 poções. Cada poção recupera +30 HP sem gastar seu turno de ataque.
• Experiência (XP) & Level Up: Ao derrotar chefes, você ganha XP. A cada 100 XP, sobe de nível (+20 HP máximo e vida totalmente restaurada).
• Mercador: Entre os chefes, gaste o Ouro ganho para comprar poções, afiar sua arma (+Ataque) ou reforçar sua armadura (+Defesa)."""
}

def render_como_jogar_e_autor():
    """Renderiza os expanders fechados por padrão com o Manual e Sobre o Autor."""
    with st.expander("📖 Como Jogar & Manual Completo", expanded=False):
        capitulos = list(MANUAL_WEB.keys())
        cap_escolhido = st.selectbox("Selecione o capítulo do guia:", capitulos, key="sel_manual_cap")
        texto_formatado = MANUAL_WEB[cap_escolhido].replace("\n", "  \n")
        st.markdown(f"<div style='font-size:13px; line-height:1.55; color:#D9E3EE;'>{texto_formatado}</div>", unsafe_allow_html=True)

    with st.expander("👤 Sobre o Autor — Ricardo Missaglia", expanded=False):
        st.markdown(
            """
            <div style="font-size:13px; line-height:1.55; color:#D9E3EE;">
            <strong>Ricardo Missaglia — Consultor de Transformação Digital & Governança de TI</strong><br><br>
            Mais de <strong>25 anos de experiência</strong> liderando projetos estratégicos na interseção entre Tecnologia, Negócios e Processos (CRM, ERP, BI, Cloud, FinOps e Automação).<br><br>
            O <strong>Jokenpô RPG Adventure</strong> une criatividade, engenharia de software modular em Python, áudio/voz sintetizada e design de interface para transformar a mecânica clássica de Pedra, Papel e Tesoura em uma experiência interativa de RPG.<br><br>
            🔗 <strong>Portfólio Oficial:</strong> <a href="https://www.itrustyou.com.br" target="_blank" style="color:#00D4FF;">https://itrustyou.com.br</a><br>
            🛠️ <strong>Stack:</strong> Python • Streamlit • Arquitetura Modular • Áudio WAV • Google Gemini & OpenAI
            </div>
            """,
            unsafe_allow_html=True,
        )
