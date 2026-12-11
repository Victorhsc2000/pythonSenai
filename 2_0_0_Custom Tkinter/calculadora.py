import customtkinter as ctk


class JanelaCalculadora(ctk.CTkToplevel):
    def __init__(self, master):
        super().__init__(master)

        self.title("Calculadora")
        self.geometry("340x480")
        self.resizable(False, False)

        self.lift()
        self.focus()

        self.expressao = ""
        self.resultado_mostrado = False

        self.grid_columnconfigure((0, 1, 2, 3), weight=1, uniform="col")
        self.grid_rowconfigure(0, weight=2)
        self.grid_rowconfigure((1, 2, 3, 4, 5), weight=1, uniform="row")

        self._criar_visor()
        self._criar_botoes()
        self._vincular_teclado()

    def _criar_visor(self):
        self.visor = ctk.CTkEntry(
            self,
            font=("Segoe UI", 34, "bold"),
            justify="right",
            state="readonly",
            fg_color="#1a1d24",
            border_color="#2b303c",
            border_width=2,
        )
        self.visor.grid(row=0, column=0, columnspan=4, padx=14, pady=(18, 10), sticky="nsew")
        self._atualizar_visor("0")

    def _atualizar_visor(self, texto: str):
        self.visor.configure(state="normal")
        self.visor.delete(0, "end")
        self.visor.insert(0, texto if texto else "0")
        self.visor.configure(state="readonly")

    def _criar_botoes(self):
        botoes = [
            ("C", 1, 0, "#3a262a", "#523339", "#ff6b6b"),
            ("⌫", 1, 1, "#2b303c", "#3a404f", "#e6edf3"),
            ("%", 1, 2, "#2b303c", "#3a404f", "#e6edf3"),
            ("÷", 1, 3, "#1f538d", "#14375e", "#ffffff"),
            ("7", 2, 0, "#232732", "#2f3544", "#ffffff"),
            ("8", 2, 1, "#232732", "#2f3544", "#ffffff"),
            ("9", 2, 2, "#232732", "#2f3544", "#ffffff"),
            ("×", 2, 3, "#1f538d", "#14375e", "#ffffff"),
            ("4", 3, 0, "#232732", "#2f3544", "#ffffff"),
            ("5", 3, 1, "#232732", "#2f3544", "#ffffff"),
            ("6", 3, 2, "#232732", "#2f3544", "#ffffff"),
            ("-", 3, 3, "#1f538d", "#14375e", "#ffffff"),
            ("1", 4, 0, "#232732", "#2f3544", "#ffffff"),
            ("2", 4, 1, "#232732", "#2f3544", "#ffffff"),
            ("3", 4, 2, "#232732", "#2f3544", "#ffffff"),
            ("+", 4, 3, "#1f538d", "#14375e", "#ffffff"),
            ("+/-", 5, 0, "#232732", "#2f3544", "#e6edf3"),
            ("0", 5, 1, "#232732", "#2f3544", "#ffffff"),
            (".", 5, 2, "#232732", "#2f3544", "#ffffff"),
            ("=", 5, 3, "#2fa572", "#1e7e54", "#ffffff"),
        ]

        for texto, linha, coluna, bg, hover, fg in botoes:
            btn = ctk.CTkButton(
                self,
                text=texto,
                font=("Segoe UI", 20, "bold"),
                fg_color=bg,
                hover_color=hover,
                text_color=fg,
                corner_radius=12,
                command=lambda t=texto: self._ao_clicar(t),
            )
            btn.grid(row=linha, column=coluna, padx=5, pady=5, sticky="nsew")

    def _vincular_teclado(self):
        self.bind("<Key>", self._ao_pressionar_tecla)
        self.bind("<Return>", lambda _e: self._ao_clicar("="))
        self.bind("<KP_Enter>", lambda _e: self._ao_clicar("="))
        self.bind("<BackSpace>", lambda _e: self._ao_clicar("⌫"))
        self.bind("<Escape>", lambda _e: self._ao_clicar("C"))

    def _ao_pressionar_tecla(self, event):
        mapa = {"/": "÷", "*": "×", ",": ".", "%": "%", "+": "+", "-": "-"}
        if event.char in "0123456789":
            self._ao_clicar(event.char)
        elif event.char in mapa:
            self._ao_clicar(mapa[event.char])
        elif event.char == "=":
            self._ao_clicar("=")

    def _ao_clicar(self, tecla: str):
        if tecla == "C":
            self.expressao = ""
            self.resultado_mostrado = False
            self._atualizar_visor("0")
            return

        if tecla == "⌫":
            if self.resultado_mostrado:
                self.expressao = ""
                self.resultado_mostrado = False
            else:
                self.expressao = self.expressao[:-1]
            self._atualizar_visor(self.expressao)
            return

        if tecla == "+/-":
            if not self.expressao or self.expressao == "Erro":
                return
            if self.expressao.startswith("-"):
                self.expressao = self.expressao[1:]
            else:
                self.expressao = "-" + self.expressao
            self.resultado_mostrado = False
            self._atualizar_visor(self.expressao)
            return

        if tecla == "%":
            if not self.expressao or self.expressao == "Erro":
                return
            try:
                valor = self._avaliar_expressao(self.expressao) / 100
                self.expressao = self._formatar_numero(valor)
                self.resultado_mostrado = True
                self._atualizar_visor(self.expressao)
            except Exception:
                self.expressao = ""
                self._atualizar_visor("Erro")
            return

        if tecla == "=":
            if not self.expressao or self.expressao == "Erro":
                return
            try:
                resultado = self._avaliar_expressao(self.expressao)
                self.expressao = self._formatar_numero(resultado)
                self.resultado_mostrado = True
                self._atualizar_visor(self.expressao)
            except Exception:
                self.expressao = ""
                self.resultado_mostrado = False
                self._atualizar_visor("Erro")
            return

        operadores = {"+", "-", "×", "÷"}
        if self.resultado_mostrado:
            self.expressao = self.expressao if tecla in operadores else ""
            self.resultado_mostrado = False

        if tecla in operadores and self.expressao and self.expressao[-1] in operadores:
            if not (tecla == "-" and self.expressao[-1] != "-"):
                self.expressao = self.expressao[:-1]

        self.expressao += tecla
        self._atualizar_visor(self.expressao)

    @staticmethod
    def _avaliar_expressao(expr: str) -> float:
        expr_python = expr.replace("×", "*").replace("÷", "/")
        permitidos = set("0123456789+-*/.() ")
        if not set(expr_python).issubset(permitidos):
            raise ValueError("Caractere inválido")
        return eval(expr_python, {"__builtins__": None}, {})

    @staticmethod
    def _formatar_numero(valor: float) -> str:
        if isinstance(valor, float) and valor.is_integer():
            return str(int(valor))
        return f"{round(valor, 10):g}"