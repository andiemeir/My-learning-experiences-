import tkinter as tk

from views.inicio import Inicio
from views.alunos import Alunos
from views.professores import Professores


class App(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("Gestao Escolar")
        self.geometry("550x450")

        container = tk.Frame(self)
        container.pack(fill="both", expand=True)

        self.frames = {}

        paginas = {
            "inicio": Inicio,
            "alunos": Alunos,
            "professores": Professores
        }

        for nome, Pagina in paginas.items():
            frame = Pagina(container, self)
            self.frames[nome] = frame
            frame.grid(row=0, column=0, sticky="nsew")

        self.mostrar("inicio")

    def mostrar(self, nome):
        self.frames[nome].tkraise()


app = App()
app.mainloop()

