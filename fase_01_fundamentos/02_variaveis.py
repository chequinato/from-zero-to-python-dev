"""
FASE 01 | 02 - VARIÁVEIS
========================================================================

EM UMA FRASE: Variável é um nome que aponta para um valor na memória.

NESTE ARQUIVO
  1. Criando variáveis
  2. A variável pode mudar de valor a qualquer momento
  3. Múltiplas atribuições na mesma linha
  4. Trocar valores entre variáveis (swap)
  5. Atribuição do mesmo valor para múltiplas variáveis
  6. Constantes
  7. Boas práticas de nomenclatura
  8. Variáveis com _ no início (convenção)
  9. Deletando uma variável
"""

# ----------------------------------------------------------------------
# 1. Criando variáveis
# ----------------------------------------------------------------------

nome = "Miguel"
idade = 30
preco = 30.90
ativo = True


# ----------------------------------------------------------------------
# 2. A variável pode mudar de valor a qualquer momento
# ----------------------------------------------------------------------

contador = 10
print(contador)

contador = contador + 1
print(contador)


# ----------------------------------------------------------------------
# 3. Múltiplas atribuições na mesma linha
# ----------------------------------------------------------------------

x, y, z = 1, 2, 3
print(x, y, z)


# ----------------------------------------------------------------------
# 4. Trocar valores entre variáveis (swap)
# ----------------------------------------------------------------------

a = "primeiro"
b = "segundo"
a, b = b, a

print(a)
print(b)


# ----------------------------------------------------------------------
# 5. Atribuição do mesmo valor para múltiplas variáveis
# ----------------------------------------------------------------------

largura = altura = profundidade = 0
print(largura, altura, profundidade)

largura, altura, profundidade = 0, 0, 0
print(largura, altura, profundidade)


# ----------------------------------------------------------------------
# 6. Constantes
# ----------------------------------------------------------------------

# Python não tem constante de verdade, mas a convenção é MAIÚSCULAS

NOME_EMPRESA = "AWS Corp"
MAX_USUARIOS = 1000
PI = 3.14159

print(NOME_EMPRESA)
print(MAX_USUARIOS)
print(PI)


# ----------------------------------------------------------------------
# 7. Boas práticas de nomenclatura
# ----------------------------------------------------------------------

# snake_case → padrão Python
nome_completo = "Miguel Chequinato"
print(nome_completo)

total_de_itens = 10
print(total_de_itens)

preco_unitario = 5.90
print(preco_unitario)

# evitando:
# NomeCompleto = "Miguel"  → isso é PascalCase, usado para classes
# nomecompleto = "Miguel"  → difícil de ler
# nc = "Miguel"            → sem significado


# ----------------------------------------------------------------------
# 8. Variáveis com _ no início (convenção)
# ----------------------------------------------------------------------

_variavel_interna = "uso interno do módulo" # sinal de "não use fora daqui"
__variavel_privada = "privada na classe"  # veremos em OOP


# ----------------------------------------------------------------------
# 9. Deletando uma variável
# ----------------------------------------------------------------------

temporario = "Só preciso por um momento"
print(temporario)
del temporario

# Depois do del a variável não existe mais → NameError
try:
    print(temporario)
except NameError as erro:
    print(erro)  # name 'temporario' is not defined


# ----------------------------------------------------------------------
# REVISÃO RÁPIDA (tente responder antes de ler a resposta)
# ----------------------------------------------------------------------
# P: Como trocar o valor de duas variáveis sem usar uma terceira?
# R: a, b = b, a
#
# P: Python tem constante de verdade?
# R: Não. Usamos MAIÚSCULAS como combinado entre programadores.
