from database import criar_ligacao


def inserir_jogo(titulo, plataforma, familia_id=None):
    ligacao = criar_ligacao()
    cursor = ligacao.cursor()
    try:
        cursor.execute(
            """
            INSERT INTO jogos (titulo, plataforma, familia_id)
            VALUES (%s, %s, %s)
            """,
            (titulo, plataforma, familia_id),
        )
        ligacao.commit()
        return cursor.lastrowid
    finally:
        cursor.close()
        ligacao.close()


def listar_jogos():
    ligacao = criar_ligacao()
    cursor = ligacao.cursor()
    try:
        cursor.execute(
            """
            SELECT j.id, j.titulo, j.plataforma, j.familia_id,
                   COALESCE(f.descricao, 'Sem família')
            FROM jogos AS j
            LEFT JOIN familia AS f ON f.id = j.familia_id
            ORDER BY j.titulo
            """
        )
        return cursor.fetchall()
    finally:
        cursor.close()
        ligacao.close()


def atualizar_jogo(id_jogo, titulo, plataforma, familia_id=None):
    ligacao = criar_ligacao()
    cursor = ligacao.cursor()
    try:
        cursor.execute(
            """
            UPDATE jogos
            SET titulo = %s, plataforma = %s, familia_id = %s
            WHERE id = %s
            """,
            (titulo, plataforma, familia_id, id_jogo),
        )
        ligacao.commit()
        return cursor.rowcount > 0
    finally:
        cursor.close()
        ligacao.close()


def eliminar_jogo(id_jogo):
    ligacao = criar_ligacao()
    cursor = ligacao.cursor()
    try:
        cursor.execute("DELETE FROM jogos WHERE id = %s", (id_jogo,))
        ligacao.commit()
        return cursor.rowcount > 0
    finally:
        cursor.close()
        ligacao.close()
