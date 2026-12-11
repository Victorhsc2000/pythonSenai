import tkinter as tk
from tkinter import ttk, messagebox

# Cores do tema escuro
COR_FUNDO = "#121417"
COR_CARD = "#1b1f24"
COR_BORDA = "#2d333b"
COR_TEXTO = "#e6edf3"
COR_TEXTO_SEC = "#9da7b3"
COR_INPUT = "#0d1117"
COR_DESTAQUE = "#2f81f7"
COR_DESTAQUE_HOVER = "#1f6feb"
COR_BOTAO_SEC = "#262c36"
COR_BOTAO_SEC_HOVER = "#323a46"
COR_RESULT_BG = "#13233a"
COR_RESULT_BORDA = "#2f81f7"
COR_RESULT_TEXT = "#9ecbff"

# Dados de destino e distância (km)
AEROPORTOS = {
    1: ("CONGONHAS/SP", 102),
    2: ("GUARULHOS/SP", 112),
    3: ("CAMPO DE MARTE/SP", 98),
    4: ("PINTO MARTINS/CE", 2922),
    5: ("EDUARDO GOMES/AM", 6294),
}

# Tipos de embalagem e fatores de cálculo
EMBALAGENS = {
    1: ("Caixa de Papelão", 0.015),
    2: ("Caixa Container", 0.026),
}

FATOR_CUBAGEM = 166.67


