"""
FASE 11 | 55 - PATHLIB
========================================================================

EM UMA FRASE: Trabalhar com caminhos de arquivos usando objetos.

CONCEITO
  Pathlib é a forma moderna de trabalhar com caminhos de arquivos e pastas em Python.
  Antes usava os.path com strings, hoje Path é o padrão.

  Criamos um objeto Path e a partir dele fazemos tudo: verificar se existe,
  criar pasta, listar, ler, escrever...

NESTE ARQUIVO
  1. Criando um Path
  2. Juntando caminhos com /
  3. Informações sobre o caminho
  4. Criando pastas
  5. Lendo e escrevendo direto pelo Path
  6. Listando o conteúdo de uma pasta
  7. Apagando
"""

from pathlib import Path


# ----------------------------------------------------------------------
# 1. Criando um Path
# ----------------------------------------------------------------------

# Caminho relativo (a partir de onde o script roda)
# Criar o Path NÃO cria o arquivo: é só o endereço
pasta = Path("arquivos_exemplo")   # essa pasta está no .gitignore
arquivo = Path("arquivos_exemplo/usuarios.json")


# ----------------------------------------------------------------------
# 2. Juntando caminhos com /
# ----------------------------------------------------------------------

arquivo_completo = pasta / "dados" / "usuarios.json"
print(arquivo_completo)   # arquivos_exemplo\dados\usuarios.json (no Linux/Mac usa /)

# O operador / é a grande sacada do pathlib, muito mais limpo que os.path.join()


# ----------------------------------------------------------------------
# 3. Informações sobre o caminho
# ----------------------------------------------------------------------

print(arquivo.name)        # usuarios.json
print(arquivo.stem)        # usuarios
print(arquivo.suffix)      # .json
print(arquivo.parent)      # arquivos_exemplo
print(arquivo.exists())    # True ou False
print(arquivo.is_file())   # True se for arquivo
print(arquivo.is_dir())    # True se for pasta


# ----------------------------------------------------------------------
# 4. Criando pastas
# ----------------------------------------------------------------------

pasta.mkdir(exist_ok=True)   # exist_ok → não dá erro se já existir

# parents=True → cria as pastas do meio também
(pasta / "a" / "b" / "c").mkdir(exist_ok=True, parents=True)


# ----------------------------------------------------------------------
# 5. Lendo e escrevendo direto pelo Path
# ----------------------------------------------------------------------

notas = pasta / "notas.txt"
notas.write_text("Olá Miguel\n", encoding="utf-8")   # abre, escreve e fecha

conteudo = notas.read_text(encoding="utf-8")
print(conteudo)   # Olá Miguel


# ----------------------------------------------------------------------
# 6. Listando o conteúdo de uma pasta
# ----------------------------------------------------------------------

# iterdir() → arquivos e pastas daquele nível
for item in pasta.iterdir():
    print(item)

# glob() → filtra por padrão
for item in pasta.glob("*.txt"):
    print(item)

# rglob() → igual ao glob, mas entra nas subpastas também
for item in pasta.rglob("*.json"):
    print(item)


# ----------------------------------------------------------------------
# 7. Apagando
# ----------------------------------------------------------------------

notas.unlink()   # apaga ARQUIVO
(pasta / "a" / "b" / "c").rmdir()   # apaga PASTA (só se estiver vazia)
print(notas.exists())   # False


# ----------------------------------------------------------------------
# REVISÃO RÁPIDA (tente responder antes de ler a resposta)
# ----------------------------------------------------------------------
# P: Como juntar caminhos?
# R: Com a barra: Path("pasta") / "arquivo.txt"
#
# P: Qual a diferença entre glob e rglob?
# R: rglob também procura nas subpastas.
