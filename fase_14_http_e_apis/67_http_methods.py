"""
FASE 14 | 67 - MÉTODOS HTTP
========================================================================

EM UMA FRASE: O verbo diz à API o que você quer fazer.

CONCEITO
  HTTP methods (ou "verbos") indicam qual ação você quer fazer numa API.
  Cada um tem uma intenção específica, e usar o verbo errado é um erro comum de quem tá começando com APIs.

  GET - buscar/ler dados (buscar lista de usuários)
  POST - criar novo recurso (criar novo usuário)
  PUT - atualizar um recurso inteiro (substituir todos os dados de um usuário)
  PATCH - atualizar parte de um recurso (mudar só o email de um usuário)
  DELETE - remover um recurso (deletar um usuário)

  idempotência - Um método é "idempotente" quando chamar ele várias vezes seguidas dá o mesmo resultado que chamar uma vez.

  GET, PUT, DELETE → idempotentes
  Chamar DELETE /usuario/5 uma vez ou 10 vezes = mesmo resultado (usuário deletado)

  POST → NÃO é idempotente
  Chamar POST /usuario 3 vezes = cria 3 usuários diferentes!

NESTE ARQUIVO
  1. GET - buscar dados
  2. POST - criar dado novo
  3. PUT - atualizar tudo
  4. PATCH - atualizar só um campo
  5. DELETE - remover
"""

import requests

# jsonplaceholder é uma API pública de testes: responde de verdade,
# mas só FINGE criar/alterar/deletar (nada é salvo lá)


# ----------------------------------------------------------------------
# 1. GET - buscar dados
# ----------------------------------------------------------------------

resposta = requests.get('https://jsonplaceholder.typicode.com/users')
print(resposta.status_code) # 200


# ----------------------------------------------------------------------
# 2. POST - criar dado novo
# ----------------------------------------------------------------------

resposta = requests.post('https://jsonplaceholder.typicode.com/users', json={'nome': 'Ana'})
print(resposta.status_code) # 201 → criado


# ----------------------------------------------------------------------
# 3. PUT - atualizar tudo
# ----------------------------------------------------------------------

resposta = requests.put('https://jsonplaceholder.typicode.com/users/1', json={'nome': 'Ana', 'idade': 35})
print(resposta.json())


# ----------------------------------------------------------------------
# 4. PATCH - atualizar só um campo
# ----------------------------------------------------------------------

resposta = requests.patch('https://jsonplaceholder.typicode.com/users/1', json={'idade': 36})
print(resposta.json()) # note que os outros campos continuam lá


# ----------------------------------------------------------------------
# 5. DELETE - remover
# ----------------------------------------------------------------------

resposta = requests.delete('https://jsonplaceholder.typicode.com/users/1')
print(resposta.status_code) # 200

# Isso importa pois toda API REST segue essa lógica dos verbos.


# ----------------------------------------------------------------------
# REVISÃO RÁPIDA (tente responder antes de ler a resposta)
# ----------------------------------------------------------------------
# P: Qual a diferença entre PUT e PATCH?
# R: PUT substitui o recurso inteiro; PATCH muda só uma parte.
#
# P: O que é ser idempotente?
# R: Repetir a chamada deixa o mesmo resultado. GET, PUT e DELETE são; POST não.
