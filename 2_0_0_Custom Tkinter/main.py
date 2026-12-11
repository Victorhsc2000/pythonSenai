# pip install customtkinter
# pip install pillow
import customtkinter as ctk
from PIL import Image
from calculadora import JanelaCalculadora
from cotacao_frete import AplicativoFreteEscuro

EMAIL = "victor"
SENHA = "1234"


class MenuPrincipal(ctk.CTkToplevel):
    def __init__(self, master):
        super().__init__(master)

        self.master = master
        self.title("Menu do Sistema")
        self.geometry("400x550")
        self.resizable(False, False)

        self.janela_calculadora = None
        self.app_frete = None

        # Se o usuário fechar o menu no "X", encerra o aplicativo inteiro
        self.protocol("WM_DELETE_WINDOW", self.sair_sistema)

        titulo = ctk.CTkLabel(
            self,
            text="COTA FRETE",
            font=("Roboto", 21, "bold"),
            text_color="blue",
        )
        titulo.pack(pady=40)

        subtitulo = ctk.CTkLabel(
            self,
            text="MENU PRINCIPAL",
            font=("Roboto", 21, "bold"),
        )
        subtitulo.pack(pady=40)

        botao_frete = ctk.CTkButton(
            self,
            text="COTAÇÃO DE FRETE",
            font=("Roboto", 15, "bold"),
            width=300,
            height=50,
            command=self.cotacao_frete,
        )
        botao_frete.pack(pady=20)

        botao_calc = ctk.CTkButton(
            self,
            text="CALCULADORA",
            font=("Roboto", 15, "bold"),
            width=300,
            height=50,
            command=self.abrir_calculadora,
        )
        botao_calc.pack(pady=20)

        botao_sair = ctk.CTkButton(
            self,
            text="SAIR",
            font=("Roboto", 15, "bold"),
            width=300,
            height=50,
            fg_color="red",
            hover_color="gray",
            command=self.sair_sistema,
        )
        botao_sair.pack(pady=20)

        self.status_menu = ctk.CTkLabel(self, text="")
        self.status_menu.pack(pady=10)

    def abrir_calculadora(self):
        if self.janela_calculadora is not None and self.janela_calculadora.winfo_exists():
            self.janela_calculadora.lift()
            self.janela_calculadora.focus()
            self.status_menu.configure(text="Calculadora já está aberta.", text_color="#60a5fa")
            return

        self.janela_calculadora = JanelaCalculadora(self)
        self.status_menu.configure(text="Calculadora aberta.", text_color="#34d399")

    def cotacao_frete(self):
        if self.app_frete is not None and self.app_frete.root.winfo_exists():
            self.app_frete.root.lift()
            self.app_frete.root.focus()
            self.status_menu.configure(
                text="Cotação de Frete já está aberta.",
                text_color="#60a5fa",
            )
            return

        self.app_frete = AplicativoFreteEscuro(self)
        self.status_menu.configure(
            text="Cotação de Frete aberta.",
            text_color="#34d399",
        )

    def sair_sistema(self):
        self.master.destroy()


def abrir_menu():
    janela.withdraw()  # Esconde a janela de login
    menu = MenuPrincipal(janela)
    menu.lift()
    menu.focus()


def valida_login():
    email_digitado = email.get().strip()
    senha_digitada = senha.get().strip()

    if EMAIL == email_digitado and SENHA == senha_digitada:
        status_login.configure(
            text="Acessando...",
            text_color="green",
            font=("Roboto", 15, "bold"),
        )
        # Pequeno atraso de 500ms para o usuário ver "Acessando..." antes de abrir o menu
        janela.after(500, abrir_menu)
    else:
        status_login.configure(
            text="Usuário e/ou Senha incorretos!",
            text_color="red",
            font=("Roboto", 15, "bold"),
        )


# Definindo o tema de aparência da janela (light, dark, system)
ctk.set_appearance_mode("dark")

# Definindo a cor padrão dos elementos
ctk.set_default_color_theme("blue")

# Criando a janela (Interface gráfica principal de login)
janela = ctk.CTk()
janela.geometry("400x550")
janela.resizable(False, False)
janela.title("Login do Sistema")

titulo = ctk.CTkLabel(janela, text="Bem vindo Ao Sistema!", font=("Roboto", 21, "bold"))
titulo.pack(pady=40)

imagem = ctk.CTkImage(dark_image=Image.open("logo.png"), size=(250, 130))
visualizar = ctk.CTkLabel(janela, image=imagem, text="")
visualizar.pack(pady=10)

email = ctk.CTkEntry(janela, placeholder_text="Digite seu email", width=300, height=40)
email.pack(pady=10)

senha = ctk.CTkEntry(janela, show="*", placeholder_text="Digite sua senha", width=300, height=40)
senha.pack(pady=10)

botao = ctk.CTkButton(
    janela,
    text="ACESSAR",
    font=("Roboto", 15, "bold"),
    width=300,
    height=50,
    command=valida_login,
)
botao.pack(pady=20)

status_login = ctk.CTkLabel(janela, text="")
status_login.pack(pady=10)

janela.mainloop()