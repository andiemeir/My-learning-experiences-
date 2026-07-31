from decimal import Decimal

from database import criar_ligacao


def inserir_produto(nome, unidade, quantidade, stock_minimo, familia_id=None):
    ligacao = criar_ligacao()
    cursor = ligacao.cursor()
    try:
        cursor.execute(
            """
            INSERT INTO produto
                (nome, unidade, quantidade, stock_minimo, familia_id)
            VALUES (%s, %s, %s, %s, %s)
            """,
            (nome, unidade, quantidade, stock_minimo, familia_id),
        )
        ligacao.commit()
        return cursor.lastrowid
    finally:
        cursor.close()
        ligacao.close()


def listar_produtos():
    ligacao = criar_ligacao()
    cursor = ligacao.cursor()
    try:
        cursor.execute(
            """
            SELECT
                p.id,
                p.nome,
                p.unidade,
                p.quantidade,
                p.stock_minimo,
                p.familia_id,
                COALESCE(f.descricao, 'Sem família')
            FROM produto AS p
            LEFT JOIN familia AS f ON f.id = p.familia_id
            ORDER BY p.nome
            """
        )
        return cursor.fetchall()
    finally:
        cursor.close()
        ligacao.close()


def atualizar_produto(
    id_produto,
    nome,
    unidade,
    quantidade,
    stock_minimo,
    familia_id=None,
):
    ligacao = criar_ligacao()
    cursor = ligacao.cursor()
    try:
        cursor.execute(
            """
            UPDATE produto
            SET nome = %s,
                unidade = %s,
                quantidade = %s,
                stock_minimo = %s,
                familia_id = %s
            WHERE id = %s
            """,
            (
                nome,
                unidade,
                quantidade,
                stock_minimo,
                familia_id,
                id_produto,
            ),
        )
        ligacao.commit()
        return cursor.rowcount > 0
    finally:
        cursor.close()
        ligacao.close()


def eliminar_produto(id_produto):
    ligacao = criar_ligacao()
    cursor = ligacao.cursor()
    try:
        cursor.execute("DELETE FROM produto WHERE id = %s", (id_produto,))
        ligacao.commit()
        return cursor.rowcount > 0
    finally:
        cursor.close()
        ligacao.close()


def registar_movimento(id_produto, tipo, quantidade):
    if tipo not in ("entrada", "consumo"):
        raise ValueError("Tipo de movimento inválido.")

    quantidade = Decimal(str(quantidade))
    if quantidade <= 0:
        raise ValueError("A quantidade deve ser superior a zero.")

    ligacao = criar_ligacao()
    cursor = ligacao.cursor()
    try:
        ligacao.start_transaction()
        cursor.execute(
            "SELECT quantidade FROM produto WHERE id = %s FOR UPDATE",
            (id_produto,),
        )
        resultado = cursor.fetchone()
        if resultado is None:
            raise ValueError("O produto selecionado já não existe.")

        stock_atual = Decimal(resultado[0])
        novo_stock = (
            stock_atual + quantidade
            if tipo == "entrada"
            else stock_atual - quantidade
        )
        if novo_stock < 0:
            raise ValueError("Não existe stock suficiente para esse consumo.")

        cursor.execute(
            "UPDATE produto SET quantidade = %s WHERE id = %s",
            (novo_stock, id_produto),
        )
        cursor.execute(
            """
            INSERT INTO movimento_stock (produto_id, tipo, quantidade)
            VALUES (%s, %s, %s)
            """,
            (id_produto, tipo, quantidade),
        )
        ligacao.commit()
        return novo_stock
    except Exception:
        ligacao.rollback()
        raise
    finally:
        cursor.close()
        ligacao.close()


def listar_compras():
    ligacao = criar_ligacao()
    cursor = ligacao.cursor()
    try:
        cursor.execute(
            """
            SELECT
                id,
                nome,
                unidade,
                quantidade,
                stock_minimo,
                quantidade_recomendada,
                familia
            FROM vw_lista_compras
            ORDER BY familia, nome
            """
        )
        return cursor.fetchall()
    finally:
        cursor.close()
        ligacao.close()
