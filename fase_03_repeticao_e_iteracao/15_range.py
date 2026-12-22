"""
FASE 03 | 15 - RANGE
========================================================================

EM UMA FRASE: Gera uma sequência de números sem criar a lista inteira na memória.

CONCEITO
  range() gera uma sequência de números
  range(stop)
  range(start, stop)
  range(start, stop, step)

NESTE ARQUIVO
  1. range(stop) → de 0 até stop-1
  2. range(start, stop)
  3. range(start, stop, step)
  4. Range decrescente
  5. Range não é uma lista, mas pode virar uma
  6. len() e in com range
  7. Usos práticos
"""

# ----------------------------------------------------------------------
# 1. range(stop) → de 0 até stop-1
# ----------------------------------------------------------------------

for i in range(5):
    print(i)  # 0 1 2 3 4


# ----------------------------------------------------------------------
# 2. range(start, stop)
# ----------------------------------------------------------------------

for i in range(1, 6):
    print(i)  # 1 2 3 4 5


# ----------------------------------------------------------------------
# 3. range(start, stop, step)
# ----------------------------------------------------------------------

for i in range(0, 20, 2):
    print(i)  # 0 2 4 6 8 10 12 14 16 18

for i in range(0, 11, 5):
    print(i)  # 0 5 10


# ----------------------------------------------------------------------
# 4. Range decrescente
# ----------------------------------------------------------------------

for i in range(10, 0, -1):
    print(i)  # 10 9 8 7 6 5 4 3 2 1

for i in range(5, -1, -1):
    print(i)  # 5 4 3 2 1 0


# ----------------------------------------------------------------------
# 5. Range não é uma lista, mas pode virar uma
# ----------------------------------------------------------------------

sequencia = range(10)
print(sequencia)
print(list(range(10)))
print(type(range(10)))


# ----------------------------------------------------------------------
# 6. len() e in com range
# ----------------------------------------------------------------------

r = range(1, 101)
print(len(r))        # 100
print(50 in r)       # True
print(101 in r)      # False


# ----------------------------------------------------------------------
# 7. Usos práticos
# ----------------------------------------------------------------------

# Repetir N vezes sem usar a variável

for _ in range(3):
    print("Repetindo...")

# Criar lista de numeros
quadrados = []
for i in range(1, 6):
    quadrados.append(i ** 2)
print(quadrados)

# Percorrer lista pelo índice
frutas = ["maçã", "banana", "uva"]
for i in range(len(frutas)):
    print(f"[{i}] {frutas[i]}")

# Tabuada
numero = 7
for i in range(1, 11):
    print(f"{numero} x {i} = {numero * i}")

# Somando com range
total = sum(range(1, 101))  # soma de 1 a 100
print(total)  # 5050


# ----------------------------------------------------------------------
# REVISÃO RÁPIDA (tente responder antes de ler a resposta)
# ----------------------------------------------------------------------
# P: range(1, 5) inclui o 5?
# R: Não. O fim nunca entra: 1, 2, 3, 4.
#
# P: Como contar de trás para frente?
# R: Com passo negativo: range(10, 0, -1).
