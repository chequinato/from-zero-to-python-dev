"""
FASE 03 | 13 - LOOP WHILE
========================================================================

EM UMA FRASE: Repete enquanto a condição for verdadeira.

CONCEITO
  While executa enquanto a condição for True
  Use quando NÃO sabe quantas vezes vai repetir

NESTE ARQUIVO
  1. While básico
  2. While com condição composta
  3. While com flag (booleano de controle)
  4. While para validar entrada do usuário
  5. While com else
  6. Cuidado: loop infinito
  7. For vs While: quando usar cada um?
"""

# ----------------------------------------------------------------------
# 1. While básico
# ----------------------------------------------------------------------

contador = 0

while contador < 5:
    print(contador)
    contador +=1 # SEMPRE lembre de atualizar a condição!
# Saída: 0 1 2 3 4


# ----------------------------------------------------------------------
# 2. While com condição composta
# ----------------------------------------------------------------------

saldo = 1000
gasto = 0

while saldo > 0 and gasto < 800:
    saldo -= 100
    gasto += 100
    print(f"Saldo: {saldo}, Gasto: {gasto} " )


# ----------------------------------------------------------------------
# 3. While com flag (booleano de controle)
# ----------------------------------------------------------------------

rodando = True
tentativas = 0

while rodando:
    tentativas += 1
    print(f"Tentativas: {tentativas}")
    if tentativas >= 3:
        rodando = False

print("Encerrado")


# ----------------------------------------------------------------------
# 4. While para validar entrada do usuário
# ----------------------------------------------------------------------

# (simulando sem input() real)

senhas_testadas = ["errada", "errada", "correta"]
indice = 0
senha_correta = "correta"

while True:
    senha = senhas_testadas[indice]
    indice += 1
    if senha == senha_correta:
        print("Senha correta")
        break
    print("Senha incorreta")  # só chega aqui se não deu break


# ----------------------------------------------------------------------
# 5. While com else
# ----------------------------------------------------------------------

# else executa quando o while termina NORMALMENTE (sem break)

contador = 0

while contador < 3:
    print(contador)
    contador += 1
else:
    print("While terminou")


# ----------------------------------------------------------------------
# 6. Cuidado: loop infinito
# ----------------------------------------------------------------------

# Nunca faça isso sem um break:
# while True:
#     print("isso nunca para!")

# Correto: while True com break controlado
tentativas = 0
max_tentativas = 3

while True:
    tentativas += 1
    print(f"Processando... tentativa {tentativas}")
    if tentativas >= max_tentativas:
        print("Máximo de tentativas atingido")
        break


# ----------------------------------------------------------------------
# 7. For vs While: quando usar cada um?
# ----------------------------------------------------------------------

# For  → quando SABE quantas vezes vai repetir (percorrer lista, range)
# While → quando NÃO SABE (aguardar resposta, tentar até funcionar)


# ----------------------------------------------------------------------
# REVISÃO RÁPIDA (tente responder antes de ler a resposta)
# ----------------------------------------------------------------------
# P: Quando usar while em vez de for?
# R: Quando você não sabe quantas vezes vai repetir.
#
# P: O que causa um loop infinito?
# R: A condição nunca virar False (ex.: esquecer de atualizar o contador) e não haver break.
