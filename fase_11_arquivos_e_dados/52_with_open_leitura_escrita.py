"""
FASE 11 | 52 - LEITURA E ESCRITA DE ARQUIVOS
========================================================================

EM UMA FRASE: Abrir, ler e gravar arquivos de texto com segurança.

CONCEITO
  Modos de abertura mais usados:
  "r" → ler (padrão). Dá FileNotFoundError se não existir
  "w" → escrever. APAGA o conteúdo anterior!
  "a" → adicionar no final (append)
  "x" → criar. Dá FileExistsError se já existir

  O with fecha o arquivo sozinho ao sair do bloco, mesmo se der erro.
  encoding="utf-8" evita problema com acentos no Windows.

NESTE ARQUIVO
  1. Preparando a pasta dos exemplos
  2. Escrevendo em um arquivo
  3. Lendo o arquivo inteiro
  4. Lendo linha por linha (melhor para arquivos grandes)
  5. Lendo as linhas como lista
  6. Adicionando sem apagar (append)
"""

# ----------------------------------------------------------------------
# 1. Preparando a pasta dos exemplos
# ----------------------------------------------------------------------

from pathlib import Path

PASTA = Path("arquivos_exemplo")   # essa pasta está no .gitignore
PASTA.mkdir(exist_ok=True)
CAMINHO = PASTA / "nomes.txt"


# ----------------------------------------------------------------------
# 2. Escrevendo em um arquivo
# ----------------------------------------------------------------------

with open(CAMINHO, "w", encoding="utf-8") as arquivo:
    arquivo.write("Miguel\n")   # \n = quebra de linha (o write não coloca sozinho)
    arquivo.write("João\n")
    arquivo.write("Ana\n")


# ----------------------------------------------------------------------
# 3. Lendo o arquivo inteiro
# ----------------------------------------------------------------------

with open(CAMINHO, "r", encoding="utf-8") as arquivo:
    conteudo = arquivo.read()   # uma string só, com tudo
    print(conteudo)


# ----------------------------------------------------------------------
# 4. Lendo linha por linha (melhor para arquivos grandes)
# ----------------------------------------------------------------------

with open(CAMINHO, "r", encoding="utf-8") as arquivo:
    for linha in arquivo:
        print(linha.strip())   # strip() tira o \n do final


# ----------------------------------------------------------------------
# 5. Lendo as linhas como lista
# ----------------------------------------------------------------------

with open(CAMINHO, "r", encoding="utf-8") as arquivo:
    linhas = arquivo.readlines()   # lista de strings, uma por linha
    print(linhas)   # ['Miguel\n', 'João\n', 'Ana\n']


# ----------------------------------------------------------------------
# 6. Adicionando sem apagar (append)
# ----------------------------------------------------------------------

with open(CAMINHO, "a", encoding="utf-8") as arquivo:
    arquivo.write("Paula\n")

with open(CAMINHO, "r", encoding="utf-8") as arquivo:
    print(arquivo.readlines())   # ['Miguel\n', 'João\n', 'Ana\n', 'Paula\n']


# ----------------------------------------------------------------------
# REVISÃO RÁPIDA (tente responder antes de ler a resposta)
# ----------------------------------------------------------------------
# P: Por que usar with?
# R: Ele fecha o arquivo sozinho, mesmo se der erro.
#
# P: Qual a diferença entre "w" e "a"?
# R: "w" apaga o que existia; "a" adiciona no final.
