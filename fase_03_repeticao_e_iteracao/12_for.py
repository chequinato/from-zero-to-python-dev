"""
FASE 03 | 12 - LOOP FOR
========================================================================

EM UMA FRASE: Percorre, item por item, qualquer coisa iterável.

CONCEITO
  For percorre qualquer coisa iterável
  (lista, tupla, string, dicionário, set, range...)

NESTE ARQUIVO
  1. Iterando sobre lista
  2. Iterando sobre string
  3. Iterando sobre tupla
  4. Iterando sobre dicionário
  5. Iterando sobre set
  6. For como acumulador (padrão usado)
  7. For com condicional dentro
  8. For aninhado
  9. Matriz (Lista de listas)
"""

# ----------------------------------------------------------------------
# 1. Iterando sobre lista
# ----------------------------------------------------------------------

frutas = ["maçã", "banana", "uva", "manga"]

for fruta in frutas:
    print(fruta)


# ----------------------------------------------------------------------
# 2. Iterando sobre string
# ----------------------------------------------------------------------

for letra in "Python":
    print(letra)


# ----------------------------------------------------------------------
# 3. Iterando sobre tupla
# ----------------------------------------------------------------------

coordenadas = (10, 20, 30)

for valor in coordenadas:
    print(valor)


# ----------------------------------------------------------------------
# 4. Iterando sobre dicionário
# ----------------------------------------------------------------------

cliente = {"nome": "Miguel", "idade": 30, "cidade": "Jundiaí"}

for chave in cliente:
    print(chave)

# Iterando sobre valores
for valor in cliente.values():
    print(valor)

# Iterando sobre chave e valor (mais comum)
for chave, valor in cliente.items():
    print(chave, valor)


# ----------------------------------------------------------------------
# 5. Iterando sobre set
# ----------------------------------------------------------------------

permissoes = {"ler", "escrever", "deletar"}
for permissao in permissoes:
    print(permissao)  # sem ordem garantida


# ----------------------------------------------------------------------
# 6. For como acumulador (padrão usado)
# ----------------------------------------------------------------------

numeros = [1, 2, 3, 4, 5]
total = 0

for numero in numeros:
    total += numero
print(f"Total: {total}")


# ----------------------------------------------------------------------
# 7. For com condicional dentro
# ----------------------------------------------------------------------

numeros = [1, 2, 3, 4, 5]

pares = []

for numero in numeros:
    if numero % 2 == 0:
        pares.append(numero)
print(f"Pares: {pares}")


# ----------------------------------------------------------------------
# 8. For aninhado
# ----------------------------------------------------------------------

times = ["Flamengo", "Palmeiras"]
jogadores = ["Miguel", "João", "Ana"]

for time in times:
    for jogador in jogadores:
        print(f"{jogador} jogou no {time}")


# ----------------------------------------------------------------------
# 9. Matriz (Lista de listas)
# ----------------------------------------------------------------------

matriz = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

for linha in matriz:
    for elemento in linha:
        print(elemento, end=" ")
    print()


# ----------------------------------------------------------------------
# REVISÃO RÁPIDA (tente responder antes de ler a resposta)
# ----------------------------------------------------------------------
# P: O que "for x in dicionario" percorre?
# R: As chaves. Para os dois, use .items().
#
# P: O que é um acumulador?
# R: Uma variável criada antes do loop que vai juntando o resultado a cada volta.
