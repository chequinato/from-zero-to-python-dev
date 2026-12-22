"""
FASE 16 | 75 - CRUD COM SQLITE
========================================================================

EM UMA FRASE: Criar, ler, atualizar e deletar em um banco local.

CONCEITO
  sqlite3 já vem embutido no Python — não precisa instalar nada.
  Ele cria um banco de dados inteiro dentro de um arquivo só (.db), perfeito pra estudar e pra projetos pequenos/médios sem precisar de servidor de banco separado.
  CRUD = Create, Read, Update, Delete — as 4 operações básicas que qualquer sistema faz num banco.

NESTE ARQUIVO
  1. Conectando e criando tabela
  2. Create - inserindo dados
  3. Read - consultando dados
  4. Update - atualizando dados
  5. Delete - removendo dados
  6. Jeito seguro usando with
"""

# ----------------------------------------------------------------------
# 1. Conectando e criando tabela
# ----------------------------------------------------------------------

import sqlite3

# conecta (se o arquivo não existir, ele CRIA na hora)
conexao = sqlite3.connect('banco.db')
cursor = conexao.cursor() # cursor é quem executa os comandos SQL

cursor.execute("""
    CREATE TABLE IF NOT EXISTS produtos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT NOT NULL,
        preco REAL NOT NULL,
        estoque INTEGER NOT NULL
    )
""")

conexao.commit() # commit = grava as mudanças de verdade no arquivo


# ----------------------------------------------------------------------
# 2. Create - inserindo dados
# ----------------------------------------------------------------------

# nunca concatenar string direto, pois abre brecha para SQL injection
# Usa "?" como placeholder e passa os valores numa tupla

cursor.execute(
    "INSERT INTO produtos (nome, preco, estoque) VALUES (?, ?, ?)",
    ("Teclado", 250.90, 15)
)

conexao.commit()
id_produto = cursor.lastrowid # pega o id do último registro inserido
print(f"Produto inserido com id {id_produto}")


# ----------------------------------------------------------------------
# 3. Read - consultando dados
# ----------------------------------------------------------------------

cursor.execute("SELECT * FROM produtos")
todos = cursor.fetchall() # lista de tuplas: [(1, 'Teclado', 250.9, 15), ...]
print(todos)

cursor.execute("SELECT * FROM produtos WHERE id = ?", (id_produto,))
um_produto = cursor.fetchone() # traz só um resultado (ou None)
print(um_produto)


# ----------------------------------------------------------------------
# 4. Update - atualizando dados
# ----------------------------------------------------------------------

cursor.execute("UPDATE produtos SET estoque = ? WHERE id = ?", (10, id_produto))

conexao.commit()
print(f"{cursor.rowcount} linha(s) atualizada(s)") # rowcount retorna as linhas afetadas pelo comando


# ----------------------------------------------------------------------
# 5. Delete - removendo dados
# ----------------------------------------------------------------------

cursor.execute("DELETE FROM produtos WHERE id = ?", (id_produto,))
conexao.commit()
print(f"{cursor.rowcount} linha(s) deletada(s)")

conexao.close() # só fecha no final: depois disso o cursor não funciona mais


# ----------------------------------------------------------------------
# 6. Jeito seguro usando with
# ----------------------------------------------------------------------

# ATENÇÃO: o "with conexao" do sqlite3 faz commit (ou rollback se der erro),
# mas NÃO fecha a conexão. Para fechar sozinho, use o closing().

from contextlib import closing

with closing(sqlite3.connect('banco.db')) as conexao: # fecha ao sair
    with conexao: # commit se deu certo, rollback se deu erro
        conexao.execute(
            "INSERT INTO produtos (nome, preco, estoque) VALUES (?, ?, ?)",
            ("Mouse", 70.0, 30)
        )
        conexao.execute("DELETE FROM produtos WHERE nome = ?", ("Mouse",))

    print(conexao.execute("SELECT * FROM produtos").fetchall()) # []


# ----------------------------------------------------------------------
# REVISÃO RÁPIDA (tente responder antes de ler a resposta)
# ----------------------------------------------------------------------
# P: Por que usar ? em vez de montar o SQL com f-string?
# R: Para evitar SQL injection.
#
# P: O que acontece sem o commit()?
# R: As alterações não são gravadas.
