"""
FASE 14 | 69 - REQUESTS
========================================================================

EM UMA FRASE: A biblioteca mais usada para fazer chamadas HTTP.

CONCEITO
  requests é a biblioteca mais usada em Python pra fazer chamadas HTTP — consumir APIs, enviar dados, baixar arquivos.
  Ela vem embrulhando toda a complexidade de sockets/conexão numa API simples de usar.

NESTE ARQUIVO
  1. Get básico
  2. Get com parâmetros na URL (query params)
  3. Post enviando JSON
  4. Tratando erro de conexão
  5. Sessions - reaproveitando conexão
"""

# Instalação: pip install requests


# ----------------------------------------------------------------------
# 1. Get básico
# ----------------------------------------------------------------------

import requests

resposta = requests.get("https://jsonplaceholder.typicode.com/users")

print(resposta.status_code) # 200
print(resposta.text[:100]) # [:100] só para não encher a tela | corpo da resposta como string
print(resposta.json()[0])  # json() → corpo da resposta já convertido pra dict/list


# ----------------------------------------------------------------------
# 2. Get com parâmetros na URL (query params)
# ----------------------------------------------------------------------

# em vez de montar a string na mão, passa um dict em "params"
resposta = requests.get("https://jsonplaceholder.typicode.com/users",
                        params={"id": 1, "username": "Bret"})

# vira: https://jsonplaceholder.typicode.com/users?id=1&username=Bret

print(resposta.url) # mostra a URL final montada


# ----------------------------------------------------------------------
# 3. Post enviando JSON
# ----------------------------------------------------------------------

novo_usuario = {"nome": "Ana", "idade": 35}

resposta = requests.post("https://jsonplaceholder.typicode.com/users", json=novo_usuario)
# "json=" já serializa o dict e seta o header Content-Type certo

print(resposta.status_code) # 201
print(resposta.json())  # resposta da API, geralmente o recurso criado


# ----------------------------------------------------------------------
# 4. Tratando erro de conexão
# ----------------------------------------------------------------------

try:
    resposta = requests.get("https://jsonplaceholder.typicode.com/users", timeout=5)
    resposta.raise_for_status() # lança erro se status for 4xx/5xx

except requests.exceptions.Timeout:
    print("A API demorou mais pra responder")

except requests.exceptions.ConnectionError:
    print("Não consegui conectar na API")

except requests.exceptions.HTTPError as erro:
    print(f"Erro HTTP: {erro}")


# ----------------------------------------------------------------------
# 5. Sessions - reaproveitando conexão
# ----------------------------------------------------------------------

sessao = requests.Session()
sessao.headers.update({"Authorization": "Bearer meu_token"})

# agora toda requisição feita com "sessao" já manda esse header automaticamente
resposta = sessao.get("https://jsonplaceholder.typicode.com/users")
print(resposta.request.headers["Authorization"]) # Bearer meu_token


# ----------------------------------------------------------------------
# REVISÃO RÁPIDA (tente responder antes de ler a resposta)
# ----------------------------------------------------------------------
# P: Como enviar JSON em um POST?
# R: requests.post(url, json=dados)
#
# P: Para que serve uma Session?
# R: Reaproveita a conexão e os headers entre as chamadas.
