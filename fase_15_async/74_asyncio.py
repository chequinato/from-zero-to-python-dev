"""
FASE 15 | 74 - ASYNCIO
========================================================================

EM UMA FRASE: Gerencia várias tarefas assíncronas ao mesmo tempo.

CONCEITO
  asyncio é a biblioteca que gerencia a execução das coroutines —
  ela decide quando cada tarefa assíncrona roda, pausa e retoma.
  O grande poder dela aparece quando você tem várias tarefas rodando "ao mesmo tempo" em vez de uma de cada vez.

NESTE ARQUIVO
  1. asyncio.run() - ponto de entrada
  2. asyncio.gather() - rodando várias tarefas ao mesmo tempo (concorrência)
  3. asyncio.create_task() - disparando uma tarefa sem esperar na hora
  4. Requests HTTP assíncronos de verdade
"""

# ----------------------------------------------------------------------
# 1. asyncio.run() - ponto de entrada
# ----------------------------------------------------------------------

import asyncio

async def main():
    print("Iniciando...")

asyncio.run(main()) # cria o "loop de eventos" e roda a coroutine principal


# ----------------------------------------------------------------------
# 2. asyncio.gather() - rodando várias tarefas ao mesmo tempo (concorrência)
# ----------------------------------------------------------------------

async def buscar_dado(nome, tempo):
    print(f"Buscando {nome}...")
    await asyncio.sleep(tempo)
    print(f"{nome} encontrado!")
    return f"dado de {nome}"

async def main():
    resultados = await asyncio.gather(
        buscar_dado("usuários", 2),
        buscar_dado("produtos", 1),
        buscar_dado("pedidos", 3)
    )
    print(resultados) # ['dado de usuários', 'dado de produtos', 'dado de pedidos'] → ~3s no total, não 6s

asyncio.run(main())


# ----------------------------------------------------------------------
# 3. asyncio.create_task() - disparando uma tarefa sem esperar na hora
# ----------------------------------------------------------------------

async def tarefa_demorada():
    await asyncio.sleep(2)
    print("Tarefa concluída")

async def main():
    tarefa = asyncio.create_task(tarefa_demorada()) # já começa a rodar em background
    print("Fazendo outra coisa enquanto isso...")
    await tarefa # só aqui a gente espera ela terminar de fato

asyncio.run(main())


# ----------------------------------------------------------------------
# 4. Requests HTTP assíncronos de verdade
# ----------------------------------------------------------------------

# pip install aiohttp
import aiohttp

async def buscar_url(sessao, url):
    async with sessao.get(url) as resposta:
        return await resposta.json()

async def main():
    async with aiohttp.ClientSession() as sessao:
        resultados = await asyncio.gather(
            buscar_url(sessao, "https://jsonplaceholder.typicode.com/users/1"),
            buscar_url(sessao, "https://jsonplaceholder.typicode.com/users/2"),
        )
    print(resultados)

asyncio.run(main())


# ----------------------------------------------------------------------
# REVISÃO RÁPIDA (tente responder antes de ler a resposta)
# ----------------------------------------------------------------------
# P: Para que serve o gather()?
# R: Roda várias tarefas juntas e devolve os resultados na ordem.
#
# P: Async acelera cálculo pesado?
# R: Não. Ajuda quando se espera rede, disco ou banco.
