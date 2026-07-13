import json
import os
import re
import tkinter as tk
from datetime import datetime
from tkinter import messagebox, ttk

import theme


class Reservas(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg=theme.COR_FUNDO)
        self.controller = controller

        pasta_projeto = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        self.ficheiro_destinos = os.path.join(
            pasta_projeto, theme.FICHEIRO_DESTINOS
        )
        self.ficheiro_reservas = os.path.join(
            pasta_projeto, theme.FICHEIRO_RESERVAS
        )
        self.etapa_atual = 0

        titulo = tk.Label(
            self,
            text="Gestão de Reservas",
            font=theme.FONTE_TITULO,
            fg=theme.COR_TITULO,
            bg=theme.COR_FUNDO,
        )
        titulo.pack(pady=(15, 5))

        self.indicador = tk.Label(
            self,
            font=theme.FONTE_BOTAO,
            fg=theme.COR_TEXTO,
            bg=theme.COR_FUNDO,
        )
        self.indicador.pack(pady=(0, 8))

        self.conteudo = tk.Frame(self, bg=theme.COR_FUNDO)
        self.conteudo.pack(fill="both", expand=True)

        self.etapa_cliente = tk.Frame(self.conteudo, bg=theme.COR_FUNDO)
        self.etapa_viagem = tk.Frame(self.conteudo, bg=theme.COR_FUNDO)
        for etapa in (self.etapa_cliente, self.etapa_viagem):
            etapa.grid(row=0, column=0, sticky="nsew")

        self._criar_etapa_cliente()
        self._criar_etapa_viagem()

        tk.Label(
            self,
            text="Reservas registadas",
            font=theme.FONTE_BOTAO,
            fg=theme.COR_TITULO,
            bg=theme.COR_FUNDO,
        ).pack(pady=(8, 5))

        self.lista_reservas = tk.Listbox(
            self,
            width=86,
            height=6,
            font=theme.FONTE_LISTA,
            fg=theme.COR_TEXTO,
            bg=theme.COR_CARTAO,
            selectbackground=theme.COR_SELECAO,
            selectforeground="white",
            highlightbackground=theme.COR_BORDA,
            highlightthickness=1,
            relief="flat",
        )
        self.lista_reservas.pack(pady=(0, 5))

        navegacao = tk.Frame(self, bg=theme.COR_FUNDO)
        navegacao.pack(pady=(5, 15))

        self.botao_voltar = tk.Button(
            navegacao,
            text="← Voltar",
            width=15,
            font=theme.FONTE_BOTAO,
            fg="white",
            bg=theme.COR_SECUNDARIA,
            activeforeground="white",
            activebackground=theme.COR_SECUNDARIA_ATIVA,
            relief="flat",
            bd=0,
            pady=7,
            cursor="hand2",
            command=self.voltar,
        )
        self.botao_voltar.grid(row=0, column=0, padx=8)

        self.botao_avancar = tk.Button(
            navegacao,
            text="Avançar →",
            width=15,
            font=theme.FONTE_BOTAO,
            fg="white",
            bg=theme.COR_PRIMARIA,
            activeforeground="white",
            activebackground=theme.COR_PRIMARIA_ATIVA,
            relief="flat",
            bd=0,
            pady=7,
            cursor="hand2",
            command=self.avancar,
        )
        self.botao_avancar.grid(row=0, column=1, padx=8)

        self.atualizar_lista_reservas()
        self.mostrar_etapa(0)

    def _adicionar_campo(self, parent, linha, texto, atributo):
        tk.Label(
            parent,
            text=texto,
            font=theme.FONTE_NORMAL,
            fg=theme.COR_TEXTO,
            bg=theme.COR_CARTAO,
        ).grid(
            row=linha, column=0, padx=8, pady=6, sticky="e"
        )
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
        entrada.grid(
            row=linha, column=1, padx=8, pady=6, ipady=4, sticky="w"
        )
        setattr(self, atributo, entrada)

    def _criar_etapa_cliente(self):
        formulario = tk.Frame(
            self.etapa_cliente,
            bg=theme.COR_CARTAO,
            highlightbackground=theme.COR_BORDA,
            highlightthickness=1,
            padx=30,
            pady=20,
        )
        formulario.pack(pady=5)

        self._adicionar_campo(formulario, 0, "Nome", "entry_nome")
        self._adicionar_campo(formulario, 1, "Morada", "entry_morada")
        self._adicionar_campo(formulario, 2, "NIF", "entry_nif")
        self._adicionar_campo(formulario, 3, "E-mail", "entry_email")
        self._adicionar_campo(
            formulario, 4, "Telemóvel/Telefone", "entry_telefone"
        )

    def _criar_etapa_viagem(self):
        formulario = tk.Frame(
            self.etapa_viagem,
            bg=theme.COR_CARTAO,
            highlightbackground=theme.COR_BORDA,
            highlightthickness=1,
            padx=30,
            pady=20,
        )
        formulario.pack(pady=5)

        tk.Label(
            formulario,
            text="Destino",
            font=theme.FONTE_NORMAL,
            fg=theme.COR_TEXTO,
            bg=theme.COR_CARTAO,
        ).grid(
            row=0, column=0, padx=8, pady=6, sticky="e"
        )
        self.combo_destino = ttk.Combobox(
            formulario, width=35, state="readonly"
        )
        self.combo_destino.grid(row=0, column=1, padx=8, pady=6, sticky="w")

        self._adicionar_campo(
            formulario, 1, "Data da viagem", "entry_data_viagem"
        )
        tk.Label(
            formulario,
            text="Formato: DD/MM/AAAA",
            font=("Arial", 8),
            fg=theme.COR_TEXTO_CLARO,
            bg=theme.COR_CARTAO,
        ).grid(
            row=2, column=1, padx=8, sticky="w"
        )
        self._adicionar_campo(
            formulario, 3, "Número de pessoas", "entry_numero_pessoas"
        )

    def carregar_destinos(self):
        if not os.path.exists(self.ficheiro_destinos):
            return []

        try:
            with open(self.ficheiro_destinos, "r", encoding="utf-8") as ficheiro:
                return json.load(ficheiro)
        except (json.JSONDecodeError, OSError):
            return []

    def carregar_reservas(self):
        if not os.path.exists(self.ficheiro_reservas):
            return []

        try:
            with open(self.ficheiro_reservas, "r", encoding="utf-8") as ficheiro:
                reservas = json.load(ficheiro)
                return reservas if isinstance(reservas, list) else []
        except (json.JSONDecodeError, OSError):
            return []

    def atualizar_lista_reservas(self):
        self.lista_reservas.delete(0, tk.END)

        for reserva in self.carregar_reservas():
            pessoas = reserva.get("numero_pessoas", 0)
            total = reserva.get("preco_total", 0)
            texto = (
                f"{reserva.get('nome', '')} | "
                f"{reserva.get('destino', '')} - {reserva.get('pais', '')} | "
                f"{reserva.get('data_viagem', '')} | "
                f"{pessoas} pessoa(s) | {total:.2f} EUR"
            )
            self.lista_reservas.insert(tk.END, texto)

    def atualizar_destinos(self):
        self.destinos = self.carregar_destinos()
        self.combo_destino["values"] = [
            f"{item['destino']} - {item['pais']} - {item['preco']:.2f} EUR"
            for item in self.destinos
        ]
        if self.destinos and self.combo_destino.current() < 0:
            self.combo_destino.current(0)

    def mostrar_etapa(self, numero):
        self.etapa_atual = numero
        if numero == 0:
            self.indicador.config(text="1 de 2 — Dados do cliente")
            self.botao_avancar.config(
                text="Avançar →",
                bg=theme.COR_PRIMARIA,
                activebackground=theme.COR_PRIMARIA_ATIVA,
            )
            self.etapa_cliente.tkraise()
            self.entry_nome.focus_set()
        else:
            self.atualizar_destinos()
            self.indicador.config(text="2 de 2 — Dados da viagem")
            self.botao_avancar.config(
                text="Guardar reserva",
                bg=theme.COR_SUCESSO,
                activebackground=theme.COR_SUCESSO_ATIVA,
            )
            self.etapa_viagem.tkraise()
            self.combo_destino.focus_set()

    def validar_cliente(self):
        campos = {
            "Nome": self.entry_nome.get().strip(),
            "Morada": self.entry_morada.get().strip(),
            "NIF": self.entry_nif.get().strip(),
            "E-mail": self.entry_email.get().strip(),
            "Telemóvel/Telefone": self.entry_telefone.get().strip(),
        }

        em_falta = [nome for nome, valor in campos.items() if not valor]
        if em_falta:
            messagebox.showwarning(
                "Campos em falta", "Preencha: " + ", ".join(em_falta) + "."
            )
            return False

        if not self.entry_nif.get().strip().isdigit() or len(self.entry_nif.get().strip()) != 9:
            messagebox.showwarning("NIF inválido", "O NIF deve ter 9 algarismos.")
            return False

        email = self.entry_email.get().strip()
        if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email):
            messagebox.showwarning("E-mail inválido", "Introduza um e-mail válido.")
            return False

        telefone = re.sub(r"[\s()+-]", "", self.entry_telefone.get().strip())
        if not telefone.isdigit() or len(telefone) < 9:
            messagebox.showwarning(
                "Telefone inválido", "Introduza um número de telefone válido."
            )
            return False

        return True

    def validar_viagem(self):
        if self.combo_destino.current() < 0:
            messagebox.showwarning("Destino em falta", "Selecione um destino.")
            return False

        try:
            datetime.strptime(self.entry_data_viagem.get().strip(), "%d/%m/%Y")
        except ValueError:
            messagebox.showwarning(
                "Data inválida", "Introduza a data no formato DD/MM/AAAA."
            )
            return False

        try:
            pessoas = int(self.entry_numero_pessoas.get().strip())
            if pessoas <= 0:
                raise ValueError
        except ValueError:
            messagebox.showwarning(
                "Número inválido", "Introduza um número de pessoas superior a zero."
            )
            return False

        return True

    def voltar(self):
        if self.etapa_atual == 1:
            self.mostrar_etapa(0)
        else:
            self.controller.mostrar("inicio")

    def avancar(self):
        if self.etapa_atual == 0:
            if self.validar_cliente():
                self.mostrar_etapa(1)
        else:
            self.guardar_reserva()

    def guardar_reserva(self):
        if not self.validar_viagem():
            return

        destino = self.destinos[self.combo_destino.current()]
        pessoas = int(self.entry_numero_pessoas.get().strip())
        reserva = {
            "nome": self.entry_nome.get().strip(),
            "morada": self.entry_morada.get().strip(),
            "nif": self.entry_nif.get().strip(),
            "email": self.entry_email.get().strip(),
            "telefone": self.entry_telefone.get().strip(),
            "destino": destino["destino"],
            "pais": destino["pais"],
            "data_viagem": self.entry_data_viagem.get().strip(),
            "numero_pessoas": pessoas,
            "preco_total": destino["preco"] * pessoas,
        }

        reservas = []
        if os.path.exists(self.ficheiro_reservas):
            try:
                with open(self.ficheiro_reservas, "r", encoding="utf-8") as ficheiro:
                    reservas = json.load(ficheiro)
            except (json.JSONDecodeError, OSError):
                reservas = []

        reservas.append(reserva)
        try:
            with open(self.ficheiro_reservas, "w", encoding="utf-8") as ficheiro:
                json.dump(reservas, ficheiro, indent=4, ensure_ascii=False)
        except OSError as erro:
            messagebox.showerror("Erro", f"Não foi possível guardar a reserva:\n{erro}")
            return

        self.atualizar_lista_reservas()
        messagebox.showinfo(
            "Reserva guardada",
            f"Reserva guardada com sucesso.\nTotal: {reserva['preco_total']:.2f} EUR",
        )
        self.limpar_formulario()
        self.mostrar_etapa(0)

    def limpar_formulario(self):
        for entrada in (
            self.entry_nome,
            self.entry_morada,
            self.entry_nif,
            self.entry_email,
            self.entry_telefone,
            self.entry_data_viagem,
            self.entry_numero_pessoas,
        ):
            entrada.delete(0, tk.END)
        self.combo_destino.set("")
