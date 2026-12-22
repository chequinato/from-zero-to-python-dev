"""
FASE 16 | 76 - ORM COM SQLALCHEMY
========================================================================

EM UMA FRASE: Usar classes e objetos no lugar de SQL.

CONCEITO
  ORM (Object-Relational Mapping) é uma camada que traduz suas tabelas do banco em classes Python, e suas linhas em objetos.
  Em vez de escrever SQL cru (INSERT INTO...), você trabalha com objetos Python normais e o SQLAlchemy gera o SQL por trás dos panos.
  Fica mais próximo da lógica orientada a objetos, mais fácil de trocar de banco (sqlite → postgres) sem reescrever tudo.

NESTE ARQUIVO
  1. Definindo uma tabela como classe (MODEL)
  2. Criando o "engine" e a tabela de verdade
  3. Session - é por ela que você conversa com o banco
  4. Create
  5. Read
  6. Update
  7. Delete
"""

# Instalação: pip install sqlalchemy


# ----------------------------------------------------------------------
# 1. Definindo uma tabela como classe (MODEL)
# ----------------------------------------------------------------------

from sqlalchemy import create_engine, Column, Integer, String, Float
from sqlalchemy.orm import declarative_base, sessionmaker

Base = declarative_base() # classe base de onde todas as tabelas herdam

class Produto(Base):
    __tablename__ = 'produtos'

    id = Column(Integer, primary_key=True, autoincrement=True)
    nome = Column(String, nullable=False)
    preco = Column(Float, nullable=False)
    estoque = Column(Integer, nullable=False)

    def __repr__(self): # o repr define como o objeto deve ser representado como texto:
        return f"Produto(id={self.id}, nome='{self.nome}', preco={self.preco})"

# a classe Produto é literalmente a tabela produtos do banco, cada column é uma coluna e cada instância vira uma linha


# ----------------------------------------------------------------------
# 2. Criando o "engine" e a tabela de verdade
# ----------------------------------------------------------------------

engine = create_engine('sqlite:///banco_orm.db')  # troca só essa string pra mudar de banco
Base.metadata.create_all(engine) # cria a tabela de fato, se não existir


# ----------------------------------------------------------------------
# 3. Session - é por ela que você conversa com o banco
# ----------------------------------------------------------------------

Sessao = sessionmaker(bind=engine)
sessao = Sessao()


# ----------------------------------------------------------------------
# 4. Create
# ----------------------------------------------------------------------

novo_produto = Produto(nome="Mouse", preco=70, estoque=30)
sessao.add(novo_produto)
sessao.commit()

id_produto = novo_produto.id
print(id_produto)  # o id já vem preenchido depois do commit


# ----------------------------------------------------------------------
# 5. Read
# ----------------------------------------------------------------------

todos = sessao.query(Produto).all()
print(todos) # [Produto(id=1, nome='Mouse', preco=70.0)]

um = sessao.query(Produto).filter_by(id=id_produto).first()
print(um)

caros = sessao.query(Produto).filter(Produto.preco > 100).all()
print(caros) # [] → o mouse custa 70


# ----------------------------------------------------------------------
# 6. Update
# ----------------------------------------------------------------------

produto = sessao.query(Produto).filter_by(id=id_produto).first()
produto.estoque = 25
sessao.commit()  # o SQLAlchemy detecta a mudança no objeto e gera o UPDATE sozinho


# ----------------------------------------------------------------------
# 7. Delete
# ----------------------------------------------------------------------

produto = sessao.query(Produto).filter_by(id=id_produto).first()
sessao.delete(produto)
sessao.commit()

sessao.close() # sempre feche a sessão no final


# ----------------------------------------------------------------------
# REVISÃO RÁPIDA (tente responder antes de ler a resposta)
# ----------------------------------------------------------------------
# P: O que a classe e a instância representam?
# R: A classe é a tabela; cada instância é uma linha.
#
# P: Para que serve a session?
# R: É a conversa com o banco: junta as mudanças e grava no commit.
