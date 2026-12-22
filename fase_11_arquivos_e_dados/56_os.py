"""
FASE 11 | 56 - MÓDULO OS
========================================================================

EM UMA FRASE: Conversar com o sistema operacional.

CONCEITO
  O módulo os é a interface do Python com o sistema operacional - navegar em pastas,
  criar diretórios, renomear arquivos, ler variáveis de ambiente...

  Para caminhos e arquivos, prefira o pathlib (arquivo anterior).
  O os continua muito usado para variáveis de ambiente.

NESTE ARQUIVO
  1. Variáveis de ambiente
  2. Criando pastas
  3. Navegação de pastas
  4. Renomeando e removendo
  5. os.path (jeito antigo de lidar com caminhos)
  6. Informações do sistema
"""

import os


# ----------------------------------------------------------------------
# 1. Variáveis de ambiente
# ----------------------------------------------------------------------

valor = os.getenv("PATH")
print(valor)

# Com valor padrão se não existir
ambiente = os.getenv("AMBIENTE", "desenvolvimento")
print(ambiente)   # desenvolvimento

# os.environ → "dicionário" com todas as variáveis
print(len(os.environ))               # quantas existem
print(os.environ.get("NAO_EXISTE"))  # None → .get() não dá erro
# os.environ["NAO_EXISTE"]           # KeyError → acesso direto dá erro

# Uso real: configuração de aplicação
AWS_BUCKET = os.getenv("AWS_BUCKET_NAME")
DB_HOST = os.getenv("DB_HOST", "localhost")
DB_USER = os.getenv("DB_USER", "root")
DEBUG = os.getenv("DEBUG", "False").lower() == "true"   # env é sempre texto!


# ----------------------------------------------------------------------
# 2. Criando pastas
# ----------------------------------------------------------------------

# Tudo dentro de uma pasta de exemplo (está no .gitignore)
PASTA = "arquivos_exemplo"
os.makedirs(PASTA, exist_ok=True)   # cria (e as pastas do meio, se precisar)

# os.mkdir() cria UMA pasta e dá FileExistsError se ela já existir
pasta_nova = os.path.join(PASTA, "pasta_nova")
if not os.path.exists(pasta_nova):
    os.mkdir(pasta_nova)


# ----------------------------------------------------------------------
# 3. Navegação de pastas
# ----------------------------------------------------------------------

pasta_original = os.getcwd()   # getcwd = pasta atual
print(pasta_original)

os.chdir(PASTA)          # entra na pasta
print(os.listdir("."))   # lista arquivos e pastas daqui
os.chdir(pasta_original) # volta (sempre volte!)


# ----------------------------------------------------------------------
# 4. Renomeando e removendo
# ----------------------------------------------------------------------

antigo = os.path.join(PASTA, "antigo.txt")
novo = os.path.join(PASTA, "novo.txt")

with open(antigo, "w", encoding="utf-8") as arquivo:
    arquivo.write("teste")

os.replace(antigo, novo)   # renomeia (os.rename dá erro no Windows se o destino existir)
os.remove(novo)            # deleta ARQUIVO (não vai para a lixeira!)
os.rmdir(pasta_nova)       # deleta PASTA vazia


# ----------------------------------------------------------------------
# 5. os.path (jeito antigo de lidar com caminhos)
# ----------------------------------------------------------------------

print(os.path.join("pasta", "arquivo.txt"))     # pasta\arquivo.txt (no Linux/Mac usa /)
print(os.path.exists("arquivo.txt"))            # True ou False
print(os.path.basename("/pasta/arquivo.txt"))   # arquivo.txt
print(os.path.dirname("/pasta/arquivo.txt"))    # /pasta
print(os.path.splitext("arquivo.txt"))          # ('arquivo', '.txt')


# ----------------------------------------------------------------------
# 6. Informações do sistema
# ----------------------------------------------------------------------

print(os.name)            # 'nt' no Windows, 'posix' no Linux/Mac
print(os.sep)             # \ no Windows, / no Linux/Mac
print(repr(os.linesep))   # '\r\n' no Windows, '\n' no Linux/Mac


# ----------------------------------------------------------------------
# REVISÃO RÁPIDA (tente responder antes de ler a resposta)
# ----------------------------------------------------------------------
# P: Como ler uma variável de ambiente com valor padrão?
# R: os.getenv("NOME", "padrão")
#
# P: os.remove() manda para a lixeira?
# R: Não, apaga de vez.
