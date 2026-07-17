import mysql.connector


CONFIGURACAO = {
    "host": "localhost",
    "user": "app",
    "password": "app",
    "database": "catalogo",
}


def criar_ligacao():
    """Cria uma nova ligação à base de dados do catálogo."""
    return mysql.connector.connect(**CONFIGURACAO)


def preparar_base_dados():
    """Adapta uma instalação antiga para suportar famílias de jogos."""
    ligacao = criar_ligacao()
    cursor = ligacao.cursor()
    try:
        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS familia (
                id INT NOT NULL AUTO_INCREMENT,
                descricao VARCHAR(100) NOT NULL,
                PRIMARY KEY (id),
                UNIQUE KEY uq_familia_descricao (descricao)
            )
            """
        )

        cursor.execute("SHOW COLUMNS FROM jogos LIKE 'familia_id'")
        if cursor.fetchone() is None:
            cursor.execute("ALTER TABLE jogos ADD COLUMN familia_id INT NULL")

        cursor.execute(
            """
            SELECT COUNT(*)
            FROM information_schema.TABLE_CONSTRAINTS
            WHERE CONSTRAINT_SCHEMA = DATABASE()
              AND TABLE_NAME = 'jogos'
              AND CONSTRAINT_NAME = 'fk_jogos_familia'
            """
        )
        if cursor.fetchone()[0] == 0:
            cursor.execute(
                """
                ALTER TABLE jogos
                ADD CONSTRAINT fk_jogos_familia
                FOREIGN KEY (familia_id) REFERENCES familia(id)
                ON UPDATE CASCADE
                ON DELETE SET NULL
                """
            )
        ligacao.commit()
    finally:
        cursor.close()
        ligacao.close()
