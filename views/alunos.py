import json
import tkinter as tk
from pathlib import Path


class Alunos(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)

        tk.Label(
            self,
            text="Gestao de Alunos",
            font=("Arial", 20, "bold")
        ).pack(pady=30)

        caminho = Path(__file__).resolve().parent.parent / "alunos.json"

        with open(caminho, "r", encoding="utf-8") as ficheiro:
            alunos = json.load(ficheiro)

        for aluno in alunos:
            texto = f"Nome: {aluno['nome']} | Idade: {aluno['idade']}"
            tk.Label(self, text=texto).pack(pady=3)

        tk.Button(
            self,
            text="Voltar",
            width=20,
            command=lambda: controller.mostrar("inicio")
        ).pack(pady=20)

