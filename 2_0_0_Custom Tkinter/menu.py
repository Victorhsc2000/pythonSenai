# pip install customtkinter
# pip install pillow
import customtkinter as ctk
from calculadora import JanelaCalculadora

# Definindo o tema de aparência da janela (light, dark, system)
ctk.set_appearance_mode("dark")

# Definindo a cor padrão dos elementos
ctk.set_default_color_theme("blue")

# Criando a janela (Interface gráfica principal)
janela = ctk.CTk()
janela.geometry("400x550")  # 400 = Largura e 550 = Altura
janela.title("Menu do Sistema")

janela_calculadora = None


def abrir_calculadora():
    global janela_calculadora
    if janela_calculadora is not None and janela_calculadora.winfo_exists():
        janela_calculadora.lift()
        janela_calculadora.focus()
        status_login.configure(text="Calculadora já está aberta.", text_color="#60a5fa")
        return

    janela_calculadora = JanelaCalculadora(janela)
    status_login.configure(text="Calculadora aberta.", text_color="#34d399")


def cotacao_frete():
    status_login.configure(text="Módulo de Cotação de Frete em desenvolvimento.", text_color="#fbbf24")


def sair_sistema():
    janela.destroy()


# Título e subtítulo
titulo = ctk.CTkLabel(janela, text="COTA FRETE", font=("Roboto", 21, "bold"), text_color="blue")
titulo.pack(pady=40)

subtitulo = ctk.CTkLabel(janela, text="MENU PRINCIPAL", font=("Roboto", 21, "bold"))
subtitulo.pack(pady=40)

# Botões do menu
botao_frete = ctk.CTkButton(
    janela,
    text="COTAÇÃO DE FRETE",
    font=("Roboto", 15, "bold"),
    width=300,
    height=50,
    command=cotacao_frete,
)
botao_frete.pack(pady=20)

botao_calc = ctk.CTkButton(
    janela,
    text="CALCULADORA",
    font=("Roboto", 15, "bold"),
    width=300,
    height=50,
    command=abrir_calculadora,
)
botao_calc.pack(pady=20)

botao_sair = ctk.CTkButton(
    janela,
    text="SAIR",
    font=("Roboto", 15, "bold"),
    width=300,
    height=50,
    fg_color="red",
    hover_color="gray",
    command=sair_sistema,
)
botao_sair.pack(pady=20)

# Campo de status
status_login = ctk.CTkLabel(janela, text="")
status_login.pack(pady=10)

janela.mainloop()