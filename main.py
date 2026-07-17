import tkinter as tk
from tkinter import messagebox, ttk

from database import preparar_base_dados
from familia_repository import (
    atualizar_familia as repo_atualizar_familia,
    eliminar_familia as repo_eliminar_familia,
    inserir_familia as repo_inserir_familia,
    listar_familias,
)
from jogo_repository import (
    atualizar_jogo as repo_atualizar_jogo,
    eliminar_jogo as repo_eliminar_jogo,
    inserir_jogo as repo_inserir_jogo,
    listar_jogos,
)


class CatalogoJogos:
    def __init__(self, janela):
        self.janela = janela
        self.jogo_id = None
        self.familia_id = None
        self.familias = []

        janela.title("Catálogo de Jogos")
        janela.geometry("850x590")
        janela.minsize(750, 520)
        janela.configure(bg="#eef2f7")

        self._configurar_estilo()
        self._criar_cabecalho()

        self.separadores = ttk.Notebook(janela)
        self.separadores.pack(fill="both", expand=True, padx=20, pady=(0, 20))

        self.pagina_jogos = ttk.Frame(self.separadores, padding=16)
        self.pagina_familias = ttk.Frame(self.separadores, padding=16)
        self.separadores.add(self.pagina_jogos, text="  Jogos  ")
        self.separadores.add(self.pagina_familias, text="  Famílias  ")

        self._criar_jogos()
        self._criar_familias()
        self.atualizar_tudo()

    def _configurar_estilo(self):
        estilo = ttk.Style()
        if "vista" in estilo.theme_names():
            estilo.theme_use("vista")
        estilo.configure("Cabecalho.TLabel", font=("Segoe UI", 22, "bold"), background="#eef2f7", foreground="#17324d")
        estilo.configure("Apoio.TLabel", font=("Segoe UI", 10), background="#eef2f7", foreground="#607080")
        estilo.configure("Treeview", rowheight=29, font=("Segoe UI", 10))
        estilo.configure("Treeview.Heading", font=("Segoe UI", 10, "bold"))
        estilo.configure("Acao.TButton", padding=(15, 7))

    def _criar_cabecalho(self):
        cabecalho = ttk.Frame(self.janela, padding=(22, 17, 22, 13))
        cabecalho.pack(fill="x")
        ttk.Label(cabecalho, text="Catálogo de Jogos", style="Cabecalho.TLabel").pack(anchor="w")
        ttk.Label(cabecalho, text="Gestão de jogos e respetivas famílias", style="Apoio.TLabel").pack(anchor="w")

    @staticmethod
    def _botao(parent, texto, comando, destaque=False):
        return ttk.Button(parent, text=texto, command=comando, style="Acao.TButton" if destaque else "TButton")

    def _criar_jogos(self):
        formulario = ttk.LabelFrame(self.pagina_jogos, text="Dados do jogo", padding=13)
        formulario.pack(fill="x", pady=(0, 14))

        for coluna, texto in enumerate(("Título", "Plataforma", "Família")):
            ttk.Label(formulario, text=texto).grid(row=0, column=coluna, padx=(0 if coluna == 0 else 12, 0), sticky="w")

        self.entry_titulo = ttk.Entry(formulario)
        self.entry_plataforma = ttk.Entry(formulario)
        self.combo_familia = ttk.Combobox(formulario, state="readonly")
        self.entry_titulo.grid(row=1, column=0, sticky="ew", pady=(4, 11))
        self.entry_plataforma.grid(row=1, column=1, sticky="ew", padx=(12, 0), pady=(4, 11))
        self.combo_familia.grid(row=1, column=2, sticky="ew", padx=(12, 0), pady=(4, 11))
        for coluna in range(3):
            formulario.columnconfigure(coluna, weight=1)

        botoes = ttk.Frame(formulario)
        botoes.grid(row=2, column=0, columnspan=3, sticky="w")
        self._botao(botoes, "Criar", self.criar_jogo, True).pack(side="left")
        self._botao(botoes, "Listar", self.atualizar_jogos).pack(side="left", padx=(8, 0))
        self._botao(botoes, "Actualizar", self.actualizar_jogo).pack(side="left", padx=8)
        self._botao(botoes, "Remover", self.remover_jogo).pack(side="left")

        self.tabela_jogos = ttk.Treeview(self.pagina_jogos, columns=("id", "titulo", "plataforma", "familia"), show="headings", selectmode="browse")
        configuracao = (
            ("id", "ID", 60, "e", False),
            ("titulo", "Título", 310, "w", True),
            ("plataforma", "Plataforma", 190, "w", True),
            ("familia", "Família", 180, "w", True),
        )
        for nome, titulo, largura, ancora, esticar in configuracao:
            self.tabela_jogos.heading(nome, text=titulo)
            self.tabela_jogos.column(nome, width=largura, anchor=ancora, stretch=esticar)
        self.tabela_jogos.pack(fill="both", expand=True)
        self.tabela_jogos.bind("<<TreeviewSelect>>", self.selecionar_jogo)

    def _criar_familias(self):
        formulario = ttk.LabelFrame(self.pagina_familias, text="Dados da família", padding=13)
        formulario.pack(fill="x", pady=(0, 14))
        ttk.Label(formulario, text="Descrição").grid(row=0, column=0, sticky="w")
        self.entry_descricao_familia = ttk.Entry(formulario)
        self.entry_descricao_familia.grid(row=1, column=0, sticky="ew", pady=(4, 11))
        formulario.columnconfigure(0, weight=1)

        botoes = ttk.Frame(formulario)
        botoes.grid(row=2, column=0, sticky="w")
        self._botao(botoes, "Criar", self.criar_familia, True).pack(side="left")
        self._botao(botoes, "Listar", self.atualizar_familias).pack(side="left", padx=(8, 0))
        self._botao(botoes, "Actualizar", self.actualizar_familia).pack(side="left", padx=8)
        self._botao(botoes, "Remover", self.remover_familia).pack(side="left")

        self.tabela_familias = ttk.Treeview(self.pagina_familias, columns=("id", "descricao"), show="headings", selectmode="browse")
        self.tabela_familias.heading("id", text="ID")
        self.tabela_familias.heading("descricao", text="Descrição")
        self.tabela_familias.column("id", width=80, anchor="e", stretch=False)
        self.tabela_familias.column("descricao", width=650, anchor="w")
        self.tabela_familias.pack(fill="both", expand=True)
        self.tabela_familias.bind("<<TreeviewSelect>>", self.selecionar_familia)

    @staticmethod
    def _preencher(campo, valor):
        campo.delete(0, tk.END)
        campo.insert(0, str(valor))

    @staticmethod
    def _erro(erro):
        messagebox.showerror("Erro", f"Não foi possível concluir a operação.\n\n{erro}")

    def atualizar_tudo(self):
        self.atualizar_familias()
        self.atualizar_jogos()

    def atualizar_jogos(self):
        self.tabela_jogos.delete(*self.tabela_jogos.get_children())
        try:
            for id_jogo, titulo, plataforma, familia_id, familia in listar_jogos():
                item = self.tabela_jogos.insert("", "end", values=(id_jogo, titulo, plataforma, familia))
                self.tabela_jogos.set(item, "id", id_jogo)
                self.tabela_jogos.item(item, tags=(str(familia_id or ""),))
        except Exception as erro:
            self._erro(erro)

    def atualizar_familias(self):
        self.tabela_familias.delete(*self.tabela_familias.get_children())
        try:
            self.familias = listar_familias()
            for familia in self.familias:
                self.tabela_familias.insert("", "end", values=familia)
            self.combo_familia["values"] = ["Sem família"] + [descricao for _, descricao in self.familias]
            if self.combo_familia.current() < 0:
                self.combo_familia.current(0)
        except Exception as erro:
            self._erro(erro)

    def _familia_selecionada_id(self):
        indice = self.combo_familia.current()
        return None if indice <= 0 else self.familias[indice - 1][0]

    def _dados_jogo_validos(self):
        titulo = self.entry_titulo.get().strip()
        plataforma = self.entry_plataforma.get().strip()
        if not titulo or not plataforma:
            messagebox.showwarning("Campos em falta", "Preencha o título e a plataforma.")
            return None
        return titulo, plataforma, self._familia_selecionada_id()

    def criar_jogo(self):
        dados = self._dados_jogo_validos()
        if dados is None:
            return
        try:
            repo_inserir_jogo(*dados)
            self.limpar_jogo()
            self.atualizar_jogos()
            messagebox.showinfo("Jogo criado", "O jogo foi criado com sucesso.")
        except Exception as erro:
            self._erro(erro)

    def actualizar_jogo(self):
        if self.jogo_id is None:
            messagebox.showinfo("Selecionar jogo", "Selecione primeiro o jogo que pretende actualizar.")
            return
        dados = self._dados_jogo_validos()
        if dados is None:
            return
        try:
            repo_atualizar_jogo(self.jogo_id, *dados)
            self.limpar_jogo()
            self.atualizar_jogos()
            messagebox.showinfo("Jogo actualizado", "O jogo foi actualizado com sucesso.")
        except Exception as erro:
            self._erro(erro)

    def selecionar_jogo(self, _evento=None):
        selecao = self.tabela_jogos.selection()
        if not selecao:
            return
        item = self.tabela_jogos.item(selecao[0])
        valores = item["values"]
        self.jogo_id = int(valores[0])
        self._preencher(self.entry_titulo, valores[1])
        self._preencher(self.entry_plataforma, valores[2])
        familia = valores[3]
        opcoes = list(self.combo_familia["values"])
        self.combo_familia.current(opcoes.index(familia) if familia in opcoes else 0)

    def remover_jogo(self):
        if self.jogo_id is None:
            messagebox.showinfo("Selecionar jogo", "Selecione primeiro um jogo na tabela.")
            return
        if messagebox.askyesno("Confirmar", "Pretende eliminar o jogo selecionado?"):
            try:
                repo_eliminar_jogo(self.jogo_id)
                self.limpar_jogo()
                self.atualizar_jogos()
            except Exception as erro:
                self._erro(erro)

    def limpar_jogo(self):
        self.jogo_id = None
        self.entry_titulo.delete(0, tk.END)
        self.entry_plataforma.delete(0, tk.END)
        self.combo_familia.current(0)
        for item in self.tabela_jogos.selection():
            self.tabela_jogos.selection_remove(item)

    def criar_familia(self):
        descricao = self.entry_descricao_familia.get().strip()
        if not descricao:
            messagebox.showwarning("Campo em falta", "Preencha a descrição da família.")
            return
        try:
            repo_inserir_familia(descricao)
            self.limpar_familia()
            self.atualizar_tudo()
            messagebox.showinfo("Família criada", "A família foi criada com sucesso.")
        except Exception as erro:
            self._erro(erro)

    def actualizar_familia(self):
        if self.familia_id is None:
            messagebox.showinfo("Selecionar família", "Selecione primeiro a família que pretende actualizar.")
            return
        descricao = self.entry_descricao_familia.get().strip()
        if not descricao:
            messagebox.showwarning("Campo em falta", "Preencha a descrição da família.")
            return
        try:
            repo_atualizar_familia(self.familia_id, descricao)
            self.limpar_familia()
            self.atualizar_tudo()
            messagebox.showinfo("Família actualizada", "A família foi actualizada com sucesso.")
        except Exception as erro:
            self._erro(erro)

    def selecionar_familia(self, _evento=None):
        selecao = self.tabela_familias.selection()
        if selecao:
            valores = self.tabela_familias.item(selecao[0], "values")
            self.familia_id = int(valores[0])
            self._preencher(self.entry_descricao_familia, valores[1])

    def remover_familia(self):
        if self.familia_id is None:
            messagebox.showinfo("Selecionar família", "Selecione primeiro uma família na tabela.")
            return
        aviso = "Pretende eliminar a família selecionada?\nOs jogos associados ficarão sem família."
        if messagebox.askyesno("Confirmar", aviso):
            try:
                repo_eliminar_familia(self.familia_id)
                self.limpar_familia()
                self.atualizar_tudo()
            except Exception as erro:
                self._erro(erro)

    def limpar_familia(self):
        self.familia_id = None
        self.entry_descricao_familia.delete(0, tk.END)
        for item in self.tabela_familias.selection():
            self.tabela_familias.selection_remove(item)


def main():
    janela = tk.Tk()
    try:
        preparar_base_dados()
    except Exception as erro:
        messagebox.showerror("Base de dados", f"Não foi possível preparar a base de dados.\n\n{erro}")
        janela.destroy()
        return
    CatalogoJogos(janela)
    janela.mainloop()


if __name__ == "__main__":
    main()
