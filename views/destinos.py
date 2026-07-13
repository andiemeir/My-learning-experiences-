import json
import os
import tkinter as tk
from tkinter import messagebox

import theme


class Destinos(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg=theme.COR_FUNDO)
        self.controller = controller
        pasta_projeto = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        self.ficheiro = os.path.join(pasta_projeto, theme.FICHEIRO_DESTINOS)

        tk.Label(
            self,
            text="Gestão de Destinos",
            font=theme.FONTE_TITULO,
            fg=theme.COR_TITULO,
            bg=theme.COR_FUNDO,
        ).pack(pady=(25, 15))

        cartao = tk.Frame(
            self,
            bg=theme.COR_CARTAO,
            highlightbackground=theme.COR_BORDA,
            highlightthickness=1,
            padx=25,
            pady=18,
        )
        cartao.pack()

        self.entry_destino = self._adicionar_campo(cartao, 0, "Destino")
        self.entry_pais = self._adicionar_campo(cartao, 1, "País")
        self.entry_preco = self._adicionar_campo(cartao, 2, "Preço (EUR)")

        botoes = tk.Frame(cartao, bg=theme.COR_CARTAO)
        botoes.grid(row=3, column=0, columnspan=2, pady=(15, 0))

        self._criar_botao(
            botoes,
            "Guardar",
            theme.COR_SUCESSO,
            theme.COR_SUCESSO_ATIVA,
            self.guardar_destino,
        ).grid(row=0, column=0, padx=5)

        self._criar_botao(
            botoes,
            "Voltar ao início",
            theme.COR_SECUNDARIA,
            theme.COR_SECUNDARIA_ATIVA,
            lambda: controller.mostrar("inicio"),
        ).grid(row=0, column=1, padx=5)

        tk.Label(
            self,
            text="Destinos registados",
            font=theme.FONTE_BOTAO,
            fg=theme.COR_TITULO,
            bg=theme.COR_FUNDO,
        ).pack(pady=(20, 8))

        self.lista_destinos = tk.Listbox(
            self,
            width=72,
            height=10,
            font=theme.FONTE_LISTA,
            fg=theme.COR_TEXTO,
            bg=theme.COR_CARTAO,
            selectbackground=theme.COR_SELECAO,
            selectforeground="white",
            highlightbackground=theme.COR_BORDA,
            highlightthickness=1,
            relief="flat",
        )
        self.lista_destinos.pack(pady=(0, 20))

        self.atualizar_lista()

    def _adicionar_campo(self, parent, linha, texto):
        tk.Label(
            parent,
            text=texto,
            font=theme.FONTE_NORMAL,
            fg=theme.COR_TEXTO,
            bg=theme.COR_CARTAO,
        ).grid(row=linha, column=0, padx=8, pady=6, sticky="e")
        entrada = tk.Entry(
            parent,
            width=38,
            font=theme.FONTE_NORMAL,
            fg=theme.COR_TEXTO,
            bg="white",
            highlightbackground=theme.COR_BORDA,
            highlightcolor=theme.COR_PRIMARIA,
            highlightthickness=1,
            relief="flat",
        )
        entrada.grid(row=linha, column=1, padx=8, pady=6, ipady=4)
        return entrada

    def _criar_botao(self, parent, texto, cor, cor_ativa, comando):
        return tk.Button(
            parent,
            text=texto,
            width=16,
            font=theme.FONTE_BOTAO,
            fg="white",
            bg=cor,
            activeforeground="white",
            activebackground=cor_ativa,
            relief="flat",
            bd=0,
            pady=7,
            cursor="hand2",
            command=comando,
        )

    def carregar_destinos(self):
        if not os.path.exists(self.ficheiro):
            return []

        try:
            with open(self.ficheiro, "r", encoding="utf-8") as ficheiro_json:
                return json.load(ficheiro_json)
        except (json.JSONDecodeError, FileNotFoundError):
            return []

    def guardar_destinos(self, destinos):
        with open(self.ficheiro, "w", encoding="utf-8") as ficheiro_json:
            json.dump(destinos, ficheiro_json, indent=4, ensure_ascii=False)

    def guardar_destino(self):
        destino = self.entry_destino.get().strip()
        pais = self.entry_pais.get().strip()
        preco = self.entry_preco.get().strip()

        if not destino or not pais or not preco:
            messagebox.showwarning("Campos em falta", "Preencha todos os campos.")
            return

        try:
            preco_numero = float(preco.replace(",", "."))
        except ValueError:
            messagebox.showwarning("Preço inválido", "Introduza um preço válido.")
            return

        novo_destino = {
            "destino": destino,
            "pais": pais,
            "preco": preco_numero,
        }

        destinos = self.carregar_destinos()
        destinos.append(novo_destino)
        self.guardar_destinos(destinos)
        self.atualizar_lista()
        self.limpar_campos()

    def atualizar_lista(self):
        self.lista_destinos.delete(0, tk.END)

        for destino in self.carregar_destinos():
            texto = (
                f"{destino['destino']} - {destino['pais']} - "
                f"{destino['preco']:.2f} EUR"
            )
            self.lista_destinos.insert(tk.END, texto)

    def limpar_campos(self):
        self.entry_destino.delete(0, tk.END)
        self.entry_pais.delete(0, tk.END)
        self.entry_preco.delete(0, tk.END)
