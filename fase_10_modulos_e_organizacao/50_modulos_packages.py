"""
FASE 10 | 50 - MÓDULOS E PACKAGES
========================================================================

EM UMA FRASE: Módulo é um arquivo .py; package é uma pasta de módulos.

CONCEITO
  Módulo  = qualquer arquivo .py
  Package = pasta com __init__.py

NESTE ARQUIVO
  1. Módulo próprio
  2. Package (pacote)
  3. __init__.py
  4. Importando de packages
  5. Exemplo prático completo
  6. Atributos de módulo
  7. Recarregando módulo
"""

# ----------------------------------------------------------------------
# 1. Módulo próprio
# ----------------------------------------------------------------------

# Imagine que você tem essa estrutura:
#
# projeto/
# ├── main.py
# └── utils.py

# --- utils.py ---
# def somar(a, b):
#     return a + b
#
# def formatar_preco(valor):
#     return f"R${valor:.2f}"
#
# PI = 3.14159

# --- main.py ---
# import utils
# print(utils.somar(10, 5))         # 15
# print(utils.formatar_preco(99.9)) # R$99.90
# print(utils.PI)                   # 3.14159

# Ou com from:
# from utils import somar, formatar_preco
# print(somar(10, 5))


# ----------------------------------------------------------------------
# 2. Package (pacote)
# ----------------------------------------------------------------------

# Package = pasta com __init__.py dentro
# Permite organizar módulos em grupos

# Estrutura de um projeto real:
#
# meu_projeto/
# ├── main.py
# └── app/
#     ├── __init__.py          ← transforma a pasta em package
#     ├── services/
#     │   ├── __init__.py
#     │   ├── usuario_service.py
#     │   └── email_service.py
#     ├── models/
#     │   ├── __init__.py
#     │   └── usuario.py
#     └── utils/
#         ├── __init__.py
#         └── formatadores.py


# ----------------------------------------------------------------------
# 3. __init__.py
# ----------------------------------------------------------------------

# __init__.py pode estar vazio (só marca como package)
# ou pode expor o que o package oferece

# --- app/models/__init__.py ---
# from .usuario import Usuario
# from .produto import Produto
#
# Agora de fora você faz:
# from app.models import Usuario   (em vez de app.models.usuario)

# --- app/services/__init__.py ---
# from .usuario_service import UsuarioService
# from .email_service import EmailService


# ----------------------------------------------------------------------
# 4. Importando de packages
# ----------------------------------------------------------------------


# Importação absoluta (recomendada)
# from app.services.usuario_service import UsuarioService
# from app.models.usuario import Usuario

# Importação relativa (dentro do package)
# Em usuario_service.py:
# from ..models.usuario import Usuario   # sobe um nível, entra em models


# ----------------------------------------------------------------------
# 5. Exemplo prático completo
# ----------------------------------------------------------------------


# Estrutura:
# financeiro/
# ├── __init__.py
# ├── calculos.py
# ├── formatadores.py
# └── validadores.py

# --- financeiro/calculos.py ---
# def calcular_juros(principal, taxa, periodo):
#     return principal * (1 + taxa) ** periodo
#
# def calcular_desconto(preco, percentual):
#     return preco * (1 - percentual / 100)

# --- financeiro/formatadores.py ---
# def formatar_moeda(valor):
#     return f"R${valor:,.2f}"
#
# def formatar_percentual(valor):
#     return f"{valor:.1f}%"

# --- financeiro/__init__.py ---
# from .calculos import calcular_juros, calcular_desconto
# from .formatadores import formatar_moeda, formatar_percentual

# --- main.py ---
# import financeiro
# resultado = financeiro.calcular_juros(1000, 0.05, 12)
# print(financeiro.formatar_moeda(resultado))
#
# Ou:
# from financeiro import calcular_juros, formatar_moeda
# print(formatar_moeda(calcular_juros(1000, 0.05, 12)))


# ----------------------------------------------------------------------
# 6. Atributos de módulo
# ----------------------------------------------------------------------

import math

print(math.__name__)   # math → nome do módulo
print(dir(math))       # lista tudo que o módulo oferece

# Descobrindo o que um módulo tem
import json
print(json.__file__)   # caminho do arquivo .py (módulos built-in em C, como math, podem não ter)

atributos = [a for a in dir(json) if not a.startswith("_")]
print(atributos)   # ['JSONDecodeError', 'JSONDecoder', 'dumps', 'loads'...]


# ----------------------------------------------------------------------
# 7. Recarregando módulo
# ----------------------------------------------------------------------

# Python cacheia módulos no sys.modules
# Se modificar o arquivo, precisa recarregar
import importlib

importlib.reload(json)   # força recarregar (raro na prática)


# ----------------------------------------------------------------------
# REVISÃO RÁPIDA (tente responder antes de ler a resposta)
# ----------------------------------------------------------------------
# P: Para que serve o __init__.py?
# R: Marca a pasta como package e pode expor o que ela oferece.
#
# P: O que o ponto significa em "from .usuario import X"?
# R: Import relativo: procura dentro do mesmo package.
