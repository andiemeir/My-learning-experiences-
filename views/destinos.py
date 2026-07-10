import json
import os
import tkinter as tk
from tkinter import messagebox


class Destinos(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        pasta_projeto = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        self.ficheiro = os.path.join(pasta_projeto, "destinos.json")

        titulo = tk.Label(self, text="Gestao de Destinos", font=("Arial", 18, "bold"))
        titulo.pack(pady=15)

        formulario = tk.Frame(self)
        formulario.pack(pady=10)

        tk.Label(formulario, text="Destino").grid(row=0, column=0, padx=5, pady=5, sticky="e")
        self.entry_destino = tk.Entry(formulario, width=35)
        self.entry_destino.grid(row=0, column=1, padx=5, pady=5)

        tk.Label(formulario, text="Pais").grid(row=1, column=0, padx=5, pady=5, sticky="e")
        self.entry_pais = tk.Entry(formulario, width=35)
        self.entry_pais.grid(row=1, column=1, padx=5, pady=5)

        tk.Label(formulario, text="Preco (EUR)").grid(row=2, column=0, padx=5, pady=5, sticky="e")
        self.entry_preco = tk.Entry(formulario, width=35)
        self.entry_preco.grid(row=2, column=1, padx=5, pady=5)

        botoes = tk.Frame(self)
        botoes.pack(pady=10)

        tk.Button(botoes, text="Guardar", width=15, command=self.guardar_destino).grid(
            row=0, column=0, padx=5
        )
        tk.Button(
            botoes,
            text="Voltar",
            width=15,
            command=lambda: controller.mostrar("inicio"),
        ).grid(row=0, column=1, padx=5)

        self.lista_destinos = tk.Listbox(self, width=65, height=10)
        self.lista_destinos.pack(pady=15)

        self.atualizar_lista()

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
            messagebox.showwarning("Preco invalido", "Introduza um preco valido.")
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
