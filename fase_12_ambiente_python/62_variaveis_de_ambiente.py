

'''

Conceito
Variáveis de ambiente são valores que vivem no sistema operacional,
não dentro do seu código nem só num arquivo .env.
O .env + python-dotenv é só uma forma prática de carregar essas variáveis pro ambiente durante o desenvolvimento
mas em produção (servidor, AWS, Docker), elas geralmente já são setadas direto no sistema.

O Python acessa isso tudo do mesmo jeito: com os.environ ou os.getenv.
'''

# Setando uma variável de ambiente direto no terminal sem .env:
# CMD (Windows):         set MINHA_VARIAVEL=valor123
# PowerShell (Windows):  $env:MINHA_VARIAVEL = "valor123"
# Linux/Mac:             export MINHA_VARIAVEL=valor123
# Isso só vale para aquela sessão do terminal.

import os

# Também dá para definir pelo Python (vale só enquanto o programa roda).
# Fazemos isso aqui para o exemplo funcionar sem configurar nada:
os.environ["MINHA_VARIAVEL"] = "valor123"

# Forma 1 -  Retorna o valor da variável ou None (ou um valor padrão, se informado).
valor = os.getenv("MINHA_VARIAVEL")
print(valor)  # valor123

# Forma 2 - os.environ: Faz praticamente a mesma coisa que o getenv().
valor2 = os.environ.get("MINHA_VARIAVEL2")
print(valor2)  # None → essa variável não existe

# Forma 3 - acesso direto, dá KeyError se não existir
valor3 = os.environ["MINHA_VARIAVEL"]
print(valor3)  # valor123


