import csv
import re
import unicodedata
from pathlib import Path

from database import criar_ligacao


def _chave(texto):
    texto = unicodedata.normalize("NFKD", texto or "")
    texto = "".join(letra for letra in texto if not unicodedata.combining(letra))
    texto = re.sub(r"[^a-z0-9]+", " ", texto.casefold())
    return " ".join(texto.split())


def _referencia_receita(texto):
    return (texto or "").strip().strip('"').strip()


def importar_receitas(caminho_receitas, caminho_ingredientes):
    """Substitui apenas receitas/ingredientes pelos dados dos dois CSV."""
    caminho_receitas = Path(caminho_receitas)
    caminho_ingredientes = Path(caminho_ingredientes)
    if not caminho_receitas.exists() or not caminho_ingredientes.exists():
        raise FileNotFoundError("Os dois ficheiros CSV devem existir na pasta dados.")

    with caminho_receitas.open(encoding="utf-8-sig", newline="") as ficheiro:
        receitas_csv = list(csv.DictReader(ficheiro))
    with caminho_ingredientes.open(encoding="utf-8-sig", newline="") as ficheiro:
        ingredientes_csv = list(csv.DictReader(ficheiro))

    ligacao = criar_ligacao()
    cursor = ligacao.cursor()
    try:
        ligacao.start_transaction()
        cursor.execute("DELETE FROM receita_ingrediente")
        cursor.execute("DELETE FROM receita")

        receitas_por_chave = {}
        for linha in receitas_csv:
            nome = linha.get("Nome da receita", "").strip()
            if not nome:
                continue
            cursor.execute(
                """
                INSERT INTO receita
                    (nome, categoria, preparacao, cozedura, serve,
                     instrucoes, notas, criada_em)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
                """,
                (
                    nome,
                    linha.get("Categoria", "").strip(),
                    linha.get("Preparação", "").strip(),
                    linha.get("Cozedura", "").strip(),
                    linha.get("Serve", "").strip(),
                    linha.get("Instruções", "").strip(),
                    linha.get("Notas", "").strip(),
                    linha.get("Criada em", "").strip(),
                ),
            )
            receitas_por_chave[_chave(nome)] = cursor.lastrowid

        cursor.execute("SELECT id, nome FROM produto")
        produtos_por_chave = {_chave(nome): id_produto for id_produto, nome in cursor.fetchall()}
        cursor.execute(
            "SELECT nome_ingrediente, produto_id FROM ingrediente_correspondencia"
        )
        correspondencias = {
            _chave(nome): id_produto for nome, id_produto in cursor.fetchall()
        }

        total_ingredientes = 0
        associados = 0
        referencias_desconhecidas = set()
        for linha in ingredientes_csv:
            referencia = _referencia_receita(linha.get("Receita", ""))
            if not referencia:
                continue
            id_receita = receitas_por_chave.get(_chave(referencia))
            if id_receita is None:
                referencias_desconhecidas.add(referencia)
                continue

            nome = linha.get("Nome Ingrediente", "").strip()
            if not nome:
                continue
            chave_ingrediente = _chave(nome)
            id_produto = correspondencias.get(chave_ingrediente)
            if id_produto is None:
                id_produto = produtos_por_chave.get(chave_ingrediente)
            associados += int(id_produto is not None)
            cursor.execute(
                """
                INSERT INTO receita_ingrediente
                    (receita_id, nome, quantidade, unidade, notas, produto_id)
                VALUES (%s, %s, %s, %s, %s, %s)
                """,
                (
                    id_receita,
                    nome,
                    linha.get("Quantidade", "").strip(),
                    linha.get("Unidade", "").strip(),
                    linha.get("Notas do Ingrediente", "").strip(),
                    id_produto,
                ),
            )
            total_ingredientes += 1

        ligacao.commit()
        return {
            "receitas": len(receitas_por_chave),
            "ingredientes": total_ingredientes,
            "associados": associados,
            "referencias_desconhecidas": sorted(referencias_desconhecidas),
        }
    except Exception:
        ligacao.rollback()
        raise
    finally:
        cursor.close()
        ligacao.close()
