"""
FASE 19 | 92 - MYPY
========================================================================

EM UMA FRASE: Encontra erros de tipo sem rodar o código.

CONCEITO
  Mypy é um verificador estático de tipos para Python que ajuda
  a encontrar erros de tipo antes de executar o código.

NESTE ARQUIVO
  1. Configuração básica
  2. Verificação de tipos básica
  3. Verificação de retorno
  4. Verificação de parâmetros
  5. Verificação de optional
  6. Verificação de listas
  7. Verificação de dicionários
  8. Type ignore
  9. Cast
  10. Type guards
  11. Verificação de classes
  12. Configuração strict
  13. Melhores práticas
"""

# ----------------------------------------------------------------------
# 1. Configuração básica
# ----------------------------------------------------------------------

# mypy.ini
"""
[mypy]
python_version = 3.9
warn_return_any = True
warn_unused_configs = True
disallow_untyped_defs = True
"""


# ----------------------------------------------------------------------
# 2. Verificação de tipos básica
# ----------------------------------------------------------------------

def soma_correta(a: int, b: int) -> int:
    """Função com tipos corretos"""
    return a + b

def soma_incorreta(a: int, b: int) -> int:
    """Função com erro de tipo (mypy vai reclamar)"""
    return str(a) + str(b)  # type: ignore


# ----------------------------------------------------------------------
# 3. Verificação de retorno
# ----------------------------------------------------------------------

def obter_valor() -> int:
    """Retorna int corretamente"""
    return 42

def obter_valor_errado() -> int:
    """Retorna str quando deveria retornar int (erro mypy)"""
    return "42"  # type: ignore


# ----------------------------------------------------------------------
# 4. Verificação de parâmetros
# ----------------------------------------------------------------------

def processar_string(texto: str) -> str:
    """Processa string corretamente"""
    return texto.upper()

def chamada_correta():
    """Chama função corretamente"""
    return processar_string("hello")

def chamada_incorreta():
    """Chama função com tipo errado (erro mypy)"""
    return processar_string(123)  # type: ignore


# ----------------------------------------------------------------------
# 5. Verificação de optional
# ----------------------------------------------------------------------

from typing import Optional

def obter_usuario(usuario_id: int) -> Optional[str]:
    """Retorna string ou None"""
    if usuario_id == 1:
        return "João"
    return None

def usar_usuario_correto(usuario_id: int) -> str:
    """Usa resultado opcional corretamente"""
    usuario = obter_usuario(usuario_id)
    if usuario is None:
        return "Usuário não encontrado"
    return f"Usuário: {usuario}"

def usar_usuario_incorreto(usuario_id: int) -> str:
    """Não verifica None (erro mypy)"""
    usuario = obter_usuario(usuario_id)
    # O "type: ignore" só cala o mypy: se vier None, ainda dá AttributeError
    return usuario.upper()  # type: ignore


# ----------------------------------------------------------------------
# 6. Verificação de listas
# ----------------------------------------------------------------------

from typing import List

def processar_lista(numeros: List[int]) -> List[int]:
    """Processa lista de inteiros"""
    return [x * 2 for x in numeros]

def chamada_lista_correta():
    """Chama com lista correta"""
    return processar_lista([1, 2, 3])

def chamada_lista_incorreta():
    """Chama com lista incorreta (erro mypy)"""
    return processar_lista(["1", "2", "3"])  # type: ignore


# ----------------------------------------------------------------------
# 7. Verificação de dicionários
# ----------------------------------------------------------------------

from typing import Dict

def processar_dict(dados: Dict[str, int]) -> Dict[str, int]:
    """Processa dicionário"""
    return {k: v * 2 for k, v in dados.items()}

def chamada_dict_correta():
    """Chama com dict correto"""
    return processar_dict({"a": 1, "b": 2})

def chamada_dict_incorreta():
    """Chama com dict incorreto (erro mypy)"""
    return processar_dict({"a": "1", "b": "2"})  # type: ignore


# ----------------------------------------------------------------------
# 8. Type ignore
# ----------------------------------------------------------------------

