# Despensa e Stock de Alimentos

## Outros projetos

- [Lua & Mudanças](lua-e-mudancas/) — diário astrológico privado em HTML, CSS e JavaScript; os dados de cada utilizador ficam apenas no respetivo navegador.

Aplicação didática em Python com interface Tkinter e base de dados MySQL.

## Funcionalidades

- Criar, listar, atualizar e eliminar produtos.
- Organizar produtos por famílias.
- Registar entradas e consumos de stock.
- Impedir consumos superiores ao stock disponível.
- Destacar produtos com stock baixo.
- Gerar automaticamente a lista de compras.
- Guardar o histórico de movimentos.
- Importar receitas e ingredientes a partir de CSV.
- Consultar instruções e correspondências com a despensa.
- Associar manualmente nomes de ingredientes aos produtos da despensa.
- Manter essas associações quando os CSV são novamente importados.

## Preparação

1. Iniciar Apache e MySQL no Laragon.
2. Abrir o phpMyAdmin.
3. Importar um dos ficheiros SQL:
   - `despensa.sql`: estrutura vazia com as famílias iniciais.
   - `despensa_github.sql`: estrutura e dados de demonstração.
4. Copiar `config.example.json` para `config.json` e preencher nesse novo
   ficheiro os dados da ligação MySQL. O `config.json` não é publicado.
5. Instalar a dependência:

   ```text
   pip install -r requirements.txt
   ```

6. Executar `main.py` no PyCharm.

## Estrutura

- `main.py`: interface e controlos da aplicação.
- `database.py`: ligação ao MySQL.
- `familia_repository.py`: operações das famílias.
- `produto_repository.py`: produtos, stock e lista de compras.
- `receita_repository.py`: consultas de receitas e ingredientes.
- `importador_receitas.py`: importação dos dois ficheiros CSV.
- `dados/`: ficheiros CSV usados pela área de receitas.
- `despensa.sql`: base de dados, tabelas, vista e dados iniciais.
- `despensa_github.sql`: cópia da estrutura com os dados de demonstração.

## Publicação no GitHub

O ficheiro `.gitignore` exclui o ambiente virtual, as configurações locais
do PyCharm e ficheiros temporários. Não devem ser publicados dados pessoais,
fotografias de faturas ou palavras-passe reais.