class AplicativoFreteEscuro:
    def __init__(self, master=None):
        self._propria_janela = master is None
        self.root = tk.Tk() if self._propria_janela else tk.Toplevel(master)

        self.root.title("Cotação de Frete — Tema Escuro")
        self.root.geometry("680x620")
        self.root.resizable(False, False)
        self.root.configure(bg=COR_FUNDO)

        if not self._propria_janela:
            self.root.lift()
            self.root.focus()

        self.var_aeroporto = tk.IntVar(master=self.root, value=1)
        self.var_embalagem = tk.IntVar(master=self.root, value=1)

        self._configurar_estilo()
        self._construir_interface()

    def fechar_janela(self):
        if self._propria_janela:
            self.root.quit()
        self.root.destroy()

    def _configurar_estilo(self):
        style = ttk.Style(self.root)
        style.theme_use("clam")

        style.configure("TFrame", background=COR_FUNDO)
        style.configure(
            "TLabelframe",
            background=COR_CARD,
            bordercolor=COR_BORDA,
            lightcolor=COR_BORDA,
            darkcolor=COR_BORDA,
            relief="solid",
            borderwidth=1,
        )
        style.configure(
            "TLabelframe.Label",
            background=COR_CARD,
            foreground=COR_TEXTO,
            font=("Segoe UI", 10, "bold"),
        )
        style.configure(
            "TLabel",
            background=COR_CARD,
            foreground=COR_TEXTO,
            font=("Segoe UI", 10),
        )
        style.configure(
            "Titulo.TLabel",
            background=COR_FUNDO,
            foreground=COR_TEXTO,
            font=("Segoe UI", 18, "bold"),
        )
        style.configure(
            "Subtitulo.TLabel",
            background=COR_FUNDO,
            foreground=COR_TEXTO_SEC,
            font=("Segoe UI", 10),
        )
        style.configure(
            "TRadiobutton",
            background=COR_CARD,
            foreground=COR_TEXTO,
            font=("Segoe UI", 10),
        )
        style.map(
            "TRadiobutton",
            background=[("active", COR_CARD)],
            foreground=[("active", "#ffffff")],
        )
        style.configure(
            "TEntry",
            fieldbackground=COR_INPUT,
            background=COR_INPUT,
            foreground=COR_TEXTO,
            insertcolor=COR_TEXTO,
            bordercolor=COR_BORDA,
            lightcolor=COR_BORDA,
            darkcolor=COR_BORDA,
            padding=4,
        )
        style.map(
            "TEntry",
            bordercolor=[("focus", COR_DESTAQUE)],
            lightcolor=[("focus", COR_DESTAQUE)],
            darkcolor=[("focus", COR_DESTAQUE)],
        )
        style.configure(
            "Calcular.TButton",
            background=COR_DESTAQUE,
            foreground="#ffffff",
            bordercolor=COR_DESTAQUE,
            font=("Segoe UI", 10, "bold"),
            padding=8,
        )
        style.map(
            "Calcular.TButton",
            background=[("active", COR_DESTAQUE_HOVER), ("pressed", COR_DESTAQUE_HOVER)],
        )
        style.configure(
            "Secundario.TButton",
            background=COR_BOTAO_SEC,
            foreground=COR_TEXTO,
            bordercolor=COR_BORDA,
            font=("Segoe UI", 10),
            padding=8,
        )
        style.map(
            "Secundario.TButton",
            background=[("active", COR_BOTAO_SEC_HOVER), ("pressed", COR_BOTAO_SEC_HOVER)],
        )

    def _construir_interface(self):
        main_frame = ttk.Frame(self.root, padding=16)
        main_frame.pack(fill="both", expand=True)

        # Cabeçalho
        ttk.Label(main_frame, text="COTAÇÃO DE FRETE", style="Titulo.TLabel").pack(anchor="w")
        ttk.Label(
            main_frame,
            text="Preencha o destino, a embalagem, as dimensões (m) e o peso (kg).",
            style="Subtitulo.TLabel",
        ).pack(anchor="w", pady=(0, 10))

        # 1. Seleção de Aeroporto
        frame_destino = ttk.Labelframe(main_frame, text=" 1. Selecione o Aeroporto de Destino ", padding=10)
        frame_destino.pack(fill="x", pady=(0, 8))

        for cod, (nome, dist) in AEROPORTOS.items():
            rb = ttk.Radiobutton(
                frame_destino,
                text=f"{nome}  ({dist} km)",
                variable=self.var_aeroporto,
                value=cod,
            )
            rb.grid(row=(cod - 1) // 2, column=(cod - 1) % 2, sticky="w", padx=12, pady=3)

        # 2. Tipo de Embalagem
        frame_emb = ttk.Labelframe(main_frame, text=" 2. Tipo de Embalagem ", padding=10)
        frame_emb.pack(fill="x", pady=(0, 8))

        for idx, (cod, (nome, fator)) in enumerate(EMBALAGENS.items()):
            rb = ttk.Radiobutton(
                frame_emb,
                text=f"{nome}  (Fator: {fator})",
                variable=self.var_embalagem,
                value=cod,
            )
            rb.grid(row=0, column=idx, sticky="w", padx=12, pady=3)

        # 3. Dimensões e Peso
        frame_dims = ttk.Labelframe(main_frame, text=" 3. Dimensões e Peso ", padding=10)
        frame_dims.pack(fill="x", pady=(0, 8))

        campos = [
            ("Altura (m):", "entry_altura"),
            ("Largura (m):", "entry_largura"),
            ("Profundidade (m):", "entry_profundidade"),
            ("Peso real (kg):", "entry_peso"),
        ]

        self.entradas = {}
        for i, (rotulo, chave) in enumerate(campos):
            linha = i // 2
            coluna = (i % 2) * 2
            ttk.Label(frame_dims, text=rotulo).grid(row=linha, column=coluna, sticky="e", padx=(8, 6), pady=5)
            entry = ttk.Entry(frame_dims, width=16, font=("Segoe UI", 10))
            entry.grid(row=linha, column=coluna + 1, sticky="w", padx=(0, 20), pady=5)
            self.entradas[chave] = entry

        # Botões de ação
        frame_botoes = ttk.Frame(main_frame)
        frame_botoes.pack(fill="x", pady=(2, 10))

        ttk.Button(
            frame_botoes,
            text="Calcular Frete",
            style="Calcular.TButton",
            command=self.calcular_frete,
        ).pack(side="left", padx=(0, 8))

        ttk.Button(
            frame_botoes,
            text="Limpar Campos",
            style="Secundario.TButton",
            command=self.limpar_campos,
        ).pack(side="left")

        ttk.Button(
            frame_botoes,
            text="Fechar" if not self._propria_janela else "Sair",
            style="Secundario.TButton",
            command=self.fechar_janela,
        ).pack(side="right")

        # 4. Campo ampliado de amostragem do cálculo
        frame_res = tk.Frame(
            main_frame,
            bg=COR_RESULT_BG,
            highlightbackground=COR_RESULT_BORDA,
            highlightthickness=1,
            padx=16,
            pady=14,
            height=135,
        )
        frame_res.pack(fill="x", expand=True)
        frame_res.pack_propagate(False)

        tk.Label(
            frame_res,
            text="RESUMO DO CÁLCULO",
            bg=COR_RESULT_BG,
            fg=COR_TEXTO_SEC,
            font=("Segoe UI", 9, "bold"),
        ).pack(anchor="w")

        self.lbl_detalhes = tk.Label(
            frame_res,
            text="Aguardando preenchimento dos dados para exibir o detalhamento do frete.",
            bg=COR_RESULT_BG,
            fg=COR_RESULT_TEXT,
            font=("Segoe UI", 10),
            justify="left",
            wraplength=610,
        )
        self.lbl_detalhes.pack(anchor="w", pady=(6, 8))

        self.lbl_valor = tk.Label(
            frame_res,
            text="Valor do Frete: R$ 0,00",
            bg=COR_RESULT_BG,
            fg="#ffffff",
            font=("Segoe UI", 16, "bold"),
        )
        self.lbl_valor.pack(anchor="w", side="bottom")

    def _ler_numero_positivo(self, entry: ttk.Entry, nome_campo: str) -> float:
        texto = entry.get().strip().replace(",", ".")
        if not texto:
            raise ValueError(f"Preencha o campo '{nome_campo}'.")
        try:
            valor = float(texto)
        except ValueError:
            raise ValueError(f"O valor em '{nome_campo}' deve ser um número válido.")
        if valor <= 0:
            raise ValueError(f"O valor em '{nome_campo}' deve ser maior que zero.")
        return valor

    def calcular_frete(self):
        try:
            y = self._ler_numero_positivo(self.entradas["entry_altura"], "Altura")
            x = self._ler_numero_positivo(self.entradas["entry_largura"], "Largura")
            z = self._ler_numero_positivo(self.entradas["entry_profundidade"], "Profundidade")
            w = self._ler_numero_positivo(self.entradas["entry_peso"], "Peso real")
        except ValueError as erro:
            messagebox.showwarning("Entrada inválida", str(erro), parent=self.root)
            return

        cod_aero = self.var_aeroporto.get()
        cod_emb = self.var_embalagem.get()

        aeroporto, distancia = AEROPORTOS[cod_aero]
        embalagem, fator = EMBALAGENS[cod_emb]

        cubagem = y * x * z * FATOR_CUBAGEM
        peso_considerado = max(cubagem, w)
        valor_frete = round(peso_considerado * distancia * fator, 2)

        criterio_peso = "Peso cubado" if cubagem >= w else "Peso real"
        valor_formatado = f"R$ {valor_frete:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")

        self.lbl_detalhes.config(
            text=(
                f"Destino: {aeroporto} ({distancia} km)  •  Embalagem: {embalagem} (Fator: {fator})\n"
                f"Cubagem: {cubagem:.2f} kg  •  Peso real: {w:.2f} kg  •  "
                f"Peso aplicado: {peso_considerado:.2f} kg ({criterio_peso})"
            )
        )
        self.lbl_valor.config(text=f"Valor do Frete: {valor_formatado}")

    def limpar_campos(self):
        for entry in self.entradas.values():
            entry.delete(0, tk.END)
        self.var_aeroporto.set(1)
        self.var_embalagem.set(1)
        self.lbl_detalhes.config(text="Aguardando preenchimento dos dados para exibir o detalhamento do frete.")
        self.lbl_valor.config(text="Valor do Frete: R$ 0,00")
        self.entradas["entry_altura"].focus()


if __name__ == "__main__":
    app = AplicativoFreteEscuro()
    app.root.mainloop()