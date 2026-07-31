import tkinter as tk
from decimal import Decimal, InvalidOperation
from pathlib import Path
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
from importador_receitas import importar_receitas
from receita_repository import (
    associar_ingrediente,
    contar_receitas,
    listar_ingredientes_receita,
    listar_receitas,
    obter_receita,
    preparar_tabelas_receitas,
)


PASTA_DADOS = Path(__file__).resolve().parent / "dados"
FICHEIRO_RECEITAS = PASTA_DADOS / "receitas.csv"
FICHEIRO_INGREDIENTES = PASTA_DADOS / "ingredientes.csv"


class DespensaApp:
    def __init__(self, janela):
        self.janela = janela
        self.produto_id = None
        self.familia_id = None
        self.receita_id = None
        self.ingrediente_receita_id = None
        self.produtos_associacao = []
        self.familias = []

        janela.title("Despensa e Stock de Alimentos")
        janela.geometry("1180x760")
        janela.minsize(960, 650)
        janela.configure(bg="#f4f7f5")

        self._configurar_estilo()
        self._criar_cabecalho()

        self.separadores = ttk.Notebook(janela)
        self.separadores.pack(fill="both", expand=True, padx=24, pady=(0, 24))

        self.pagina_despensa = ttk.Frame(self.separadores, padding=16)
        self.pagina_familias = ttk.Frame(self.separadores, padding=16)
        self.pagina_compras = ttk.Frame(self.separadores, padding=16)
        self.pagina_receitas = ttk.Frame(self.separadores, padding=16)
        self.separadores.add(self.pagina_despensa, text="  Despensa  ")
        self.separadores.add(self.pagina_familias, text="  Famílias  ")
        self.separadores.add(self.pagina_compras, text="  Lista de compras  ")
        self.separadores.add(self.pagina_receitas, text="  Receitas  ")

        self._criar_despensa()
        self._criar_familias()
        self._criar_compras()
        self._criar_receitas()
        self.atualizar_tudo()

    def _configurar_estilo(self):
        estilo = ttk.Style()
        estilo.theme_use("clam")
        fundo = "#f4f7f5"
        branco = "#ffffff"
        verde = "#2f6b4f"
        verde_escuro = "#214d37"
        verde_claro = "#e7f0ea"
        contorno = "#d6e0d9"
        texto = "#26352d"

        estilo.configure("TFrame", background=fundo)
        estilo.configure("TLabel", background=fundo, foreground=texto)
        estilo.configure(
            "Cabecalho.TLabel",
            font=("Segoe UI", 24, "bold"),
            background=fundo,
            foreground=verde_escuro,
        )
        estilo.configure(
            "Apoio.TLabel",
            font=("Segoe UI", 10),
            background=fundo,
            foreground="#64736a",
        )
        estilo.configure(
            "TLabelframe",
            background=fundo,
            bordercolor=contorno,
            relief="solid",
            borderwidth=1,
        )
        estilo.configure(
            "TLabelframe.Label",
            background=fundo,
            foreground=verde_escuro,
            font=("Segoe UI", 10, "bold"),
        )
        estilo.configure(
            "TNotebook",
            background=fundo,
            borderwidth=0,
        )
        estilo.configure(
            "TNotebook.Tab",
            background="#e7ece9",
            foreground="#526159",
            font=("Segoe UI", 10, "bold"),
            padding=(18, 10),
        )
        estilo.map(
            "TNotebook.Tab",
            background=[("selected", branco), ("active", verde_claro)],
            foreground=[("selected", verde_escuro), ("active", verde_escuro)],
        )
        estilo.configure(
            "Treeview",
            background=branco,
            fieldbackground=branco,
            foreground=texto,
            rowheight=32,
            font=("Segoe UI", 10),
            bordercolor=contorno,
            borderwidth=1,
        )
        estilo.map(
            "Treeview",
            background=[("selected", verde)],
            foreground=[("selected", branco)],
        )
        estilo.configure(
            "Treeview.Heading",
            background=verde_claro,
            foreground=verde_escuro,
            font=("Segoe UI", 10, "bold"),
            padding=(8, 9),
            relief="flat",
        )
        estilo.map("Treeview.Heading", background=[("active", "#dce9e0")])
        estilo.configure("TEntry", padding=6, fieldbackground=branco)
        estilo.configure("TCombobox", padding=5, fieldbackground=branco)
        estilo.configure(
            "TButton",
            background="#e4ebe6",
            foreground=verde_escuro,
            font=("Segoe UI", 10),
            padding=(13, 7),
            borderwidth=0,
        )
        estilo.map(
            "TButton",
            background=[("active", "#d6e2da"), ("pressed", "#c9d9ce")],
        )
        estilo.configure(
            "Acao.TButton",
            background=verde,
            foreground=branco,
            font=("Segoe UI", 10, "bold"),
            padding=(14, 8),
            borderwidth=0,
        )
        estilo.map(
            "Acao.TButton",
            background=[("active", "#285e45"), ("pressed", verde_escuro)],
            foreground=[("disabled", "#d9e2dc")],
        )

    def _criar_cabecalho(self):
        cabecalho = ttk.Frame(self.janela, padding=(26, 20, 26, 15))
        cabecalho.pack(fill="x")
        ttk.Label(
            cabecalho,
            text="Despensa e Stock de Alimentos",
            style="Cabecalho.TLabel",
        ).pack(anchor="w")
        ttk.Label(
            cabecalho,
            text="Gestão de produtos, famílias, compras e receitas",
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

    def _criar_receitas(self):
        topo = ttk.Frame(self.pagina_receitas)
        topo.pack(fill="x", pady=(0, 10))
        ttk.Label(topo, text="Pesquisar").pack(side="left")
        self.entry_pesquisa_receita = ttk.Entry(topo, width=35)
        self.entry_pesquisa_receita.pack(side="left", padx=8)
        self.entry_pesquisa_receita.bind(
            "<Return>",
            lambda _evento: self.atualizar_receitas(),
        )
        self._botao(
            topo,
            "Pesquisar",
            self.atualizar_receitas,
            True,
        ).pack(side="left")
        self._botao(
            topo,
            "Limpar pesquisa",
            self.limpar_pesquisa_receita,
        ).pack(side="left", padx=8)
        self._botao(
            topo,
            "Reimportar CSV",
            self.reimportar_receitas,
        ).pack(side="right")

        self.label_estado_receitas = ttk.Label(
            self.pagina_receitas,
            text="",
        )
        self.label_estado_receitas.pack(fill="x", pady=(0, 8))

        painel = ttk.Panedwindow(self.pagina_receitas, orient=tk.VERTICAL)
        painel.pack(fill="both", expand=True)

        quadro_lista = ttk.Frame(painel)
        quadro_detalhes = ttk.Frame(painel)
        painel.add(quadro_lista, weight=2)
        painel.add(quadro_detalhes, weight=3)

        colunas = (
            "id",
            "nome",
            "categoria",
            "preparacao",
            "cozedura",
            "serve",
            "ingredientes",
            "despensa",
        )
        self.tabela_receitas = ttk.Treeview(
            quadro_lista,
            columns=colunas,
            show="headings",
            selectmode="browse",
            height=9,
        )
        configuracao = (
            ("id", "ID", 45, "e", False),
            ("nome", "Receita", 260, "w", True),
            ("categoria", "Categoria", 110, "w", True),
            ("preparacao", "Preparação", 90, "center", False),
            ("cozedura", "Cozedura", 90, "center", False),
            ("serve", "Serve", 60, "center", False),
            ("ingredientes", "Ingredientes", 85, "e", False),
            ("despensa", "Associados", 85, "e", False),
        )
        for nome, titulo, largura, ancora, esticar in configuracao:
            self.tabela_receitas.heading(nome, text=titulo)
            self.tabela_receitas.column(
                nome,
                width=largura,
                anchor=ancora,
                stretch=esticar,
            )
        self.tabela_receitas.pack(fill="both", expand=True)
        self.tabela_receitas.bind(
            "<<TreeviewSelect>>",
            self.selecionar_receita,
        )

        self.label_receita = ttk.Label(
            quadro_detalhes,
            text="Selecione uma receita",
            font=("Segoe UI", 12, "bold"),
        )
        self.label_receita.pack(anchor="w", pady=(8, 6))

        detalhes = ttk.Panedwindow(quadro_detalhes, orient=tk.HORIZONTAL)
        detalhes.pack(fill="both", expand=True)
        quadro_instrucoes = ttk.LabelFrame(
            detalhes,
            text="Instruções",
            padding=8,
        )
        quadro_ingredientes = ttk.LabelFrame(
            detalhes,
            text="Ingredientes",
            padding=8,
        )
        detalhes.add(quadro_instrucoes, weight=1)
        detalhes.add(quadro_ingredientes, weight=1)

        self.texto_instrucoes = tk.Text(
            quadro_instrucoes,
            wrap="word",
            height=12,
            font=("Segoe UI", 10),
            background="#ffffff",
            foreground="#26352d",
            relief="solid",
            borderwidth=1,
            highlightthickness=0,
            padx=10,
            pady=9,
        )
        self.texto_instrucoes.pack(fill="both", expand=True)
        self.texto_instrucoes.configure(state="disabled")

        colunas_ingredientes = (
            "nome",
            "quantidade",
            "unidade",
            "estado",
        )
        self.tabela_ingredientes = ttk.Treeview(
            quadro_ingredientes,
            columns=colunas_ingredientes,
            show="headings",
        )
        for nome, titulo, largura, ancora in (
            ("nome", "Ingrediente", 210, "w"),
            ("quantidade", "Qtd.", 65, "center"),
            ("unidade", "Unidade", 95, "w"),
            ("estado", "Associação", 100, "center"),
        ):
            self.tabela_ingredientes.heading(nome, text=titulo)
            self.tabela_ingredientes.column(
                nome,
                width=largura,
                anchor=ancora,
            )
        self.tabela_ingredientes.tag_configure(
            "associado",
            foreground="#27613d",
        )
        self.tabela_ingredientes.tag_configure(
            "nao_associado",
            foreground="#9a4a2d",
        )
        self.tabela_ingredientes.pack(fill="both", expand=True)
        self.tabela_ingredientes.bind(
            "<<TreeviewSelect>>",
            self.selecionar_ingrediente_receita,
        )

        quadro_associar = ttk.Frame(quadro_ingredientes)
        quadro_associar.pack(
            fill="x",
            pady=(0, 8),
            before=self.tabela_ingredientes,
        )
        ttk.Label(quadro_associar, text="Produto correspondente:").pack(
            side="left"
        )
        self.combo_produto_associacao = ttk.Combobox(
            quadro_associar,
            state="readonly",
            width=25,
        )
        self.combo_produto_associacao.pack(
            side="left",
            fill="x",
            expand=True,
            padx=8,
        )
        self._botao(
            quadro_associar,
            "Associar",
            self.guardar_associacao_ingrediente,
            True,
        ).pack(side="right")

    def atualizar_tudo(self):
        self.atualizar_familias()
        self.atualizar_produtos()
        self.atualizar_compras()
        self.atualizar_receitas()

    def atualizar_receitas(self):
        self.tabela_receitas.delete(*self.tabela_receitas.get_children())
        filtro = self.entry_pesquisa_receita.get().strip()
        try:
            receitas = listar_receitas(filtro)
            for dados in receitas:
                (
                    id_receita,
                    nome,
                    categoria,
                    preparacao,
                    cozedura,
                    serve,
                    total,
                    associados,
                ) = dados
                associados = associados or 0
                self.tabela_receitas.insert(
                    "",
                    "end",
                    values=(
                        id_receita,
                        nome,
                        categoria,
                        preparacao,
                        cozedura,
                        serve,
                        total,
                        associados,
                    ),
                )
            texto = f"{len(receitas)} receitas"
            if filtro:
                texto += f" encontradas para ‘{filtro}’"
            self.label_estado_receitas.configure(text=texto)
        except Exception as erro:
            self._erro(erro)

    def limpar_pesquisa_receita(self):
        self.entry_pesquisa_receita.delete(0, tk.END)
        self.atualizar_receitas()

    def selecionar_receita(self, _evento=None):
        selecao = self.tabela_receitas.selection()
        if not selecao:
            return
        valores = self.tabela_receitas.item(selecao[0], "values")
        self.receita_id = int(valores[0])
        try:
            receita = obter_receita(self.receita_id)
            ingredientes = listar_ingredientes_receita(self.receita_id)
            if receita is None:
                return
            self.label_receita.configure(
                text=f"{receita[1]} — {receita[2] or 'Sem categoria'}"
            )
            instrucoes = receita[6] or "Sem instruções registadas."
            if receita[7]:
                instrucoes += f"\n\nNotas:\n{receita[7]}"
            self.texto_instrucoes.configure(state="normal")
            self.texto_instrucoes.delete("1.0", tk.END)
            self.texto_instrucoes.insert("1.0", instrucoes)
            self.texto_instrucoes.configure(state="disabled")

            self.tabela_ingredientes.delete(
                *self.tabela_ingredientes.get_children()
            )
            for (
                id_ingrediente,
                nome,
                quantidade,
                unidade,
                produto_id,
                _produto,
            ) in ingredientes:
                associado = produto_id is not None
                self.tabela_ingredientes.insert(
                    "",
                    "end",
                    iid=str(id_ingrediente),
                    values=(
                        nome,
                        quantidade,
                        unidade,
                        "Reconhecido" if associado else "Por associar",
                    ),
                    tags=("associado" if associado else "nao_associado",),
                )
            if not ingredientes:
                self.tabela_ingredientes.insert(
                    "",
                    "end",
                    values=(
                        "Sem ingredientes estruturados",
                        "",
                        "",
                        "",
                    ),
                )
        except Exception as erro:
            self._erro(erro)

    def selecionar_ingrediente_receita(self, _evento=None):
        selecao = self.tabela_ingredientes.selection()
        if not selecao or not selecao[0].isdigit():
            self.ingrediente_receita_id = None
            return
        self.ingrediente_receita_id = int(selecao[0])
        try:
            self.produtos_associacao = listar_produtos()
            nomes = [produto[1] for produto in self.produtos_associacao]
            self.combo_produto_associacao["values"] = nomes
            self.combo_produto_associacao.set("")
        except Exception as erro:
            self._erro(erro)

    def guardar_associacao_ingrediente(self):
        if self.ingrediente_receita_id is None:
            messagebox.showwarning(
                "Associação",
                "Selecione primeiro um ingrediente da receita.",
            )
            return
        indice = self.combo_produto_associacao.current()
        if indice < 0:
            messagebox.showwarning(
                "Associação",
                "Escolha o produto correspondente na despensa.",
            )
            return
        try:
            id_produto = self.produtos_associacao[indice][0]
            nome_ingrediente = associar_ingrediente(
                self.ingrediente_receita_id,
                id_produto,
            )
            nome_produto = self.produtos_associacao[indice][1]
            self.selecionar_receita()
            self.atualizar_receitas()
            messagebox.showinfo(
                "Associação guardada",
                f"‘{nome_ingrediente}’ ficou associado a ‘{nome_produto}’.",
            )
        except Exception as erro:
            self._erro(erro)

    def reimportar_receitas(self):
        if not messagebox.askyesno(
            "Reimportar receitas",
            "Substituir as receitas atuais pelos dados dos dois CSV?",
        ):
            return
        try:
            resultado = importar_receitas(
                FICHEIRO_RECEITAS,
                FICHEIRO_INGREDIENTES,
            )
            self.receita_id = None
            self.atualizar_receitas()
            self.tabela_ingredientes.delete(
                *self.tabela_ingredientes.get_children()
            )
            self.label_receita.configure(text="Selecione uma receita")
            self.texto_instrucoes.configure(state="normal")
            self.texto_instrucoes.delete("1.0", tk.END)
            self.texto_instrucoes.configure(state="disabled")
            messagebox.showinfo(
                "Importação concluída",
                (
                    f"Receitas: {resultado['receitas']}\n"
                    f"Ingredientes: {resultado['ingredientes']}\n"
                    f"Associados à despensa: {resultado['associados']}"
                ),
            )
        except Exception as erro:
            self._erro(erro)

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
        preparar_tabelas_receitas()
        if (
            contar_receitas() == 0
            and FICHEIRO_RECEITAS.exists()
            and FICHEIRO_INGREDIENTES.exists()
        ):
            importar_receitas(FICHEIRO_RECEITAS, FICHEIRO_INGREDIENTES)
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
