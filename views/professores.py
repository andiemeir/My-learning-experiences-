import json
import tkinter as tk
from pathlib import Path


class Professores(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)

        tk.Label(
            self,
            text="Gestao de Professores",
            font=("Arial", 20, "bold")
        ).pack(pady=30)

        caminho = Path(__file__).resolve().parent.parent / "professores.json"

        with open(caminho, "r", encoding="utf-8") as ficheiro:
            professores = json.load(ficheiro)

        for professor in professores:
            texto = f"Nome: {professor['nome']} | Disciplina: {professor['disciplina']}"
            tk.Label(self, text=texto).pack(pady=3)

        tk.Button(
            self,
            text="Voltar",
            width=20,
            command=lambda: controller.mostrar("inicio")
        ).pack(pady=20)

