"""
FASE 06 | 34 - HERANÇA
========================================================================

EM UMA FRASE: Uma classe reaproveita atributos e métodos de outra.

CONCEITO
  Herança permite que uma classe (filha) reaproveite
  atributos e métodos de outra classe (pai)

NESTE ARQUIVO
  1. Herança básica
  2. Sobrescrevendo métodos (override)
  3. super() → chamando o método do pai
  4. Herança Multinível
  5. Herança Múltipla
  6. Mixins → uso real de herança múltipla
  7. Quando usar herança
"""

# ----------------------------------------------------------------------
# 1. Herança básica
# ----------------------------------------------------------------------

class Animal:
    def __init__(self, nome):
        self.nome = nome

    def emitir_som(self):
        print(f"{self.nome} faz um som")

    def dormir(self):
        print(f"{self.nome} está dormindo")

class Cachorro(Animal):
    def latir(self):
        print(f"{self.nome} está latindo: Au au!")

cachorro = Cachorro("Rex")
cachorro.emitir_som()   # herdado de Animal: Rex faz um som
cachorro.dormir()       # herdado de Animal: Rex está dormindo
cachorro.latir()        # próprio de Cachorro: Rex está latindo

print(isinstance(cachorro, Animal))     # True
print(isinstance(cachorro, Cachorro))   # True


# ----------------------------------------------------------------------
# 2. Sobrescrevendo métodos (override)
# ----------------------------------------------------------------------

class Animal:
    def __init__(self, nome):
        self.nome = nome

    def emitir_som(self):
        print(f"{self.nome} faz um som genérico")

class Gato(Animal):
    def emitir_som(self):  # sobrescreve o método do pai
        print(f"{self.nome} faz: Miau!")

class Pato(Animal):
    def emitir_som(self):
        print(f"{self.nome} faz: Quack!")

animais = [Animal("Genérico"), Gato("Mimi"), Pato("Donald")]
for animal in animais:
    animal.emitir_som()
# Genérico faz um som genérico
# Mimi faz: Miau!
# Donald faz: Quack!


# ----------------------------------------------------------------------
# 3. super() → chamando o método do pai
# ----------------------------------------------------------------------

class Funcionario:
    def __init__(self, nome, salario):
        self.nome = nome
        self.salario = salario

    def descricao(self):
        return f"{self.nome} - R${self.salario}"

class Gerente(Funcionario):
    def __init__(self, nome, salario, equipe):
        super().__init__(nome, salario)   # chama __init__ do pai
        self.equipe = equipe    # adiciona atributo próprio

    def descricao(self):
        base = super().descricao()  # reaproveita método do pai
        return f"{base} - Gerencia {self.equipe} pessoas"

gerente = Gerente("Gerente", 250, 5)
print(gerente.descricao())


# ----------------------------------------------------------------------
# 4. Herança Multinível
# ----------------------------------------------------------------------

class Veiculo:
    def __init__(self, marca):
        self.marca = marca

    def mover(self):
        print(f"{self.marca} está se movendo")

class Carro(Veiculo):
    def __init__(self, marca, modelo):
        super().__init__(marca)
        self.modelo = modelo

class CarroEletrico(Carro):
    def __init__(self, marca, modelo, autonomia):
        super().__init__(marca, modelo)
        self.autonomia = autonomia

    def carregar(self):
        print(f"{self.marca} {self.modelo} carregando bateria")

tesla = CarroEletrico("Tesla", "Model 3", 500)
tesla.mover()
tesla.carregar()
print(tesla.marca, tesla.modelo, tesla.autonomia)   # Tesla Model 3 500


# ----------------------------------------------------------------------
# 5. Herança Múltipla
# ----------------------------------------------------------------------

class Nadador:
    def nadar(self):
        print("Nadando...")

class Corredor:
    def correr(self):
        print("Correndo...")

class Atleta(Nadador, Corredor):   # herda de duas classes
    pass

atleta = Atleta()
atleta.nadar()    # Nadando...
atleta.correr()   # Correndo...

# Ordem de resolução de métodos (MRO)
print(Atleta.__mro__)
# (Atleta, Nadador, Corredor, object)
# Se dois pais têm o mesmo método, vale a ordem do MRO:
# da esquerda para a direita, como foi escrito na herança.


# ----------------------------------------------------------------------
# 6. Mixins → uso real de herança múltipla
# ----------------------------------------------------------------------

# Classes pequenas que só "encaixam" uma habilidade em outra classe
class Logavel:
    def log(self):
        print(f"[LOG] {self.to_dict()}")

class Serializavel:
    def to_dict(self):
        return self.__dict__

class Usuario(Logavel, Serializavel):
    def __init__(self, nome):
        self.nome = nome

usuario = Usuario("Miguel")
usuario.log()             # [LOG] {'nome': 'Miguel'} → herdado de Logavel
print(usuario.to_dict())  # {'nome': 'Miguel'}       → herdado de Serializavel


# ----------------------------------------------------------------------
# 7. Quando usar herança
# ----------------------------------------------------------------------

# Use herança quando existe relação "é um" (is-a)
# Cachorro É UM Animal
# Gerente É UM Funcionario

# Não force herança quando a relação é "tem um" (has-a)
# → nesse caso, use composição (um atributo que é objeto de outra classe)
class Motor:
    def __init__(self, potencia):
        self.potencia = potencia

class Carro:
    def __init__(self, modelo, potencia_motor):
        self.modelo = modelo
        self.motor = Motor(potencia_motor)   # Carro TEM UM Motor

carro = Carro("Civic", 150)
print(carro.motor.potencia)  # 150


# ----------------------------------------------------------------------
# REVISÃO RÁPIDA (tente responder antes de ler a resposta)
# ----------------------------------------------------------------------
# P: Para que serve o super()?
# R: Para chamar o método da classe pai.
#
# P: Quando NÃO usar herança?
# R: Quando a relação é "tem um" (carro tem motor). Aí se usa composição.