def funcao_com_type_ignore(valor: int) -> str:
    """Função que usa type: ignore para suprimir erro"""
    # Aqui o ignore é desnecessário (só mostra a sintaxe):
    # use apenas quando o mypy não consegue inferir o tipo
    return str(valor)  # type: ignore


# ----------------------------------------------------------------------
# 9. Cast
# ----------------------------------------------------------------------

from typing import cast

def processar_union(valor: int | str) -> int:
    """Processa valor union com cast"""
    if isinstance(valor, str):
        # Cast para int após verificação
        valor_int = cast(int, int(valor))
        return valor_int * 2
    return valor * 2


# ----------------------------------------------------------------------
# 10. Type guards
# ----------------------------------------------------------------------

from typing import Any, TypeGuard  # TypeGuard: Python 3.10+

def is_string(valor: Any) -> TypeGuard[str]:
    """Type guard para verificar se é string"""
    return isinstance(valor, str)

def processar_com_type_guard(valor: Any) -> str:
    """Usa type guard para refinar tipo"""
    if is_string(valor):
        # mypy sabe que valor é str aqui
        return valor.upper()
    return str(valor)


# ----------------------------------------------------------------------
# 11. Verificação de classes
# ----------------------------------------------------------------------

class Usuario:
    def __init__(self, nome: str, idade: int):
        self.nome = nome
        self.idade = idade
    
    def apresentar(self) -> str:
        return f"Sou {self.nome}, {self.idade} anos"

def processar_usuario(usuario: Usuario) -> str:
    """Processa objeto Usuario"""
    return usuario.apresentar()

def chamada_classe_correta():
    """Chama com objeto correto"""
    usuario = Usuario("João", 30)
    return processar_usuario(usuario)

def chamada_classe_incorreta():
    """Chama com objeto incorreto (erro mypy)"""
    return processar_usuario("João")  # type: ignore


# ----------------------------------------------------------------------
# 12. Configuração strict
# ----------------------------------------------------------------------

# Para habilitar modo strict no mypy.ini:
"""
[mypy]
strict = True
"""

# Isso habilita:
# - disallow_any_generics
# - disallow_subclassing_any
# - disallow_untyped_calls
# - disallow_untyped_defs
# - disallow_incomplete_defs
# - check_untyped_defs
# - no_implicit_optional
# - warn_redundant_casts
# - warn_unused_ignores
# - warn_return_any
# - no_implicit_reexport


# ----------------------------------------------------------------------
# 13. Melhores práticas
# ----------------------------------------------------------------------

"""
MELHORES PRÁTICAS PARA MYPY:

1. Configure mypy no início do projeto
2. Use modo strict quando possível
3. Adicione type hints em todas as funções públicas
4. Use type: ignore apenas quando realmente necessário
5. Corrija erros do mypy em vez de ignorar
6. Use type guards para refinar tipos complexos
7. Configure CI para rodar mypy automaticamente
8. Use stubs para bibliotecas sem type hints
9. Mantenha mypy atualizado
10. Documente decisões de usar type: ignore
"""

if __name__ == "__main__":
    print("=== Mypy Examples ===\n")
    
    # Exemplos de funções
    print(soma_correta(2, 3))
    print(obter_valor())
    
    # Exemplos de optional
    print(usar_usuario_correto(1))
    print(usar_usuario_correto(99))
    
    # Exemplos de listas
    print(chamada_lista_correta())
    
    # Exemplos de classes
    print(chamada_classe_correta())
    
    print("\nPara verificar tipos com mypy:")
    print("mypy fase_19_tipagem/92_mypy.py")
    print("mypy --strict fase_19_tipagem/92_mypy.py")


# ----------------------------------------------------------------------
# REVISÃO RÁPIDA (tente responder antes de ler a resposta)
# ----------------------------------------------------------------------
# P: O mypy muda a execução do programa?
# R: Não, só analisa o código.
#
# P: Quando usar # type: ignore?
# R: Raramente: quando o mypy erra e não há outra saída.
