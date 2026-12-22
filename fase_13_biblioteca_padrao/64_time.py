"""
FASE 13 | 64 - TIME
========================================================================

EM UMA FRASE: Pausar o programa e medir tempo de execução.

CONCEITO
  O módulo time trabalha com tempo em nível mais "baixo" que o datetime
  é focado em timestamps (segundos desde 1970), pausas de execução e medição de performance.
  Muito usado pra cronometrar código, criar delays e gerar timestamps simples.

NESTE ARQUIVO
  1. Timestamp atual
  2. Pausando a execução - sleep
  3. Medindo o tempo de execução
  4. Convertendo timestamp em data legível
"""

# ----------------------------------------------------------------------
# 1. Timestamp atual
# ----------------------------------------------------------------------

import time

agora = time.time()
print(agora) # 1752678645.123456 → segundos desde 01/01/1970 (epoch)


# ----------------------------------------------------------------------
# 2. Pausando a execução - sleep
# ----------------------------------------------------------------------

print("início")
time.sleep(2) # pausa o código por 2 segundos
print("fim")


# ----------------------------------------------------------------------
# 3. Medindo o tempo de execução
# ----------------------------------------------------------------------

inicio = time.time()
soma = sum(range(1_000_000))
fim = time.time()

print(f"Tempo de execução: {fim - inicio:.4f} segundos ")

# Pra medir performance com mais precisão o ideal é o time.perf_counter()

inicio = time.perf_counter()
soma = sum(range(1_000_000))
fim =  time.perf_counter()

print(f"Tempo (perf_counter): {fim - inicio:.4f} segundos")


# ----------------------------------------------------------------------
# 4. Convertendo timestamp em data legível
# ----------------------------------------------------------------------

timestamp = time.time()
data_local = time.localtime(timestamp)
print(data_local)  # struct_time com ano, mês, dia, hora...

data_formatada = time.strftime("%d/%m/%Y %H:%M:%S", data_local)
print(data_formatada)


# ----------------------------------------------------------------------
# REVISÃO RÁPIDA (tente responder antes de ler a resposta)
# ----------------------------------------------------------------------
# P: Qual função usar para medir desempenho?
# R: time.perf_counter()
#
# P: O que é timestamp?
# R: Os segundos desde 01/01/1970.
