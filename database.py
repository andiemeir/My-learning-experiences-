import json
from pathlib import Path

import mysql.connector


FICHEIRO_CONFIGURACAO = Path(__file__).resolve().parent / "config.json"


def carregar_configuracao():
    if not FICHEIRO_CONFIGURACAO.exists():
        raise FileNotFoundError(
            "Crie o ficheiro config.json a partir de config.example.json."
        )
    with FICHEIRO_CONFIGURACAO.open(encoding="utf-8") as ficheiro:
        return json.load(ficheiro)


def criar_ligacao():
    """Cria uma nova ligação à base de dados da despensa."""
    return mysql.connector.connect(**carregar_configuracao())
