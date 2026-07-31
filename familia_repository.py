from database import criar_ligacao


def inserir_familia(descricao):
    ligacao = criar_ligacao()
    cursor = ligacao.cursor()
    try:
        cursor.execute("INSERT INTO familia (descricao) VALUES (%s)", (descricao,))
        ligacao.commit()
        return cursor.lastrowid
    finally:
        cursor.close()
        ligacao.close()


def listar_familias():
    ligacao = criar_ligacao()
    cursor = ligacao.cursor()
    try:
        cursor.execute("SELECT id, descricao FROM familia ORDER BY descricao")
        return cursor.fetchall()
    finally:
        cursor.close()
        ligacao.close()


def atualizar_familia(id_familia, descricao):
    ligacao = criar_ligacao()
    cursor = ligacao.cursor()
    try:
        cursor.execute(
            "UPDATE familia SET descricao = %s WHERE id = %s",
            (descricao, id_familia),
        )
        ligacao.commit()
        return cursor.rowcount > 0
    finally:
        cursor.close()
        ligacao.close()


def eliminar_familia(id_familia):
    ligacao = criar_ligacao()
    cursor = ligacao.cursor()
    try:
        cursor.execute("DELETE FROM familia WHERE id = %s", (id_familia,))
        ligacao.commit()
        return cursor.rowcount > 0
    finally:
        cursor.close()
        ligacao.close()
