from database import criar_ligacao


def preparar_tabelas_receitas():
    """Cria as tabelas de receitas numa base de dados já existente."""
    ligacao = criar_ligacao()
    cursor = ligacao.cursor()
    try:
        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS receita (
                id INT NOT NULL AUTO_INCREMENT,
                nome VARCHAR(200) NOT NULL,
                categoria VARCHAR(100) NULL,
                preparacao VARCHAR(50) NULL,
                cozedura VARCHAR(50) NULL,
                serve VARCHAR(50) NULL,
                instrucoes LONGTEXT NULL,
                notas LONGTEXT NULL,
                criada_em VARCHAR(50) NULL,
                PRIMARY KEY (id),
                UNIQUE KEY uq_receita_nome (nome)
            )
            """
        )
        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS ingrediente_correspondencia (
                id INT NOT NULL AUTO_INCREMENT,
                nome_ingrediente VARCHAR(255) NOT NULL,
                produto_id INT NOT NULL,
                PRIMARY KEY (id),
                UNIQUE KEY uq_correspondencia_nome (nome_ingrediente),
                CONSTRAINT fk_correspondencia_produto
                    FOREIGN KEY (produto_id) REFERENCES produto(id)
                    ON UPDATE CASCADE ON DELETE CASCADE
            )
            """
        )
        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS receita_ingrediente (
                id INT NOT NULL AUTO_INCREMENT,
                receita_id INT NOT NULL,
                nome VARCHAR(255) NOT NULL,
                quantidade VARCHAR(50) NULL,
                unidade VARCHAR(80) NULL,
                notas VARCHAR(500) NULL,
                produto_id INT NULL,
                PRIMARY KEY (id),
                CONSTRAINT fk_receita_ingrediente_receita
                    FOREIGN KEY (receita_id) REFERENCES receita(id)
                    ON UPDATE CASCADE ON DELETE CASCADE,
                CONSTRAINT fk_receita_ingrediente_produto
                    FOREIGN KEY (produto_id) REFERENCES produto(id)
                    ON UPDATE CASCADE ON DELETE SET NULL
            )
            """
        )
        ligacao.commit()
    finally:
        cursor.close()
        ligacao.close()


def contar_receitas():
    ligacao = criar_ligacao()
    cursor = ligacao.cursor()
    try:
        cursor.execute("SELECT COUNT(*) FROM receita")
        return cursor.fetchone()[0]
    finally:
        cursor.close()
        ligacao.close()


def listar_receitas(filtro=""):
    ligacao = criar_ligacao()
    cursor = ligacao.cursor()
    try:
        termo = f"%{filtro.strip()}%"
        cursor.execute(
            """
            SELECT
                r.id,
                r.nome,
                COALESCE(r.categoria, ''),
                COALESCE(r.preparacao, ''),
                COALESCE(r.cozedura, ''),
                COALESCE(r.serve, ''),
                COUNT(ri.id) AS total_ingredientes,
                SUM(CASE WHEN ri.produto_id IS NOT NULL THEN 1 ELSE 0 END)
                    AS ingredientes_associados
            FROM receita AS r
            LEFT JOIN receita_ingrediente AS ri ON ri.receita_id = r.id
            WHERE r.nome LIKE %s OR r.categoria LIKE %s
            GROUP BY r.id, r.nome, r.categoria, r.preparacao,
                     r.cozedura, r.serve
            ORDER BY r.nome
            """,
            (termo, termo),
        )
        return cursor.fetchall()
    finally:
        cursor.close()
        ligacao.close()


def obter_receita(id_receita):
    ligacao = criar_ligacao()
    cursor = ligacao.cursor()
    try:
        cursor.execute(
            """
            SELECT id, nome, categoria, preparacao, cozedura, serve,
                   instrucoes, notas
            FROM receita
            WHERE id = %s
            """,
            (id_receita,),
        )
        return cursor.fetchone()
    finally:
        cursor.close()
        ligacao.close()


def listar_ingredientes_receita(id_receita):
    ligacao = criar_ligacao()
    cursor = ligacao.cursor()
    try:
        cursor.execute(
            """
            SELECT
                ri.id,
                ri.nome,
                COALESCE(ri.quantidade, ''),
                COALESCE(ri.unidade, ''),
                ri.produto_id,
                COALESCE(p.nome, '') AS produto_despensa
            FROM receita_ingrediente AS ri
            LEFT JOIN produto AS p ON p.id = ri.produto_id
            WHERE ri.receita_id = %s
            ORDER BY ri.id
            """,
            (id_receita,),
        )
        return cursor.fetchall()
    finally:
        cursor.close()
        ligacao.close()


def associar_ingrediente(id_ingrediente, id_produto):
    """Liga um nome de ingrediente a um produto e guarda a escolha."""
    ligacao = criar_ligacao()
    cursor = ligacao.cursor()
    try:
        ligacao.start_transaction()
        cursor.execute(
            "SELECT nome FROM receita_ingrediente WHERE id = %s",
            (id_ingrediente,),
        )
        resultado = cursor.fetchone()
        if resultado is None:
            raise ValueError("O ingrediente selecionado já não existe.")

        nome_ingrediente = resultado[0]
        cursor.execute(
            "SELECT id FROM produto WHERE id = %s",
            (id_produto,),
        )
        if cursor.fetchone() is None:
            raise ValueError("O produto escolhido já não existe.")

        cursor.execute(
            """
            INSERT INTO ingrediente_correspondencia
                (nome_ingrediente, produto_id)
            VALUES (%s, %s)
            ON DUPLICATE KEY UPDATE produto_id = VALUES(produto_id)
            """,
            (nome_ingrediente, id_produto),
        )
        cursor.execute(
            """
            UPDATE receita_ingrediente
            SET produto_id = %s
            WHERE nome = %s
            """,
            (id_produto, nome_ingrediente),
        )
        ligacao.commit()
        return nome_ingrediente
    except Exception:
        ligacao.rollback()
        raise
    finally:
        cursor.close()
        ligacao.close()
