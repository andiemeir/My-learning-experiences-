import mysql.connector


CONFIGURACAO = {
    "host": "localhost",
    "user": "app",
    "password": "app",
    "database": "despensa",
}


def criar_ligacao():
    """Cria uma nova ligação à base de dados da despensa."""
    return mysql.connector.connect(**CONFIGURACAO)
