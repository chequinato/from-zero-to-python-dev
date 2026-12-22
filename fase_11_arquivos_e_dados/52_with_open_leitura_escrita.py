# Comando WITH OPEN, leitura e escrita de arquivos em Python

# Modos de abertura mais usados:
# "r" → ler (padrão). Dá FileNotFoundError se não existir
# "w" → escrever. APAGA o conteúdo anterior!
# "a" → adicionar no final (append)
# "x" → criar. Dá FileExistsError se já existir

# O with fecha o arquivo sozinho ao sair do bloco, mesmo se der erro.
# encoding="utf-8" evita problema com acentos no Windows.

# Preparando a pasta dos exemplos

from pathlib import Path

PASTA = Path("arquivos_exemplo")   # essa pasta está no .gitignore
PASTA.mkdir(exist_ok=True)
CAMINHO = PASTA / "nomes.txt"

# Escrevendo em um arquivo

with open(CAMINHO, "w", encoding="utf-8") as arquivo:
    arquivo.write("Miguel\n")   # \n = quebra de linha (o write não coloca sozinho)
    arquivo.write("João\n")
    arquivo.write("Ana\n")

# Lendo o arquivo inteiro

with open(CAMINHO, "r", encoding="utf-8") as arquivo:
    conteudo = arquivo.read()   # uma string só, com tudo
    print(conteudo)

# Lendo linha por linha (melhor para arquivos grandes)

with open(CAMINHO, "r", encoding="utf-8") as arquivo:
    for linha in arquivo:
        print(linha.strip())   # strip() tira o \n do final

# Lendo as linhas como lista

with open(CAMINHO, "r", encoding="utf-8") as arquivo:
    linhas = arquivo.readlines()   # lista de strings, uma por linha
    print(linhas)   # ['Miguel\n', 'João\n', 'Ana\n']

# Adicionando sem apagar (append)

with open(CAMINHO, "a", encoding="utf-8") as arquivo:
    arquivo.write("Paula\n")

with open(CAMINHO, "r", encoding="utf-8") as arquivo:
    print(arquivo.readlines())   # ['Miguel\n', 'João\n', 'Ana\n', 'Paula\n']
