import tkinter as tk


class Reservas(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller

        titulo = tk.Label(self, text="Reservas", font=("Arial", 18, "bold"))
        titulo.pack(pady=60)

        mensagem = tk.Label(
            self,
            text="A gestao de reservas sera desenvolvida futuramente.",
            font=("Arial", 12),
        )
        mensagem.pack(pady=20)

        botao_voltar = tk.Button(
            self,
            text="Voltar",
            width=15,
            command=lambda: controller.mostrar("inicio"),
        )
        botao_voltar.pack(pady=20)
