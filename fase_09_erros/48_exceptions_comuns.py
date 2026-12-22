"""
FASE 09 | 48 - EXCEÇÕES COMUNS
========================================================================

EM UMA FRASE: Os erros que mais aparecem e o que cada um quer dizer.

NESTE ARQUIVO
  1. ValueError
  2. TypeError
  3. KeyError
  4. IndexError
  5. AttributeError
  6. FileNotFoundError
  7. json.JSONDecodeError
  8. ZeroDivisionError
  9. NameError
  10. OverflowError e MemoryError
  11. Hierarquia das exceptions
  12. Resumo: quando cada um aparece
"""

# ----------------------------------------------------------------------
# 1. ValueError
# ----------------------------------------------------------------------

# Tipo certo, valor errado
try:
    numero = int("abc")
except ValueError as e:
    print(f"ValueError: {e}")   # invalid literal for int()

try:
    float("texto")
except ValueError as e:
    print(f"ValueError: {e}")

# Validação de domínio
def definir_idade(valor):
    idade = int(valor)   # pode lançar ValueError
    if idade < 0 or idade > 150:
        raise ValueError(f"Idade inválida: {valor}")
    return idade

try:
    definir_idade(-5)
except ValueError as e:
    print(e)


# ----------------------------------------------------------------------
# 2. TypeError
# ----------------------------------------------------------------------

# Operação com tipo errado
try:
    resultado = "texto" + 5
except TypeError as e:
    print(f"TypeError: {e}")   # can only concatenate str (not "int")

try:
    len(42)
except TypeError as e:
    print(f"TypeError: {e}")   # object of type 'int' has no len()

# Parâmetro errado
try:
    def somar(a, b): return a + b
    somar(1, 2, 3)
except TypeError as e:
    print(f"TypeError: {e}")   # takes 2 positional arguments but 3 were given


# ----------------------------------------------------------------------
# 3. KeyError
# ----------------------------------------------------------------------

# Chave não existe no dicionário
usuario = {"nome": "Miguel", "idade": 30}

try:
    print(usuario["email"])
except KeyError as e:
    print(f"KeyError: {e}")   # 'email'

# Evitando com get()
email = usuario.get("email", "não informado")
print(email)   # não informado → sem exceção


# ----------------------------------------------------------------------
# 4. IndexError
# ----------------------------------------------------------------------

# Índice fora do range da lista
lista = [1, 2, 3]

try:
    print(lista[10])
except IndexError as e:
    print(f"IndexError: {e}")   # list index out of range

# Evitando
if len(lista) > 5:
    print(lista[5])
else:
    print("Índice não existe")


# ----------------------------------------------------------------------
# 5. AttributeError
# ----------------------------------------------------------------------

# Atributo ou método não existe no objeto
try:
    texto = "Python"
    texto.inexistente()
except AttributeError as e:
    print(f"AttributeError: {e}")

# Muito comum com None
usuario = None

try:
    print(usuario.nome)
except AttributeError as e:
    print(f"AttributeError: {e}")   # 'NoneType' has no attribute 'nome'

# Verificando antes
if usuario is not None:
    print(usuario.nome)


# ----------------------------------------------------------------------
# 6. FileNotFoundError
# ----------------------------------------------------------------------

try:
    with open("arquivo_inexistente.txt") as f:
        conteudo = f.read()
except FileNotFoundError as e:
    print(f"FileNotFoundError: {e}")

# Verificando antes com pathlib
from pathlib import Path

caminho = Path("arquivo.txt")
if caminho.exists():
    conteudo = caminho.read_text()
else:
    print("Arquivo não existe")


# ----------------------------------------------------------------------
# 7. json.JSONDecodeError
# ----------------------------------------------------------------------

import json

try:
    dados = json.loads("isso não é json {")
except json.JSONDecodeError as e:
    print(f"JSONDecodeError: {e}")

# Muito comum em APIs
def parsear_resposta(texto):
    try:
        return json.loads(texto)
    except json.JSONDecodeError:
        print("Resposta da API não é JSON válido")
        return None


# ----------------------------------------------------------------------
# 8. ZeroDivisionError
# ----------------------------------------------------------------------

try:
    resultado = 10 / 0
except ZeroDivisionError:
    print("Divisão por zero!")

# Verificando antes
divisor = 0
if divisor != 0:
    resultado = 10 / divisor
else:
    resultado = None


# ----------------------------------------------------------------------
# 9. NameError
# ----------------------------------------------------------------------

# Variável não foi definida
try:
    print(variavel_inexistente)
except NameError as e:
    print(f"NameError: {e}")   # name 'variavel_inexistente' is not defined


# ----------------------------------------------------------------------
# 10. OverflowError e MemoryError
# ----------------------------------------------------------------------

try:
    import math
    resultado = math.exp(1000)   # número enorme demais
except OverflowError as e:
    print(f"OverflowError: {e}")


# ----------------------------------------------------------------------
# 11. Hierarquia das exceptions
# ----------------------------------------------------------------------

# BaseException
# ├── SystemExit            → sys.exit()
# ├── KeyboardInterrupt     → Ctrl+C
# └── Exception             → base de todas as comuns
#     ├── ValueError
#     ├── TypeError
#     ├── KeyError
#     ├── IndexError
#     ├── AttributeError
#     ├── FileNotFoundError (→ OSError → Exception)
#     ├── ZeroDivisionError
#     ├── NameError
#     ├── OverflowError
#     ├── json.JSONDecodeError (→ ValueError)
#     └── StopIteration


# ----------------------------------------------------------------------
# 12. Resumo: quando cada um aparece
# ----------------------------------------------------------------------

# ValueError          → tipo certo, valor errado (int("abc"), idade=-1)
# TypeError           → tipo errado na operação ("a" + 1, len(42))
# KeyError            → chave ausente no dicionário
# IndexError          → índice fora do range da lista
# AttributeError      → atributo/método não existe, acesso em None
# FileNotFoundError   → arquivo ou diretório não encontrado
# JSONDecodeError     → string não é JSON válido
# ZeroDivisionError   → divisão por zero
# NameError           → variável não definida
# StopIteration       → iterator esgotado


# ----------------------------------------------------------------------
# REVISÃO RÁPIDA (tente responder antes de ler a resposta)
# ----------------------------------------------------------------------
# P: Qual a diferença entre TypeError e ValueError?
# R: TypeError: tipo errado ("a" + 1). ValueError: tipo certo, valor inválido (int("abc")).
#
# P: O que costuma causar 'NoneType' has no attribute?
# R: Usar o resultado de algo que devolveu None sem checar antes.
