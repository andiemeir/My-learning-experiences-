import tkinter as tk
from tkinter import messagebox
import mysql.connector

# -------------------------
# Ligação à Base de Dados
# -------------------------

ligacao = mysql.connector.connect(
    host="localhost",
    user="app",
    password="app",
    database="catalogo"
)

cursor = ligacao.cursor()

# -------------------------
# Função para guardar
# -------------------------


def guardar():
    titulo = entry_titulo.get()
    plataforma = entry_plataforma.get()

    if titulo == "" or plataforma == "":
        messagebox.showwarning(
            "Aviso",
            "Preencha todos os campos."
        )
        return

    sql = """
        INSERT INTO jogos
        (titulo, plataforma)
        VALUES (%s, %s)
    """

    valores = (
        titulo,
        plataforma
    )

    cursor.execute(sql, valores)
    ligacao.commit()

    messagebox.showinfo(
        "Sucesso",
        "Jogo guardado."
    )

    entry_titulo.delete(0, tk.END)
    entry_plataforma.delete(0, tk.END)


# -------------------------
# Listar jogos
# -------------------------


def listar():
    lista.delete(0, tk.END)

    cursor.execute("""
        SELECT titulo, plataforma
        FROM jogos
        ORDER BY titulo
    """)

    jogos = cursor.fetchall()

    for jogo in jogos:
        lista.insert(
            tk.END,
            f"Título: {jogo[0]} - Plataforma: {jogo[1]}"
        )


# -------------------------
# Interface
# -------------------------

janela = tk.Tk()
janela.title("Catálogo de Jogos")

tk.Label(
    janela,
    text="Título"
).grid(row=0, column=0, padx=10, pady=10)

entry_titulo = tk.Entry(janela)
entry_titulo.grid(row=0, column=1)

tk.Label(
    janela,
    text="Plataforma"
).grid(row=1, column=0, padx=10, pady=10)

entry_plataforma = tk.Entry(janela)
entry_plataforma.grid(row=1, column=1)

tk.Button(
    janela,
    text="Guardar",
    command=guardar
).grid(
    row=2,
    column=0,
    pady=10
)

tk.Button(
    janela,
    text="Listar",
    command=listar
).grid(
    row=2,
    column=1,
    pady=10
)

lista = tk.Listbox(
    janela,
    width=50,
    height=10
)

lista.grid(
    row=3,
    column=0,
    columnspan=2,
    padx=10,
    pady=10
)

janela.mainloop()
