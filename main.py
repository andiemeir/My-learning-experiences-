import tkinter as tk
from decimal import Decimal, InvalidOperation
from tkinter import messagebox, ttk

from database import criar_ligacao
from familia_repository import (
    atualizar_familia as repo_atualizar_familia,
    eliminar_familia as repo_eliminar_familia,
    inserir_familia as repo_inserir_familia,
    listar_familias,
)
from produto_repository import (
    atualizar_produto as repo_atualizar_produto,
    eliminar_produto as repo_eliminar_produto,
    inserir_produto as repo_inserir_produto,
    listar_compras,
    listar_produtos,
    registar_movimento,
)


class DespensaApp:
    def __init__(self, janela):
        self.janela = janela
        self.produto_id = None
        self.familia_id = None
        self.familias = []

        janela.title("Despensa e Stock de Alimentos")
        janela.geometry("980x680")
        janela.minsize(850, 600)
        janela.configure(bg="#eef4ef")

        self._configurar_estilo()
        self._criar_cabecalho()

        self.separadores = ttk.Notebook(janela)
        self.separadores.pack(fill="both", expand=True, padx=20, pady=(0, 20))

        self.pagina_despensa = ttk.Frame(self.separadores, padding=16)
        self.pagina_familias = ttk.Frame(self.separadores, padding=16)
        self.pagina_compras = ttk.Frame(self.separadores, padding=16)
        self.separadores.add(self.pagina_despensa, text="  Despensa  ")
        self.separadores.add(self.pagina_familias, text="  Famílias  ")
        self.separadores.add(self.pagina_compras, text="  Lista de compras  ")

        self._criar_despensa()
        self._criar_familias()
        self._criar_compras()
        self.atualizar_tudo()

    def _configurar_estilo(self):
        estilo = ttk.Style()
        if "vista" in estilo.theme_names():
            estilo.theme_use("vista")
        estilo.configure(
            "Cabecalho.TLabel",
            font=("Segoe UI", 22, "bold"),
            background="#eef4ef",
            foreground="#234b36",
        )
        estilo.configure(
            "Apoio.TLabel",
            font=("Segoe UI", 10),
            background="#eef4ef",
            foreground="#617268",
        )
        estilo.configure("Treeview", rowheight=29, font=("Segoe UI", 10))
        estilo.configure("Treeview.Heading", font=("Segoe UI", 10, "bold"))
        estilo.configure("Acao.TButton", padding=(14, 7))

    def _criar_cabecalho(self):
        cabecalho = ttk.Frame(self.janela, padding=(22, 17, 22, 13))
        cabecalho.pack(fill="x")
        ttk.Label(
            cabecalho,
            text="Despensa e Stock de Alimentos",
            style="Cabecalho.TLabel",
        ).pack(anchor="w")
        ttk.Label(
            cabecalho,
            text="Gestão de produtos, famílias e lista automática de compras",
            style="Apoio.TLabel",
        ).pack(anchor="w")

    @staticmethod
    def _botao(parent, texto, comando, destaque=False):
        estilo = "Acao.TButton" if destaque else "TButton"
        return ttk.Button(parent, text=texto, command=comando, style=estilo)

    @staticmethod
    def _preencher(campo, valor):
        campo.delete(0, tk.END)
        campo.insert(0, str(valor))

    @staticmethod
    def _numero(texto, nome_campo):
        try:
            valor = Decimal(texto.strip().replace(",", "."))
        except InvalidOperation as erro:
            raise ValueError(f"{nome_campo} deve ser um número.") from erro
        if valor < 0:
            raise ValueError(f"{nome_campo} não pode ser negativo.")
        return valor

    @staticmethod
    def _formatar_numero(valor):
        numero = Decimal(valor)
        if numero == numero.to_integral():
            return str(int(numero))
        return f"{numero:.2f}".replace(".", ",")

    @staticmethod
    def _erro(erro):
        messagebox.showerror(
            "Erro",
            f"Não foi possível concluir a operação.\n\n{erro}",
        )

    def _criar_despensa(self):
        formulario = ttk.LabelFrame(
            self.pagina_despensa,
            text="Dados do produto",
            padding=13,
        )
        formulario.pack(fill="x", pady=(0, 12))

        campos = ("Nome", "Unidade", "Quantidade", "Stock mínimo", "Família")
        for coluna, texto in enumerate(campos):
            ttk.Label(formulario, text=texto).grid(
                row=0,
                column=coluna,
                padx=(0 if coluna == 0 else 10, 0),
                sticky="w",
            )

        self.entry_nome = ttk.Entry(formulario)
        self.entry_unidade = ttk.Entry(formulario, width=10)
        self.entry_quantidade = ttk.Entry(formulario, width=12)
        self.entry_stock_minimo = ttk.Entry(formulario, width=12)
        self.combo_familia = ttk.Combobox(formulario, state="readonly")

        entradas = (
            self.entry_nome,
            self.entry_unidade,
            self.entry_quantidade,
            self.entry_stock_minimo,
            self.combo_familia,
        )
        for coluna, entrada in enumerate(entradas):
            entrada.grid(
                row=1,
                column=coluna,
                sticky="ew",
                padx=(0 if coluna == 0 else 10, 0),
                pady=(4, 11),
            )
        formulario.columnconfigure(0, weight=2)
        formulario.columnconfigure(4, weight=1)

        self.entry_unidade.insert(0, "un.")
        self.entry_quantidade.insert(0, "0")
        self.entry_stock_minimo.insert(0, "1")

        botoes = ttk.Frame(formulario)
        botoes.grid(row=2, column=0, columnspan=5, sticky="w")
        self._botao(botoes, "Criar", self.criar_produto, True).pack(side="left")
        self._botao(botoes, "Atualizar", self.atualizar_produto).pack(
            side="left",
            padx=8,
        )
        self._botao(botoes, "Remover", self.remover_produto).pack(side="left")
        self._botao(botoes, "Limpar", self.limpar_produto).pack(
            side="left",
            padx=(8, 0),
        )

        movimento = ttk.LabelFrame(
            self.pagina_despensa,
            text="Movimento de stock",
            padding=(13, 9),
        )
        movimento.pack(fill="x", pady=(0, 12))
        ttk.Label(movimento, text="Quantidade").pack(side="left")
        self.entry_movimento = ttk.Entry(movimento, width=12)
        self.entry_movimento.pack(side="left", padx=8)
        self._botao(
            movimento,
            "Entrada",
            lambda: self.movimentar_stock("entrada"),
            True,
        ).pack(side="left")
        self._botao(
            movimento,
            "Consumir",
            lambda: self.movimentar_stock("consumo"),
        ).pack(side="left", padx=8)
        ttk.Label(
            movimento,
            text="Selecione primeiro um produto na tabela.",
        ).pack(side="left", padx=(10, 0))

        colunas = (
            "id",
            "nome",
            "unidade",
            "quantidade",
            "minimo",
            "familia",
            "estado",
        )
        self.tabela_produtos = ttk.Treeview(
            self.pagina_despensa,
            columns=colunas,
            show="headings",
            selectmode="browse",
        )
        configuracao = (
            ("id", "ID", 55, "e", False),
            ("nome", "Produto", 260, "w", True),
            ("unidade", "Unidade", 85, "center", False),
            ("quantidade", "Quantidade", 100, "e", False),
            ("minimo", "Mínimo", 90, "e", False),
            ("familia", "Família", 150, "w", True),
            ("estado", "Estado", 115, "center", False),
        )
        for nome, titulo, largura, ancora, esticar in configuracao:
            self.tabela_produtos.heading(nome, text=titulo)
            self.tabela_produtos.column(
                nome,
                width=largura,
                anchor=ancora,
                stretch=esticar,
            )
        self.tabela_produtos.tag_configure("baixo", foreground="#a23b2a")
        self.tabela_produtos.pack(fill="both", expand=True)
        self.tabela_produtos.bind(
            "<<TreeviewSelect>>",
            self.selecionar_produto,
        )

    def _criar_familias(self):
        formulario = ttk.LabelFrame(
            self.pagina_familias,
            text="Dados da família",
            padding=13,
        )
        formulario.pack(fill="x", pady=(0, 14))
        ttk.Label(formulario, text="Descrição").grid(row=0, column=0, sticky="w")
        self.entry_descricao_familia = ttk.Entry(formulario)
        self.entry_descricao_familia.grid(
            row=1,
            column=0,
            sticky="ew",
            pady=(4, 11),
        )
        formulario.columnconfigure(0, weight=1)

        botoes = ttk.Frame(formulario)
        botoes.grid(row=2, column=0, sticky="w")
        self._botao(botoes, "Criar", self.criar_familia, True).pack(side="left")
        self._botao(botoes, "Atualizar", self.atualizar_familia).pack(
            side="left",
            padx=8,
        )
        self._botao(botoes, "Remover", self.remover_familia).pack(side="left")
        self._botao(botoes, "Limpar", self.limpar_familia).pack(
            side="left",
            padx=(8, 0),
        )

        self.tabela_familias = ttk.Treeview(
            self.pagina_familias,
            columns=("id", "descricao"),
            show="headings",
            selectmode="browse",
        )
        self.tabela_familias.heading("id", text="ID")
        self.tabela_familias.heading("descricao", text="Descrição")
        self.tabela_familias.column("id", width=80, anchor="e", stretch=False)
        self.tabela_familias.column("descricao", width=700, anchor="w")
        self.tabela_familias.pack(fill="both", expand=True)
        self.tabela_familias.bind(
            "<<TreeviewSelect>>",
            self.selecionar_familia,
        )

    def _criar_compras(self):
        topo = ttk.Frame(self.pagina_compras)
        topo.pack(fill="x", pady=(0, 12))
        ttk.Label(
            topo,
            text=(
                "Produtos cuja quantidade é igual ou inferior ao stock mínimo."
            ),
        ).pack(side="left")
        self._botao(
            topo,
            "Atualizar lista",
            self.atualizar_compras,
            True,
        ).pack(side="right")

        colunas = (
            "produto",
            "familia",
            "stock",
            "minimo",
            "comprar",
            "unidade",
        )
        self.tabela_compras = ttk.Treeview(
            self.pagina_compras,
            columns=colunas,
            show="headings",
        )
        configuracao = (
            ("produto", "Produto", 280, "w", True),
            ("familia", "Família", 180, "w", True),
            ("stock", "Stock atual", 110, "e", False),
            ("minimo", "Stock mínimo", 110, "e", False),
            ("comprar", "Comprar", 110, "e", False),
            ("unidade", "Unidade", 90, "center", False),
        )
        for nome, titulo, largura, ancora, esticar in configuracao:
            self.tabela_compras.heading(nome, text=titulo)
            self.tabela_compras.column(
                nome,
                width=largura,
                anchor=ancora,
                stretch=esticar,
            )
        self.tabela_compras.pack(fill="both", expand=True)

    def atualizar_tudo(self):
        self.atualizar_familias()
        self.atualizar_produtos()
        self.atualizar_compras()

    def atualizar_produtos(self):
        self.tabela_produtos.delete(*self.tabela_produtos.get_children())
        try:
            for dados in listar_produtos():
                (
                    id_produto,
                    nome,
                    unidade,
                    quantidade,
                    minimo,
                    familia_id,
                    familia,
                ) = dados
                baixo = Decimal(quantidade) <= Decimal(minimo)
                valores = (
                    id_produto,
                    nome,
                    unidade,
                    self._formatar_numero(quantidade),
                    self._formatar_numero(minimo),
                    familia,
                    "Comprar" if baixo else "Disponível",
                )
                item = self.tabela_produtos.insert(
                    "",
                    "end",
                    values=valores,
                    tags=("baixo",) if baixo else (),
                )
                self.tabela_produtos.item(
                    item,
                    tags=(
                        "baixo",
                        f"familia:{familia_id or ''}",
                    )
                    if baixo
                    else (f"familia:{familia_id or ''}",),
                )
        except Exception as erro:
            self._erro(erro)

    def atualizar_familias(self):
        self.tabela_familias.delete(*self.tabela_familias.get_children())
        try:
            self.familias = listar_familias()
            for familia in self.familias:
                self.tabela_familias.insert("", "end", values=familia)
            self.combo_familia["values"] = [
                "Sem família"
            ] + [descricao for _, descricao in self.familias]
            if self.combo_familia.current() < 0:
                self.combo_familia.current(0)
        except Exception as erro:
            self._erro(erro)

    def atualizar_compras(self):
        self.tabela_compras.delete(*self.tabela_compras.get_children())
        try:
            for dados in listar_compras():
                (
                    _id,
                    nome,
                    unidade,
                    quantidade,
                    minimo,
                    recomendada,
                    familia,
                ) = dados
                self.tabela_compras.insert(
                    "",
                    "end",
                    values=(
                        nome,
                        familia,
                        self._formatar_numero(quantidade),
                        self._formatar_numero(minimo),
                        self._formatar_numero(recomendada),
                        unidade,
                    ),
                )
        except Exception as erro:
            self._erro(erro)

    def _familia_selecionada_id(self):
        indice = self.combo_familia.current()
        return None if indice <= 0 else self.familias[indice - 1][0]

    def _dados_produto_validos(self):
        nome = self.entry_nome.get().strip()
        unidade = self.entry_unidade.get().strip()
        if not nome or not unidade:
            raise ValueError("Preencha o nome e a unidade.")
        quantidade = self._numero(
            self.entry_quantidade.get(),
            "Quantidade",
        )
        minimo = self._numero(
            self.entry_stock_minimo.get(),
            "Stock mínimo",
        )
        return (
            nome,
            unidade,
            quantidade,
            minimo,
            self._familia_selecionada_id(),
        )

    def criar_produto(self):
        try:
            repo_inserir_produto(*self._dados_produto_validos())
            self.limpar_produto()
            self.atualizar_tudo()
            messagebox.showinfo(
                "Produto criado",
                "O produto foi criado com sucesso.",
            )
        except Exception as erro:
            self._erro(erro)

    def atualizar_produto(self):
        if self.produto_id is None:
            messagebox.showinfo(
                "Selecionar produto",
                "Selecione primeiro o produto que pretende atualizar.",
            )
            return
        try:
            repo_atualizar_produto(
                self.produto_id,
                *self._dados_produto_validos(),
            )
            self.limpar_produto()
            self.atualizar_tudo()
            messagebox.showinfo(
                "Produto atualizado",
                "O produto foi atualizado com sucesso.",
            )
        except Exception as erro:
            self._erro(erro)

    def selecionar_produto(self, _evento=None):
        selecao = self.tabela_produtos.selection()
        if not selecao:
            return
        item = self.tabela_produtos.item(selecao[0])
        valores = item["values"]
        self.produto_id = int(valores[0])
        self._preencher(self.entry_nome, valores[1])
        self._preencher(self.entry_unidade, valores[2])
        self._preencher(self.entry_quantidade, valores[3])
        self._preencher(self.entry_stock_minimo, valores[4])

        familia = valores[5]
        opcoes = list(self.combo_familia["values"])
        self.combo_familia.current(
            opcoes.index(familia) if familia in opcoes else 0
        )

    def remover_produto(self):
        if self.produto_id is None:
            messagebox.showinfo(
                "Selecionar produto",
                "Selecione primeiro um produto na tabela.",
            )
            return
        if messagebox.askyesno(
            "Confirmar",
            "Pretende eliminar o produto selecionado?",
        ):
            try:
                repo_eliminar_produto(self.produto_id)
                self.limpar_produto()
                self.atualizar_tudo()
            except Exception as erro:
                self._erro(erro)

    def movimentar_stock(self, tipo):
        if self.produto_id is None:
            messagebox.showinfo(
                "Selecionar produto",
                "Selecione primeiro um produto na tabela.",
            )
            return
        try:
            quantidade = self._numero(
                self.entry_movimento.get(),
                "Quantidade do movimento",
            )
            if quantidade == 0:
                raise ValueError("A quantidade deve ser superior a zero.")
            registar_movimento(self.produto_id, tipo, quantidade)
            self.entry_movimento.delete(0, tk.END)
            self.atualizar_produtos()
            self.atualizar_compras()
        except Exception as erro:
            self._erro(erro)

    def limpar_produto(self):
        self.produto_id = None
        for campo in (
            self.entry_nome,
            self.entry_unidade,
            self.entry_quantidade,
            self.entry_stock_minimo,
        ):
            campo.delete(0, tk.END)
        self.entry_unidade.insert(0, "un.")
        self.entry_quantidade.insert(0, "0")
        self.entry_stock_minimo.insert(0, "1")
        self.combo_familia.current(0)
        for item in self.tabela_produtos.selection():
            self.tabela_produtos.selection_remove(item)

    def criar_familia(self):
        descricao = self.entry_descricao_familia.get().strip()
        if not descricao:
            messagebox.showwarning(
                "Campo em falta",
                "Preencha a descrição da família.",
            )
            return
        try:
            repo_inserir_familia(descricao)
            self.limpar_familia()
            self.atualizar_tudo()
        except Exception as erro:
            self._erro(erro)

    def atualizar_familia(self):
        if self.familia_id is None:
            messagebox.showinfo(
                "Selecionar família",
                "Selecione primeiro a família que pretende atualizar.",
            )
            return
        descricao = self.entry_descricao_familia.get().strip()
        if not descricao:
            messagebox.showwarning(
                "Campo em falta",
                "Preencha a descrição da família.",
            )
            return
        try:
            repo_atualizar_familia(self.familia_id, descricao)
            self.limpar_familia()
            self.atualizar_tudo()
        except Exception as erro:
            self._erro(erro)

    def selecionar_familia(self, _evento=None):
        selecao = self.tabela_familias.selection()
        if not selecao:
            return
        valores = self.tabela_familias.item(selecao[0], "values")
        self.familia_id = int(valores[0])
        self._preencher(self.entry_descricao_familia, valores[1])

    def remover_familia(self):
        if self.familia_id is None:
            messagebox.showinfo(
                "Selecionar família",
                "Selecione primeiro uma família na tabela.",
            )
            return
        aviso = (
            "Pretende eliminar a família selecionada?\n"
            "Os produtos associados ficarão sem família."
        )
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


def testar_ligacao():
    ligacao = criar_ligacao()
    ligacao.close()


def main():
    janela = tk.Tk()
    try:
        testar_ligacao()
    except Exception as erro:
        messagebox.showerror(
            "Base de dados",
            (
                "Não foi possível ligar à base de dados.\n"
                "Importe primeiro o ficheiro despensa.sql no phpMyAdmin.\n\n"
                f"{erro}"
            ),
        )
        janela.destroy()
        return

    DespensaApp(janela)
    janela.mainloop()


if __name__ == "__main__":
    main()
