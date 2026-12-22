"""
FASE 12 | 62 - VARIÁVEIS DE AMBIENTE
========================================================================

EM UMA FRASE: Configurações que vivem no sistema, não no código.

CONCEITO
  Variáveis de ambiente são valores que vivem no sistema operacional,
  não dentro do seu código nem só num arquivo .env.
  O .env + python-dotenv é só uma forma prática de carregar essas variáveis pro ambiente durante o desenvolvimento
  mas em produção (servidor, AWS, Docker), elas geralmente já são setadas direto no sistema.

  O Python acessa isso tudo do mesmo jeito: com os.environ ou os.getenv.

NESTE ARQUIVO
  1. Definindo uma variável de ambiente
  2. Forma 1 - os.getenv(): devolve o valor ou None (ou um padrão, se informado)
  3. Forma 2 - os.environ.get(): na prática, igual ao getenv()
  4. Forma 3 - os.environ[]: dá KeyError se não existir
"""

# ----------------------------------------------------------------------
# 1. Definindo uma variável de ambiente
# ----------------------------------------------------------------------

# Setando uma variável de ambiente direto no terminal sem .env:
# CMD (Windows):         set MINHA_VARIAVEL=valor123
# PowerShell (Windows):  $env:MINHA_VARIAVEL = "valor123"
# Linux/Mac:             export MINHA_VARIAVEL=valor123
# Isso só vale para aquela sessão do terminal.

import os

# Também dá para definir pelo Python (vale só enquanto o programa roda).
# Fazemos isso aqui para o exemplo funcionar sem configurar nada:
os.environ["MINHA_VARIAVEL"] = "valor123"


# ----------------------------------------------------------------------
# 2. Forma 1 - os.getenv(): devolve o valor ou None (ou um padrão, se informado)
# ----------------------------------------------------------------------

valor = os.getenv("MINHA_VARIAVEL")
print(valor)  # valor123


# ----------------------------------------------------------------------
# 3. Forma 2 - os.environ.get(): na prática, igual ao getenv()
# ----------------------------------------------------------------------

valor2 = os.environ.get("MINHA_VARIAVEL2")
print(valor2)  # None → essa variável não existe


# ----------------------------------------------------------------------
# 4. Forma 3 - os.environ[]: dá KeyError se não existir
# ----------------------------------------------------------------------

valor3 = os.environ["MINHA_VARIAVEL"]
print(valor3)  # valor123


# ----------------------------------------------------------------------
# REVISÃO RÁPIDA (tente responder antes de ler a resposta)
# ----------------------------------------------------------------------
# P: Qual a diferença entre os.getenv("X") e os.environ["X"]?
# R: Se X não existir, getenv devolve None e environ[] dá KeyError.
#
# P: De que tipo é o valor?
# R: Sempre str.
