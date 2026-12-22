"""
FASE 11 | 57 - DATETIME
========================================================================

EM UMA FRASE: Trabalhar com datas e horas.

CONCEITO
  Datetime é o módulo para trabalhar com datas e horas: pegar a data atual, calcular a
  diferença entre datas, formatar, converter strings em data...

  Classes:
  - date: só data (ano, mês, dia)
  - time: só hora (hora, minuto, segundo)
  - datetime: data + hora juntos
  - timedelta: diferença entre datas

  Para não confundir os dois métodos de conversão:
  - strFtime → F de Formatar: data  para texto
  - strPtime → P de Parse:    texto para data

NESTE ARQUIVO
  1. Data e hora atual
  2. Acessando partes
  3. Criando datas manualmente
  4. Data → texto (strftime)
  5. Texto → data (strptime)
  6. Somando e subtraindo tempo (timedelta)
  7. Diferença entre duas datas
"""

from datetime import date, datetime, time, timedelta


# ----------------------------------------------------------------------
# 1. Data e hora atual
# ----------------------------------------------------------------------

agora = datetime.now()
print(agora)         # data + hora
print(type(agora))   # <class 'datetime.datetime'>

hoje = date.today()
print(hoje)          # só a data


# ----------------------------------------------------------------------
# 2. Acessando partes
# ----------------------------------------------------------------------

# São atributos, não métodos → SEM parênteses
print(agora.year)
print(agora.month)
print(agora.day)
print(agora.hour)
print(agora.minute)
print(agora.weekday())   # esse é método: 0 = segunda ... 6 = domingo


# ----------------------------------------------------------------------
# 3. Criando datas manualmente
# ----------------------------------------------------------------------

aniversario = date(1994, 3, 15)            # ano, mês, dia
reuniao = datetime(2024, 7, 20, 14, 30)    # ano, mês, dia, hora, minuto
abertura = time(9, 0)                      # hora, minuto
print(aniversario)   # 1994-03-15
print(reuniao)       # 2024-07-20 14:30:00
print(abertura)      # 09:00:00


# ----------------------------------------------------------------------
# 4. Data → texto (strftime)
# ----------------------------------------------------------------------

print(reuniao.strftime("%d/%m/%Y"))         # 20/07/2024
print(reuniao.strftime("%d/%m/%Y %H:%M"))   # 20/07/2024 14:30
print(reuniao.strftime("%Y-%m-%d"))         # 2024-07-20 → padrão de banco

# Principais códigos:
# %d - dia
# %m - mês
# %Y - ano com 4 dígitos
# %H - hora (24h)
# %M - minuto (maiúsculo! %m minúsculo é mês)
# %S - segundo


# ----------------------------------------------------------------------
# 5. Texto → data (strptime)
# ----------------------------------------------------------------------

data = datetime.strptime("20/07/2024", "%d/%m/%Y")
print(data)         # 2024-07-20 00:00:00
print(type(data))   # <class 'datetime.datetime'>

# Padrão ISO (comum em APIs) tem atalho próprio
data_iso = datetime.fromisoformat("2024-07-20T14:30:00")
print(data_iso)               # 2024-07-20 14:30:00
print(data_iso.isoformat())   # 2024-07-20T14:30:00


# ----------------------------------------------------------------------
# 6. Somando e subtraindo tempo (timedelta)
# ----------------------------------------------------------------------

amanha = agora + timedelta(days=1)
semana_passada = agora - timedelta(weeks=1)
daqui_duas_horas = agora + timedelta(hours=2)
print(amanha)
print(semana_passada)
print(daqui_duas_horas)


# ----------------------------------------------------------------------
# 7. Diferença entre duas datas
# ----------------------------------------------------------------------

# Subtrair duas datas devolve um timedelta
diferenca = date(2024, 12, 25) - date(2024, 12, 1)
print(diferenca)        # 24 days, 0:00:00
print(diferenca.days)   # 24

idade_em_dias = (date.today() - aniversario).days
print(idade_em_dias)


# ----------------------------------------------------------------------
# REVISÃO RÁPIDA (tente responder antes de ler a resposta)
# ----------------------------------------------------------------------
# P: Qual a diferença entre strftime e strptime?
# R: strftime: data para texto (Formatar). strptime: texto para data (Parse).
#
# P: Como calcular a data de amanhã?
# R: datetime.now() + timedelta(days=1)
