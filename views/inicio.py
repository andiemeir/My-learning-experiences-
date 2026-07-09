import tkinter as tk


class Inicio(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)

        tk.Label(
            self,
            text="Gestao Escolar",
            font=("Arial", 20, "bold")
        ).pack(pady=40)

        tk.Button(
            self,
            text="Gestao de Alunos",
            width=25,
            command=lambda: controller.mostrar("alunos")
        ).pack(pady=10)

        tk.Button(
            self,
            text="Gestao de Professores",
            width=25,
            command=lambda: controller.mostrar("professores")
        ).pack(pady=10)

