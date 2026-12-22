"""
FASE 03 | 17 - ZIP
========================================================================

EM UMA FRASE: Junta duas ou mais coleções em pares.

CONCEITO
  zip() combina dois ou mais iteráveis em pares
  Para quando precisa percorrer múltiplas listas ao mesmo tempo

NESTE ARQUIVO
  1. Básico
  2. Zip retorna tuplas
  3. Zip com 3 listas
  4. Zip para no menor iterável
  5. zip_longest → usa o maior (preenche com None)
  6. Criando dicionário com zip
  7. Descompactando zip com *
  8. Usos práticos
"""

# ----------------------------------------------------------------------
# 1. Básico
# ----------------------------------------------------------------------

nomes = ["Miguel", "João", "Ana"]
idades = [30, 25, 28]

for nome, idade in zip(nomes, idades):
    print(f"{nome} tem {idade} anos")


# ----------------------------------------------------------------------
# 2. Zip retorna tuplas
# ----------------------------------------------------------------------

for par in zip(nomes, idades):
    print(par)
# ('Miguel', 30)
# ('João', 25)
# ('Ana', 28)


# ----------------------------------------------------------------------
# 3. Zip com 3 listas
# ----------------------------------------------------------------------

nomes = ["Miguel", "João", "Ana"]
idades = [30, 25, 28]
cidades = ["Jundiaí", "São Paulo", "Campinas"]

for nome, idade, cidade in zip(nomes, idades, cidades):
    print(f"{nome}, {idade} anos, mora em {cidade}")


# ----------------------------------------------------------------------
# 4. Zip para no menor iterável
# ----------------------------------------------------------------------

nomes = ["Miguel", "João", "Ana", "Carlos"]
idades = [30, 25, 28]  # só 3 idades

for nome, idade in zip(nomes, idades):
    print(f"{nome}: {idade}")
# Carlos é ignorado pois não tem idade correspondente


# ----------------------------------------------------------------------
# 5. zip_longest → usa o maior (preenche com None)
# ----------------------------------------------------------------------

from itertools import zip_longest

for nome, idade in zip_longest(nomes, idades, fillvalue="N/A"):
    print(f"{nome}: {idade}")
# Carlos: N/A


# ----------------------------------------------------------------------
# 6. Criando dicionário com zip
# ----------------------------------------------------------------------

chaves = ["nome", "idade", "cidade"]
valores = ["Miguel", 30, "Jundiaí"]

dicionario = dict(zip(chaves, valores))
print(dicionario)
# {'nome': 'Miguel', 'idade': 30, 'cidade': 'Jundiaí'}


# ----------------------------------------------------------------------
# 7. Descompactando zip com *
# ----------------------------------------------------------------------

pares = [("Miguel", 30), ("João", 25), ("Ana", 28)]
nomes, idades = zip(*pares)
print(nomes)   # ('Miguel', 'João', 'Ana')
print(idades)  # (30, 25, 28)


# ----------------------------------------------------------------------
# 8. Usos práticos
# ----------------------------------------------------------------------

# Comparando duas listas
esperados = [10, 20, 30, 40]
resultados = [10, 21, 30, 39]

for i, (esperado, resultado) in enumerate(zip(esperados, resultados)):
    if esperado != resultado:
        print(f"Divergência no índice {i}: esperado {esperado}, obtido {resultado}")

# Calculando total por produto
produtos = ["Notebook", "Mouse", "Teclado"]
precos = [3500, 150, 250]
quantidades = [2, 5, 3]

for produto, preco, qtd in zip(produtos, precos, quantidades):
    total = preco * qtd
    print(f"{produto}: {qtd}x R${preco} = R${total}")


# ----------------------------------------------------------------------
# REVISÃO RÁPIDA (tente responder antes de ler a resposta)
# ----------------------------------------------------------------------
# P: E se os tamanhos forem diferentes?
# R: Para na menor. Para ir até a maior, use itertools.zip_longest.
#
# P: Como criar um dicionário com duas listas?
# R: dict(zip(chaves, valores))
