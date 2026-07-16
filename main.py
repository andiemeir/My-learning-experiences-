import tkinter as tk

import theme
from views.clientes import Clientes
from views.destinos import Destinos
from views.inicio import Inicio
from views.reservas import Reservas


class App(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title(theme.TITULO_APLICACAO)
        self.geometry(f"{theme.LARGURA_JANELA}x{theme.ALTURA_JANELA}")
        self.resizable(False, False)
        self.configure(bg=theme.COR_FUNDO)
        self.lift()
        self.attributes("-topmost", True)
        self.after(500, lambda: self.attributes("-topmost", False))
        self.focus_force()

        container = tk.Frame(self, bg=theme.COR_FUNDO)
        container.pack(fill="both", expand=True)
        container.grid_rowconfigure(0, weight=1)
        container.grid_columnconfigure(0, weight=1)

        self.frames = {}

        paginas = {
            "inicio": Inicio,
            "clientes": Clientes,
            "destinos": Destinos,
            "reservas": Reservas,
        }

        for nome, Pagina in paginas.items():
            frame = Pagina(container, self)
            self.frames[nome] = frame
            frame.grid(row=0, column=0, sticky="nsew")

        self.mostrar("inicio")

    def mostrar(self, nome):
        self.frames[nome].tkraise()


if __name__ == "__main__":
    app = App()
    app.mainloop()
