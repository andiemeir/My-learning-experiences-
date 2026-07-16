import tkinter as tk

import theme


class Inicio(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg=theme.COR_FUNDO)
        self.controller = controller

        cartao = tk.Frame(
            self,
            bg=theme.COR_CARTAO,
            highlightbackground=theme.COR_BORDA,
            highlightthickness=1,
            padx=70,
            pady=55,
        )
        cartao.place(relx=0.5, rely=0.5, anchor="center")

        tk.Label(
            cartao,
            text=theme.TITULO_APLICACAO,
            font=theme.FONTE_TITULO_PRINCIPAL,
            fg=theme.COR_TITULO,
            bg=theme.COR_CARTAO,
        ).pack(pady=(0, 10))

        tk.Label(
            cartao,
            text="Escolha uma opção para continuar",
            font=theme.FONTE_SUBTITULO,
            fg=theme.COR_TEXTO,
            bg=theme.COR_CARTAO,
        ).pack(pady=(0, 30))

        self._criar_botao(
            cartao,
            "Gestão de Clientes",
            theme.COR_AVISO,
            theme.COR_AVISO_ATIVA,
            lambda: controller.mostrar("clientes"),
        ).pack(pady=8)

        self._criar_botao(
            cartao,
            "Gestão de Destinos",
            theme.COR_PRIMARIA,
            theme.COR_PRIMARIA_ATIVA,
            lambda: controller.mostrar("destinos"),
        ).pack(pady=8)

        self._criar_botao(
            cartao,
            "Gestão de Reservas",
            theme.COR_SUCESSO,
            theme.COR_SUCESSO_ATIVA,
            lambda: controller.mostrar("reservas"),
        ).pack(pady=8)

    def _criar_botao(self, parent, texto, cor, cor_ativa, comando):
        return tk.Button(
            parent,
            text=texto,
            width=26,
            font=theme.FONTE_BOTAO,
            fg="white",
            bg=cor,
            activeforeground="white",
            activebackground=cor_ativa,
            relief="flat",
            bd=0,
            padx=12,
            pady=10,
            cursor="hand2",
            command=comando,
        )
