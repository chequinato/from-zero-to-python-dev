"""
FASE 11 | 54 - CSV
========================================================================

EM UMA FRASE: Ler e gravar dados em formato de planilha.

CONCEITO
  CSV - Arquivo de texto onde cada linha é um registro e os valores são
  separados por vírgula ou ;. É o formato mais comum para planilhas e exportação
  de dados.

  - csv.writer()     → escreve cada linha a partir de uma LISTA
  - csv.reader()     → lê cada linha como LISTA
  - csv.DictWriter() → escreve cada linha a partir de um DICIONÁRIO
  - csv.DictReader() → lê cada linha como DICIONÁRIO (usa o cabeçalho como chave)

NESTE ARQUIVO
  1. Escrevendo um CSV com writer
  2. Lendo um CSV com reader
  3. Escrevendo com DictWriter
  4. Lendo com DictReader
  5. Cuidado: tudo vem como texto
"""

import csv
from pathlib import Path

PASTA = Path("arquivos_exemplo")   # essa pasta está no .gitignore
PASTA.mkdir(exist_ok=True)
CAMINHO = PASTA / "usuarios.csv"


# ----------------------------------------------------------------------
# 1. Escrevendo um CSV com writer
# ----------------------------------------------------------------------

# newline="" evita linhas em branco extras no Windows
with open(CAMINHO, "w", newline="", encoding="utf-8") as arquivo:
    writer = csv.writer(arquivo)
    writer.writerow(["nome", "idade", "cidade"])   # cabeçalho
    writer.writerow(["Miguel", 30, "Jundiaí"])


# ----------------------------------------------------------------------
# 2. Lendo um CSV com reader
# ----------------------------------------------------------------------

# Cada linha vira uma LISTA → acessa por posição
with open(CAMINHO, "r", newline="", encoding="utf-8") as arquivo:
    reader = csv.reader(arquivo)
    next(reader)   # pula o cabeçalho
    for linha in reader:
        print(linha)      # ['Miguel', '30', 'Jundiaí']
        print(linha[0])   # Miguel


# ----------------------------------------------------------------------
# 3. Escrevendo com DictWriter
# ----------------------------------------------------------------------

campos = ["nome", "idade", "cidade"]

usuarios = [
    {"nome": "Miguel", "idade": 30, "cidade": "Jundiaí"},
    {"nome": "Ana",    "idade": 28, "cidade": "Campinas"},
]

with open(CAMINHO, "w", newline="", encoding="utf-8") as arquivo:
    writer = csv.DictWriter(arquivo, fieldnames=campos)
    writer.writeheader()          # escreve o cabeçalho
    writer.writerows(usuarios)    # writerowS → lista inteira | writerow → um só


# ----------------------------------------------------------------------
# 4. Lendo com DictReader
# ----------------------------------------------------------------------

# Cada linha vira um DICIONÁRIO → acessa pelo nome da coluna
with open(CAMINHO, "r", newline="", encoding="utf-8") as arquivo:
    reader = csv.DictReader(arquivo)
    for linha in reader:
        print(linha["nome"], linha["idade"], linha["cidade"])


# ----------------------------------------------------------------------
# 5. Cuidado: tudo vem como texto
# ----------------------------------------------------------------------

# CSV não guarda tipo. A idade volta como "30" (str), não 30 (int)
idade = int(linha["idade"])
print(idade + 1)   # 29


# ----------------------------------------------------------------------
# REVISÃO RÁPIDA (tente responder antes de ler a resposta)
# ----------------------------------------------------------------------
# P: Qual a diferença entre reader e DictReader?
# R: reader entrega listas; DictReader entrega dicionários.
#
# P: De que tipo são os valores lidos?
# R: Sempre str. Números precisam ser convertidos.
