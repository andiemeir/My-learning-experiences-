import json
import os
import re
import tkinter as tk
from tkinter import messagebox

import theme


class Clientes(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg=theme.COR_FUNDO)
        self.controller = controller

        pasta_projeto = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        self.ficheiro_clientes = os.path.join(
            pasta_projeto, theme.FICHEIRO_CLIENTES
        )

        tk.Label(
            self,
            text="Gestão de Clientes",
            font=theme.FONTE_TITULO,
            fg=theme.COR_TITULO,
            bg=theme.COR_FUNDO,
        ).pack(pady=(18, 12))

        formulario = tk.Frame(
            self,
            bg=theme.COR_CARTAO,
            highlightbackground=theme.COR_BORDA,
            highlightthickness=1,
            padx=42,
            pady=22,
        )
        formulario.pack(pady=(0, 14))

        self._adicionar_campo(formulario, 0, "Nome", "entry_nome")
        self._adicionar_campo(formulario, 1, "Morada", "entry_morada")
        self._adicionar_campo(formulario, 2, "Email", "entry_email")
        self._adicionar_campo(formulario, 3, "Telefone", "entry_telefone")
        self._adicionar_campo(formulario, 4, "NIF", "entry_nif")

        botoes = tk.Frame(formulario, bg=theme.COR_CARTAO)
        botoes.grid(row=5, column=0, columnspan=2, pady=(14, 0))

        self._criar_botao(
            botoes,
            "Guardar",
            theme.COR_SUCESSO,
            theme.COR_SUCESSO_ATIVA,
            self.guardar_cliente,
        ).grid(row=0, column=0, padx=6)

        self._criar_botao(
            botoes,
            "Limpar",
            theme.COR_SECUNDARIA,
            theme.COR_SECUNDARIA_ATIVA,
            self.limpar_campos,
        ).grid(row=0, column=1, padx=6)

        tk.Label(
            self,
            text="Clientes registados",
            font=theme.FONTE_BOTAO,
            fg=theme.COR_TITULO,
            bg=theme.COR_FUNDO,
        ).pack(pady=(6, 6))

        self.lista_clientes = tk.Listbox(
            self,
            width=86,
            height=8,
            font=theme.FONTE_LISTA,
            fg=theme.COR_TEXTO,
            bg=theme.COR_CARTAO,
            selectbackground=theme.COR_SELECAO,
            selectforeground="white",
            highlightbackground=theme.COR_BORDA,
            highlightthickness=1,
            relief="flat",
        )
        self.lista_clientes.pack(pady=(0, 12))

        self._criar_botao(
            self,
            "Voltar ao início",
            theme.COR_SECUNDARIA,
            theme.COR_SECUNDARIA_ATIVA,
            lambda: controller.mostrar("inicio"),
        ).pack()

        self.atualizar_lista()

    def _adicionar_campo(self, parent, linha, texto, atributo):
        tk.Label(
            parent,
            text=texto,
            font=theme.FONTE_NORMAL,
            fg=theme.COR_TEXTO,
            bg=theme.COR_CARTAO,
        ).grid(row=linha, column=0, padx=8, pady=6, sticky="e")

        entrada = tk.Entry(
            parent,
            width=42,
            font=theme.FONTE_NORMAL,
            fg=theme.COR_TEXTO,
            bg="white",
            highlightbackground=theme.COR_BORDA,
            highlightcolor=theme.COR_PRIMARIA,
            highlightthickness=1,
            relief="flat",
        )
        entrada.grid(row=linha, column=1, padx=8, pady=6, ipady=4, sticky="w")
        setattr(self, atributo, entrada)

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

    def carregar_clientes(self):
        if not os.path.exists(self.ficheiro_clientes):
            return []

        try:
            with open(self.ficheiro_clientes, "r", encoding="utf-8") as ficheiro:
                clientes = json.load(ficheiro)
                return clientes if isinstance(clientes, list) else []
        except (json.JSONDecodeError, OSError):
            return []

    def guardar_clientes(self, clientes):
        with open(self.ficheiro_clientes, "w", encoding="utf-8") as ficheiro:
            json.dump(clientes, ficheiro, indent=4, ensure_ascii=False)

    def validar_cliente(self):
        campos = {
            "Nome": self.entry_nome.get().strip(),
            "Morada": self.entry_morada.get().strip(),
            "Email": self.entry_email.get().strip(),
            "Telefone": self.entry_telefone.get().strip(),
            "NIF": self.entry_nif.get().strip(),
        }

        em_falta = [nome for nome, valor in campos.items() if not valor]
        if em_falta:
            messagebox.showwarning(
                "Campos em falta", "Preencha: " + ", ".join(em_falta) + "."
            )
            return False

        if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", campos["Email"]):
            messagebox.showwarning("Email inválido", "Introduza um email válido.")
            return False

        telefone = re.sub(r"[\s()+-]", "", campos["Telefone"])
        if not telefone.isdigit() or len(telefone) < 9:
            messagebox.showwarning(
                "Telefone inválido", "Introduza um telefone válido."
            )
            return False

        if not campos["NIF"].isdigit() or len(campos["NIF"]) != 9:
            messagebox.showwarning("NIF inválido", "O NIF deve ter 9 algarismos.")
            return False

        return True

    def guardar_cliente(self):
        if not self.validar_cliente():
            return

        cliente = {
            "nome": self.entry_nome.get().strip(),
            "morada": self.entry_morada.get().strip(),
            "email": self.entry_email.get().strip(),
            "telefone": self.entry_telefone.get().strip(),
            "nif": self.entry_nif.get().strip(),
        }

        clientes = self.carregar_clientes()
        clientes.append(cliente)

        try:
            self.guardar_clientes(clientes)
        except OSError as erro:
            messagebox.showerror("Erro", f"Não foi possível guardar o cliente:\n{erro}")
            return

        self.atualizar_lista()
        self.limpar_campos()
        messagebox.showinfo("Cliente guardado", "Cliente guardado com sucesso.")

    def atualizar_lista(self):
        self.lista_clientes.delete(0, tk.END)

        for cliente in self.carregar_clientes():
            texto = (
                f"{cliente.get('nome', '')} | "
                f"{cliente.get('morada', '')} | "
                f"{cliente.get('email', '')} | "
                f"{cliente.get('telefone', '')} | "
                f"{cliente.get('nif', '')}"
            )
            self.lista_clientes.insert(tk.END, texto)

    def limpar_campos(self):
        self.entry_nome.delete(0, tk.END)
        self.entry_morada.delete(0, tk.END)
        self.entry_email.delete(0, tk.END)
        self.entry_telefone.delete(0, tk.END)
        self.entry_nif.delete(0, tk.END)
