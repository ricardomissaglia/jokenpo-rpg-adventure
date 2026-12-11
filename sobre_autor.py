import tkinter as tk
from tkinter import ttk, messagebox
import webbrowser
from recursos import recurso_caminho

# Identidade visual alinhada ao projeto
BG = "#0D1422"
BG_LIGHT = "#121D2E"
PANEL = "#19263A"
PANEL_HI = "#22334C"
BORDER = "#344B68"
GOLD = "#F4C76A"
TEXT = "#F4F6FA"
MUTED = "#AAB6C8"

URL_PORTFOLIO = "https://portfolio.itrustyou.com.br/p%C3%A1gina-inicial"


def abrir_janela_sobre_autor(root_pai=None):
    """Exibe a janela 'Sobre o Autor' com trajetória, portfólio e créditos."""
    janela = tk.Toplevel(root_pai) if root_pai else tk.Tk()
    janela.title("Sobre o Autor | Jokenpô RPG Adventure")
    janela.configure(bg=BG)
    janela.geometry("640x660")
    janela.minsize(540, 520)
    janela.resizable(True, True)

    try:
        icone = str(recurso_caminho("Jokenpo.ico"))
        janela.iconbitmap(icone)
    except Exception:
        pass

    if root_pai:
        janela.transient(root_pai.winfo_toplevel())
        janela.grab_set()

        # Centraliza sobre a janela principal
        janela.update_idletasks()
        x = root_pai.winfo_rootx() + (root_pai.winfo_width() - 640) // 2
        y = root_pai.winfo_rooty() + (root_pai.winfo_height() - 660) // 2
        janela.geometry(f"+{max(0, x)}+{max(0, y)}")

    # Faixa superior dourada
    faixa = tk.Frame(janela, bg=GOLD, height=5)
    faixa.pack(fill="x")
    faixa.pack_propagate(False)

    # Área principal com barra de rolagem
    area = tk.Frame(janela, bg=BG)
    area.pack(fill="both", expand=True)

    canvas = tk.Canvas(area, bg=BG, highlightthickness=0, bd=0)
    barra_rolagem = ttk.Scrollbar(area, orient="vertical", command=canvas.yview)
    canvas.configure(yscrollcommand=barra_rolagem.set)

    barra_rolagem.pack(side="right", fill="y")
    canvas.pack(side="left", fill="both", expand=True)

    conteudo = tk.Frame(canvas, bg=BG)
    janela_canvas = canvas.create_window((0, 0), window=conteudo, anchor="nw")

    def ajustar_conteudo(event):
        canvas.configure(scrollregion=canvas.bbox("all"))

    def ajustar_largura(event):
        canvas.itemconfigure(janela_canvas, width=event.width)

    def rolar_mouse(event):
        canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

    conteudo.bind("<Configure>", ajustar_conteudo)
    canvas.bind("<Configure>", ajustar_largura)
    canvas.bind_all("<MouseWheel>", rolar_mouse)

    def ao_fechar():
        canvas.unbind_all("<MouseWheel>")
        janela.destroy()

    janela.protocol("WM_DELETE_WINDOW", ao_fechar)

    # --- CABEÇALHO ---
    tk.Label(
        conteudo,
        text="SOBRE O CRIADOR",
        font=("Segoe UI", 10, "bold"),
        fg=GOLD,
        bg=BG
    ).pack(pady=(24, 6))

    tk.Label(
        conteudo,
        text="Ricardo Missaglia",
        font=("Segoe UI", 24, "bold"),
        fg=TEXT,
        bg=BG
    ).pack(pady=(0, 4))

    tk.Label(
        conteudo,
        text="CONSULTOR DE TRANSFORMAÇÃO DIGITAL",
        font=("Segoe UI", 10, "bold"),
        fg=GOLD,
        bg=BG
    ).pack()

    tk.Label(
        conteudo,
        text="Idealizador e criador do Jokenpô RPG Adventure",
        font=("Segoe UI", 9),
        fg=MUTED,
        bg=BG
    ).pack(pady=(4, 18))

    # --- TRAJETÓRIA ---
    painel = tk.Frame(
        conteudo,
        bg=PANEL,
        highlightthickness=1,
        highlightbackground=BORDER
    )
    painel.pack(fill="x", padx=28, pady=5)

    tk.Label(
        painel,
        text="MINHA TRAJETÓRIA",
        font=("Segoe UI", 10, "bold"),
        fg=GOLD,
        bg=PANEL
    ).pack(pady=(16, 8))

    apresentacao = (
        "Mais de 25 anos atuando na interseção entre Tecnologia, "
        "Negócios e Processos, liderando projetos estratégicos de "
        "transformação digital, governança de TI, CRM, ERP, BI e automação.\n\n"
        "O Jokenpô RPG Adventure nasceu da combinação entre criatividade, "
        "tecnologia e o desejo de transformar aprendizado em uma experiência "
        "interativa — integrando a linha de projetos digitais ao lado de "
        "iniciativas como o Risk Vision.\n\n"
        "Este jogo representa uma jornada de experimentação e evolução "
        "contínua, unindo programação, design de interface, lógica e "
        "inteligência artificial."
    )

    tk.Label(
        painel,
        text=apresentacao,
        font=("Segoe UI", 9),
        fg=MUTED,
        bg=PANEL,
        justify="center",
        wraplength=500,
        padx=20
    ).pack(pady=(0, 18))

    # --- PORTFÓLIO ---
    portfolio = tk.Frame(
        conteudo,
        bg=PANEL_HI,
        highlightthickness=1,
        highlightbackground=BORDER
    )
    portfolio.pack(fill="x", padx=28, pady=12)

    tk.Label(
        portfolio,
        text="CONHEÇA MEU PORTFÓLIO COMPLETO",
        font=("Segoe UI", 11, "bold"),
        fg=GOLD,
        bg=PANEL_HI
    ).pack(pady=(14, 4))

    tk.Label(
        portfolio,
        text="Acesse minha trajetória profissional, formação, redes sociais e outros projetos.",
        font=("Segoe UI", 9),
        fg=TEXT,
        bg=PANEL_HI,
        wraplength=480
    ).pack(pady=4)

    def abrir_portfolio():
        try:
            abriu = webbrowser.open_new_tab(URL_PORTFOLIO)
            if not abriu:
                messagebox.showwarning(
                    "Portfólio",
                    "Não foi possível abrir o navegador automaticamente."
                )
        except Exception as erro:
            messagebox.showerror("Erro ao abrir portfólio", str(erro))

    tk.Button(
        portfolio,
        text="ACESSAR PORTFÓLIO DE RICARDO MISSAGLIA  ↗",
        command=abrir_portfolio,
        font=("Segoe UI", 10, "bold"),
        fg="#142033",
        bg=GOLD,
        activebackground="#D9AD55",
        activeforeground="#142033",
        relief="flat",
        bd=0,
        padx=20,
        pady=10,
        cursor="hand2"
    ).pack(pady=(8, 16))

    # --- TECNOLOGIAS E CRÉDITOS ---
    tk.Label(
        conteudo,
        text="TECNOLOGIAS E CRÉDITOS DO PROJETO",
        font=("Segoe UI", 11, "bold"),
        fg=GOLD,
        bg=BG
    ).pack(pady=(16, 10))

    creditos = [
        (
            "PYTHON",
            "Linguagem de programação utilizada na construção de toda a lógica e estrutura do jogo."
        ),
        (
            "TKINTER / TTK",
            "Framework utilizado na criação das interfaces gráficas, janelas interativas e componentes visuais."
        ),
        (
            "ARQUITETURA MODULAR",
            "Separação limpa entre regras de combate, personagens, inimigos, áudio, salvamento e manual."
        ),
        (
            "RECURSOS GRÁFICOS E SONOROS",
            "Ilustrações PNG, efeitos visuais de combate e efeitos sonoros WAV sintetizados."
        ),
        (
            "GEMINI – GOOGLE",
            "Colaboração com inteligência artificial na estruturação do Manual Interativo do Jogador, "
            "conversão de documentação em código Python e integração visual com Tkinter."
        ),
        (
            "CHATGPT – OPENAI",
            "Apoio com inteligência artificial na concepção, programação, revisão de código, "
            "depuração e desenvolvimento de funcionalidades."
        ),
    ]

    for titulo, descricao in creditos:
        item = tk.Frame(
            conteudo,
            bg=PANEL,
            highlightthickness=1,
            highlightbackground=BORDER
        )
        item.pack(fill="x", padx=28, pady=4)

        tk.Label(
            item,
            text=titulo,
            font=("Segoe UI", 9, "bold"),
            fg=GOLD,
            bg=PANEL,
            anchor="w"
        ).pack(fill="x", padx=14, pady=(9, 2))

        tk.Label(
            item,
            text=descricao,
            font=("Segoe UI", 8),
            fg=MUTED,
            bg=PANEL,
            justify="left",
            anchor="w",
            wraplength=510
        ).pack(fill="x", padx=14, pady=(0, 9))

    # --- ASSINATURA E BOTÃO FECHAR ---
    tk.Frame(conteudo, bg=BORDER, height=1).pack(fill="x", padx=45, pady=(18, 12))

    tk.Label(
        conteudo,
        text="CONCEPÇÃO E DESENVOLVIMENTO • RICARDO MISSAGLIA",
        font=("Segoe UI", 8, "bold"),
        fg=GOLD,
        bg=BG
    ).pack()

    tk.Label(
        conteudo,
        text="COPYRIGHT © 2025–2026 • Missaglia's — Todos os direitos reservados.",
        font=("Segoe UI", 8),
        fg=MUTED,
        bg=BG
    ).pack(pady=(2, 14))

    tk.Button(
        conteudo,
        text="FECHAR JANELA",
        command=ao_fechar,
        font=("Segoe UI", 9, "bold"),
        fg=TEXT,
        bg="#344B68",
        activebackground="#FFFFFF",
        activeforeground=BG,
        relief="flat",
        bd=0,
        padx=18,
        pady=8,
        cursor="hand2"
    ).pack(pady=(0, 24))

    if not root_pai:
        janela.mainloop()


if __name__ == "__main__":
    abrir_janela_sobre_autor()
