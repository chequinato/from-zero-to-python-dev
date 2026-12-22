'''
JSON é o formato mais usado pra trocar dados entre sistemas, APIs,
arquivos de configuração, bancos NoSQL.
Em Python, JSON vira dicionário e dicionário vira JSON.

Como decorar os 4 métodos (o "s" no final é de STRING):
- json.dumps() → dict Python  para string JSON
- json.loads() → string JSON  para dict Python
- json.dump()  → dict Python  para arquivo JSON
- json.load()  → arquivo JSON para dict Python
'''

import json
from pathlib import Path

PASTA = Path("arquivos_exemplo")   # essa pasta está no .gitignore
PASTA.mkdir(exist_ok=True)
CAMINHO = PASTA / "usuario.json"

# Dict → string JSON (dumps)

usuario = {"nome": "João", "email": "joao@email.com", "ativo": True}

json_str = json.dumps(usuario)
print(json_str)         # {"nome": "Jo\u00e3o", ..., "ativo": true} → o acento virou código!
print(type(json_str))   # <class 'str'>

# ensure_ascii=False → preserva acentos
print(json.dumps(usuario, ensure_ascii=False))   # {"nome": "João", ...}

# String JSON → dict (loads)

json_dict = json.loads(json_str)
print(json_dict)         # {'nome': 'João', 'email': 'joao@email.com', 'ativo': True}
print(type(json_dict))   # <class 'dict'>

# Salvando em arquivo (dump)

# indent=4 → deixa o JSON legível ao salvar
with open(CAMINHO, "w", encoding="utf-8") as f:
    json.dump(usuario, f, indent=4, ensure_ascii=False)

# Lendo de arquivo (load)

with open(CAMINHO, "r", encoding="utf-8") as f:
    dados = json.load(f)

print(dados["nome"])   # João
