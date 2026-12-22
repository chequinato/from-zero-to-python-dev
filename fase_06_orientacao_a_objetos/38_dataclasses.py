"""
FASE 06 | 38 - DATACLASSES
========================================================================

EM UMA FRASE: Geram sozinhas o código repetitivo de classes que guardam dados.

CONCEITO
  @dataclass gera automaticamente __init__, __repr__, __eq__
  Ideal para classes que só guardam dados

NESTE ARQUIVO
  1. Sem dataclass (verboso)
  2. Com dataclass (muito mais simples)
  3. Valores padrão
  4. Campos mutáveis (field)
  5. Métodos em dataclass
  6. Dataclass imutável (frozen)
  7. Ordenação automática (order=True)
  8. Quando usar dataclass
"""

from dataclasses import dataclass, field


# ----------------------------------------------------------------------
# 1. Sem dataclass (verboso)
# ----------------------------------------------------------------------

class PontoTradicional:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __repr__(self):
        return f"PontoTradicional(x={self.x}, y={self.y})"

    def __eq__(self, other):
        return self.x == other.x and self.y == other.y


# ----------------------------------------------------------------------
# 2. Com dataclass (muito mais simples)
# ----------------------------------------------------------------------

@dataclass
class Ponto:
    x: int
    y: int

p1 = Ponto(2, 3)
p2 = Ponto(2, 3)

print(p1)            # Ponto(x=2, y=3) → __repr__ automático
print(p1 == p2)       # True → __eq__ automático
print(p1.x, p1.y)     # 2 3


# ----------------------------------------------------------------------
# 3. Valores padrão
# ----------------------------------------------------------------------

@dataclass
class Produto:
    nome: str
    preco: float
    estoque: int = 0      # valor padrão
    ativo: bool = True

produto1 = Produto("Notebook", 3500)
produto2 = Produto("Mouse", 150, estoque=50)

print(produto1)   # Produto(nome='Notebook', preco=3500, estoque=0, ativo=True)
print(produto2)   # Produto(nome='Mouse', preco=150, estoque=50, ativo=True)


# ----------------------------------------------------------------------
# 4. Campos mutáveis (field)
# ----------------------------------------------------------------------

# Não pode usar lista/dict direto como padrão
# @dataclass
# class Carrinho:
#     itens: list = []   # ValueError!

# Use field(default_factory=...)
@dataclass
class Carrinho:
    itens: list = field(default_factory=list)
    descontos: dict = field(default_factory=dict)

carrinho1 = Carrinho()
carrinho2 = Carrinho()

carrinho1.itens.append("Notebook")
print(carrinho1.itens)   # ['Notebook']
print(carrinho2.itens)   # [] → independente!


# ----------------------------------------------------------------------
# 5. Métodos em dataclass
# ----------------------------------------------------------------------

@dataclass
class ContaBancaria:
    titular: str
    saldo: float = 0

    def depositar(self, valor):
        self.saldo += valor

    def sacar(self, valor):
        if valor > self.saldo:
            print("Saldo insuficiente")
            return
        self.saldo -= valor

conta = ContaBancaria("Miguel", 1000)
conta.depositar(500)
print(conta.saldo)   # 1500


# ----------------------------------------------------------------------
# 6. Dataclass imutável (frozen)
# ----------------------------------------------------------------------

@dataclass(frozen=True)
class Coordenada:
    latitude: float
    longitude: float

coord = Coordenada(40.7128, -74.0060)
print(coord)   # Coordenada(latitude=40.7128, longitude=-74.006)

# coord.latitude = 0   # FrozenInstanceError — imutável!


# ----------------------------------------------------------------------
# 7. Ordenação automática (order=True)
# ----------------------------------------------------------------------

@dataclass(order=True)
class Produto:
    nome: str
    preco: float

p1 = Produto("Mouse", 150)
p2 = Produto("Notebook", 3500)

print(p1 < p2)   # True → compara pela ordem dos campos (nome primeiro)

produtos = [Produto("Teclado", 250), Produto("Mouse", 150), Produto("Monitor", 1200)]
print(sorted(produtos))


# ----------------------------------------------------------------------
# 8. Quando usar dataclass
# ----------------------------------------------------------------------

# Classes que armazenam dados (DTOs, modelos simples)
# Substituir namedtuple ou dict com estrutura fixa
# Configurações, registros, respostas de API

# Evite quando a classe tem MUITA lógica de negócio
# → nesse caso, classe normal com __init__ explícito é mais clara


# ----------------------------------------------------------------------
# REVISÃO RÁPIDA (tente responder antes de ler a resposta)
# ----------------------------------------------------------------------
# P: O que @dataclass cria para você?
# R: __init__, __repr__ e __eq__.
#
# P: Como usar lista como valor padrão?
# R: field(default_factory=list)
