"""
FASE 06 | 39 - DUNDER METHODS
========================================================================

EM UMA FRASE: Métodos especiais que ligam seu objeto às operações do Python.

CONCEITO
  "Dunder" = Double UNDERscore (__metodo__)
  Permitem que objetos personalizados se comportem como tipos nativos

NESTE ARQUIVO
  1. __init__ (já conhecido)
  2. __str__ vs __repr__
  3. __len__
  4. __eq__ (comparação de igualdade)
  5. Outros dunders de comparação
  6. __add__ (sobrecarga de operadores)
  7. __getitem__ e __setitem__ (comportamento de lista/dict)
  8. __contains__ (suporte ao "in")
  9. Resumo dos dunders mais usados
"""

# ----------------------------------------------------------------------
# 1. __init__ (já conhecido)
# ----------------------------------------------------------------------

class Produto:
    def __init__(self, nome, preco):
        self.nome = nome
        self.preco = preco


# ----------------------------------------------------------------------
# 2. __str__ vs __repr__
# ----------------------------------------------------------------------

class Produto:
    def __init__(self, nome, preco):
        self.nome = nome
        self.preco = preco

    def __str__(self):
        # usado em print() e str() → versão "amigável" para o usuário
        return f"{self.nome} - R${self.preco:.2f}"

    def __repr__(self):
        # usado no console/debug → versão técnica, idealmente reconstrói o objeto
        return f"Produto(nome='{self.nome}', preco={self.preco})"

produto = Produto("Notebook", 3500)
print(produto)        # Notebook - R$3500.00 → chama __str__
print(str(produto))   # Notebook - R$3500.00
print(repr(produto))  # Produto(nome='Notebook', preco=3500)

# Se não tiver __str__, Python usa __repr__ como fallback
class Simples:
    def __repr__(self):
        return "Simples()"

print(Simples())   # Simples()


# ----------------------------------------------------------------------
# 3. __len__
# ----------------------------------------------------------------------

class Carrinho:
    def __init__(self):
        self.itens = []

    def adicionar(self, item):
        self.itens.append(item)

    def __len__(self):
        return len(self.itens)

carrinho = Carrinho()
carrinho.adicionar("Notebook")
carrinho.adicionar("Mouse")

print(len(carrinho))   # 2 → funciona com len() nativo!


# ----------------------------------------------------------------------
# 4. __eq__ (comparação de igualdade)
# ----------------------------------------------------------------------

class Ponto:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __eq__(self, outro):
        return self.x == outro.x and self.y == outro.y

p1 = Ponto(2, 3)
p2 = Ponto(2, 3)
p3 = Ponto(5, 5)

print(p1 == p2)   # True  → usa __eq__
print(p1 == p3)   # False

# Sem __eq__, Python compara identidade (mesmo objeto na memória)


# ----------------------------------------------------------------------
# 5. Outros dunders de comparação
# ----------------------------------------------------------------------

class Produto:
    def __init__(self, nome, preco):
        self.nome = nome
        self.preco = preco

    def __eq__(self, outro):
        return self.preco == outro.preco

    def __lt__(self, outro):   # less than (<)
        return self.preco < outro.preco

    def __gt__(self, outro):   # greater than (>)
        return self.preco > outro.preco

    def __repr__(self):
        return f"Produto('{self.nome}', {self.preco})"

p1 = Produto("Mouse", 150)
p2 = Produto("Notebook", 3500)

print(p1 < p2)    # True  → usa __lt__
print(p1 > p2)    # False → usa __gt__
print(sorted([p2, p1]))  # [Produto('Mouse', 150), Produto('Notebook', 3500)] → sorted() usa __lt__


# ----------------------------------------------------------------------
# 6. __add__ (sobrecarga de operadores)
# ----------------------------------------------------------------------

class Vetor:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, outro):
        return Vetor(self.x + outro.x, self.y + outro.y)

    def __repr__(self):
        return f"Vetor({self.x}, {self.y})"

v1 = Vetor(2, 3)
v2 = Vetor(4, 1)
resultado = v1 + v2   # usa __add__

print(resultado)   # Vetor(6, 4)


# ----------------------------------------------------------------------
# 7. __getitem__ e __setitem__ (comportamento de lista/dict)
# ----------------------------------------------------------------------

class ListaPersonalizada:
    def __init__(self):
        self.dados = []

    def adicionar(self, item):
        self.dados.append(item)

    def __getitem__(self, indice):
        return self.dados[indice]

    def __setitem__(self, indice, valor):
        self.dados[indice] = valor

minha_lista = ListaPersonalizada()
minha_lista.adicionar("a")
minha_lista.adicionar("b")

print(minha_lista[0])   # a → usa __getitem__
minha_lista[0] = "z"
print(minha_lista[0])   # z → usa __setitem__


# ----------------------------------------------------------------------
# 8. __contains__ (suporte ao "in")
# ----------------------------------------------------------------------

class Time:
    def __init__(self, jogadores):
        self.jogadores = jogadores

    def __contains__(self, jogador):
        return jogador in self.jogadores

time = Time(["Miguel", "João", "Ana"])
print("Miguel" in time)   # True → usa __contains__
print("Carlos" in time)   # False


# ----------------------------------------------------------------------
# 9. Resumo dos dunders mais usados
# ----------------------------------------------------------------------

# __init__   → construtor
# __str__    → print() / str() amigável
# __repr__   → representação técnica/debug
# __len__    → len(objeto)
# __eq__     → objeto == objeto
# __lt__/__gt__ → objeto < / > objeto
# __add__    → objeto + objeto
# __getitem__/__setitem__ → objeto[i] / objeto[i] = valor
# __contains__ → valor in objeto


# ----------------------------------------------------------------------
# REVISÃO RÁPIDA (tente responder antes de ler a resposta)
# ----------------------------------------------------------------------
# P: Qual a diferença entre __str__ e __repr__?
# R: __str__ é para o usuário; __repr__ é para o programador (debug).
#
# P: Qual método faz len(objeto) funcionar?
# R: __len__
