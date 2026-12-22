# From Zero to Python Dev

Meu repositório de estudos de Python, do básico até AWS, testes e arquitetura.
São 99 arquivos em 22 fases, cada um sobre um único assunto.

## Como cada arquivo é organizado

Todos seguem o mesmo formato, para facilitar a revisão:

1. **Em uma frase**: a ideia principal
2. **Conceito**: explicação curta (quando precisa)
3. **Neste arquivo**: sumário das seções
4. **Seções numeradas**: código comentado, com o resultado esperado ao lado
5. **Revisão rápida**: perguntas e respostas no final

## Como revisar

1. Leia o topo do arquivo e tente lembrar do assunto antes de descer.
2. Rode o arquivo e compare a saída com os comentários.
3. Mude um valor, tente prever o resultado e rode de novo.
4. Responda às perguntas do final sem olhar a resposta.
5. Acertou tudo? Marque a fase na lista abaixo.

## Progresso

- [ ] Fase 01: Fundamentos
- [ ] Fase 02: Estruturas de dados
- [ ] Fase 03: Repetição e iteração
- [ ] Fase 04: Funções
- [ ] Fase 05: Python moderno
- [ ] Fase 06: Orientação a objetos
- [ ] Fase 07: Decorators
- [ ] Fase 08: Iterators e generators
- [ ] Fase 09: Erros
- [ ] Fase 10: Módulos e organização
- [ ] Fase 11: Arquivos e dados
- [ ] Fase 12: Ambiente Python
- [ ] Fase 13: Biblioteca padrão
- [ ] Fase 14: HTTP e APIs
- [ ] Fase 15: Async
- [ ] Fase 16: Banco de dados
- [ ] Fase 17: AWS
- [ ] Fase 18: Testes com pytest
- [ ] Fase 19: Tipagem
- [ ] Fase 20: Projeto
- [ ] Fase 21: Logging
- [ ] Fase 22: Arquitetura

## Conteúdo

### Fase 01: Fundamentos

Tipos, variáveis, operadores, if e strings.

| Arquivo | Em uma frase |
|---|---|
| [01 - Tipos de dados](fase_01_fundamentos/01_tipos_de_dados.py) | Todo valor em Python tem um tipo, e o tipo define o que dá para fazer com ele. |
| [02 - Variáveis](fase_01_fundamentos/02_variaveis.py) | Variável é um nome que aponta para um valor na memória. |
| [03 - Operadores](fase_01_fundamentos/03_operadores.py) | Símbolos que fazem contas e juntam valores. |
| [04 - Comparações](fase_01_fundamentos/04_comparacoes.py) | Comparar dois valores sempre resulta em True ou False. |
| [05 - Operadores lógicos](fase_01_fundamentos/05_operadores_logicos.py) | and, or, not e in combinam condições. |
| [06 - Condicionais](fase_01_fundamentos/06_condicionais.py) | if, elif e else escolhem qual bloco de código vai executar. |
| [07 - Strings](fase_01_fundamentos/07_strings.py) | String é texto: uma sequência imutável de caracteres. |

### Fase 02: Estruturas de dados

Lista, tupla, dicionário e set.

| Arquivo | Em uma frase |
|---|---|
| [08 - Listas](fase_02_estruturas_de_dados/08_listas.py) | Coleção ordenada e mutável, que aceita itens repetidos. |
| [09 - Tuplas](fase_02_estruturas_de_dados/09_tuplas.py) | Coleção ordenada e IMUTÁVEL, para dados que não devem mudar. |
| [10 - Dicionários](fase_02_estruturas_de_dados/10_dicionarios.py) | Coleção de pares chave: valor, com busca rápida pela chave. |
| [11 - Sets](fase_02_estruturas_de_dados/11_sets.py) | Coleção SEM ordem e SEM repetição. |

### Fase 03: Repetição e iteração

For, while e as funções que ajudam nos loops.

| Arquivo | Em uma frase |
|---|---|
| [12 - Loop for](fase_03_repeticao_e_iteracao/12_for.py) | Percorre, item por item, qualquer coisa iterável. |
| [13 - Loop while](fase_03_repeticao_e_iteracao/13_while.py) | Repete enquanto a condição for verdadeira. |
| [14 - Break e continue](fase_03_repeticao_e_iteracao/14_break_continue.py) | break encerra o loop; continue pula para a próxima volta. |
| [15 - Range](fase_03_repeticao_e_iteracao/15_range.py) | Gera uma sequência de números sem criar a lista inteira na memória. |
| [16 - Enumerate](fase_03_repeticao_e_iteracao/16_enumerate.py) | Entrega o índice e o valor juntos durante o loop. |
| [17 - Zip](fase_03_repeticao_e_iteracao/17_zip.py) | Junta duas ou mais coleções em pares. |
| [18 - Desempacotamento](fase_03_repeticao_e_iteracao/18_desempacotamento.py) | Extrai os itens de uma coleção direto para várias variáveis. |

### Fase 04: Funções

Parâmetros, escopo, *args/**kwargs e closures.

| Arquivo | Em uma frase |
|---|---|
| [19 - Funções](fase_04_funcoes/19_funcoes.py) | Bloco de código com nome, que pode ser reutilizado. |
| [20 - Parâmetros](fase_04_funcoes/20_parametros.py) | As várias formas de passar dados para uma função. |
| [21 - Escopo](fase_04_funcoes/21_escopo.py) | Define de onde cada variável pode ser acessada. |
| [22 - \*args e \*\*kwargs](fase_04_funcoes/22_args_kwargs.py) | Permitem que a função receba quantos argumentos quiser. |
| [23 - Higher order functions](fase_04_funcoes/23_higher_order_functions.py) | Funções que recebem ou devolvem outras funções. |
| [24 - Closures](fase_04_funcoes/24_closures.py) | Função que lembra das variáveis do lugar onde foi criada. |

### Fase 05: Python moderno

Comprehensions, lambda, map/filter e truthy/falsy.

| Arquivo | Em uma frase |
|---|---|
| [25 - List comprehension](fase_05_python_moderno/25_list_comprehension.py) | Cria uma lista em uma linha, a partir de outro iterável. |
| [26 - Dict e set comprehension](fase_05_python_moderno/26_dict_comprehension.py) | A mesma ideia da list comprehension, para dicionários e sets. |
| [27 - Lambda](fase_05_python_moderno/27_lambda.py) | Função anônima de uma linha só. |
| [28 - Sorted, any e all](fase_05_python_moderno/28_sorted_any_all.py) | Ordenar e testar condições em coleções inteiras. |
| [29 - Map, filter e reduce](fase_05_python_moderno/29_map_filter_reduce.py) | Transformar, selecionar e acumular itens. |
| [30 - Truthy e falsy](fase_05_python_moderno/30_truthy_e_falsy.py) | Todo valor pode ser tratado como verdadeiro ou falso. |

### Fase 06: Orientação a objetos

Classes, herança, polimorfismo e dunders.

| Arquivo | Em uma frase |
|---|---|
| [31 - Classes e objetos](fase_06_orientacao_a_objetos/31_classes_e_objetos.py) | Classe é o molde; objeto é o que se cria a partir dele. |
| [32 - Atributos e métodos](fase_06_orientacao_a_objetos/32_atributos_e_metodos.py) | Atributos são os dados do objeto; métodos são suas ações. |
| [33 - Encapsulamento](fase_06_orientacao_a_objetos/33_encapsulamento.py) | Controlar o acesso aos dados internos do objeto. |
| [34 - Herança](fase_06_orientacao_a_objetos/34_heranca.py) | Uma classe reaproveita atributos e métodos de outra. |
| [35 - Polimorfismo](fase_06_orientacao_a_objetos/35_polimorfismo.py) | O mesmo método se comporta diferente em cada objeto. |
| [36 - Properties](fase_06_orientacao_a_objetos/36_properties.py) | Um método que se usa como se fosse atributo. |
| [37 - @staticmethod e @classmethod](fase_06_orientacao_a_objetos/37_staticmethod_e_classmethod.py) | Métodos que não dependem de um objeto específico. |
| [38 - Dataclasses](fase_06_orientacao_a_objetos/38_dataclasses.py) | Geram sozinhas o código repetitivo de classes que guardam dados. |
| [39 - Dunder methods](fase_06_orientacao_a_objetos/39_dunder_methods.py) | Métodos especiais que ligam seu objeto às operações do Python. |
| [40 - Classes abstratas](fase_06_orientacao_a_objetos/40_classes_abstratas.py) | Um contrato que as subclasses são obrigadas a cumprir. |
| [41 - Enums](fase_06_orientacao_a_objetos/41_enums.py) | Conjunto fixo de opções com nome. |

### Fase 07: Decorators

Adicionar comportamento a funções.

| Arquivo | Em uma frase |
|---|---|
| [42 - Decorators](fase_07_decorators/42_decorators.py) | Função que adiciona comportamento a outra sem mudar o código dela. |

### Fase 08: Iterators e generators

Produzir valores sob demanda.

| Arquivo | Em uma frase |
|---|---|
| [43 - Iterators](fase_08_iterators_e_generators/43_iterators.py) | Objeto que sabe entregar o próximo item. |
| [44 - Generators](fase_08_iterators_e_generators/44_generators.py) | Função que entrega um valor por vez usando yield. |
| [45 - Generator expressions](fase_08_iterators_e_generators/45_generator_expressions.py) | List comprehension com parênteses: gera sob demanda. |

### Fase 09: Erros

Tratar, lançar e reconhecer exceções.

| Arquivo | Em uma frase |
|---|---|
| [46 - Try, except, else e finally](fase_09_erros/46_try_except_finally_else.py) | Tratar erros sem derrubar o programa. |
| [47 - Raise e exceções próprias](fase_09_erros/47_raise_exceptions_customizadas.py) | Lançar erros de propósito e criar os seus. |
| [48 - Exceções comuns](fase_09_erros/48_exceptions_comuns.py) | Os erros que mais aparecem e o que cada um quer dizer. |

### Fase 10: Módulos e organização

Dividir o código em arquivos.

| Arquivo | Em uma frase |
|---|---|
| [49 - Imports](fase_10_modulos_e_organizacao/49_imports.py) | Trazer código de outros módulos para o seu. |
| [50 - Módulos e packages](fase_10_modulos_e_organizacao/50_modulos_packages.py) | Módulo é um arquivo .py; package é uma pasta de módulos. |
| [51 - if \_\_name\_\_ == "\_\_main\_\_"](fase_10_modulos_e_organizacao/51_name_main.py) | Separa o que roda na execução direta do que roda no import. |

### Fase 11: Arquivos e dados

Texto, JSON, CSV, pastas e datas.

| Arquivo | Em uma frase |
|---|---|
| [52 - Leitura e escrita de arquivos](fase_11_arquivos_e_dados/52_with_open_leitura_escrita.py) | Abrir, ler e gravar arquivos de texto com segurança. |
| [53 - JSON](fase_11_arquivos_e_dados/53_json.py) | Converter entre dicionário Python e texto JSON. |
| [54 - CSV](fase_11_arquivos_e_dados/54_csv.py) | Ler e gravar dados em formato de planilha. |
| [55 - Pathlib](fase_11_arquivos_e_dados/55_pathlib.py) | Trabalhar com caminhos de arquivos usando objetos. |
| [56 - Módulo os](fase_11_arquivos_e_dados/56_os.py) | Conversar com o sistema operacional. |
| [57 - Datetime](fase_11_arquivos_e_dados/57_datetime.py) | Trabalhar com datas e horas. |

### Fase 12: Ambiente Python

Venv, pip e configurações.

| Arquivo | Em uma frase |
|---|---|
| [58 - Venv](fase_12_ambiente_python/58_venv.py) | Um ambiente Python isolado para cada projeto. |
| [59 - Pip](fase_12_ambiente_python/59_pip.py) | Instala e gerencia bibliotecas externas. |
| [60 - requirements.txt](fase_12_ambiente_python/60_requirements_txt.py) | A lista de dependências do projeto. |
| [61 - Dotenv](fase_12_ambiente_python/61_dotenv.py) | Guardar senhas e configurações fora do código. |
| [62 - Variáveis de ambiente](fase_12_ambiente_python/62_variaveis_de_ambiente.py) | Configurações que vivem no sistema, não no código. |

### Fase 13: Biblioteca padrão

Math, time, typing e collections.

| Arquivo | Em uma frase |
|---|---|
| [63 - Math](fase_13_biblioteca_padrao/63_math.py) | Funções matemáticas além das operações básicas. |
| [64 - Time](fase_13_biblioteca_padrao/64_time.py) | Pausar o programa e medir tempo de execução. |
| [65 - Typing (introdução)](fase_13_biblioteca_padrao/65_typing.py) | Anotar os tipos esperados no código. |
| [66 - Collections](fase_13_biblioteca_padrao/66_collections.py) | Versões especializadas de dict, lista e tupla. |

### Fase 14: HTTP e APIs

Consumir APIs com requests.

| Arquivo | Em uma frase |
|---|---|
| [67 - Métodos HTTP](fase_14_http_e_apis/67_http_methods.py) | O verbo diz à API o que você quer fazer. |
| [68 - Status codes](fase_14_http_e_apis/68_status_codes.py) | O número que diz o que aconteceu com a requisição. |
| [69 - Requests](fase_14_http_e_apis/69_requests.py) | A biblioteca mais usada para fazer chamadas HTTP. |
| [70 - Headers](fase_14_http_e_apis/70_headers.py) | Informações extras que acompanham a requisição e a resposta. |
| [71 - Payload e JSON](fase_14_http_e_apis/71_payload_json.py) | O corpo da requisição: os dados de verdade. |
| [72 - Timeout](fase_14_http_e_apis/72_timeout.py) | Limite de tempo para esperar uma resposta. |

### Fase 15: Async

Esperar várias coisas ao mesmo tempo.

| Arquivo | Em uma frase |
|---|---|
| [73 - Async e await](fase_15_async/73_async_await.py) | Fazer outras coisas enquanto espera algo demorado. |
| [74 - Asyncio](fase_15_async/74_asyncio.py) | Gerencia várias tarefas assíncronas ao mesmo tempo. |

### Fase 16: Banco de dados

SQLite e SQLAlchemy.

| Arquivo | Em uma frase |
|---|---|
| [75 - CRUD com SQLite](fase_16_banco_de_dados/75_crud_sqlite.py) | Criar, ler, atualizar e deletar em um banco local. |
| [76 - ORM com SQLAlchemy](fase_16_banco_de_dados/76_orm_sqlalchemy.py) | Usar classes e objetos no lugar de SQL. |

### Fase 17: AWS

Principais serviços com boto3.

| Arquivo | Em uma frase |
|---|---|
| [77 - AWS IAM](fase_17_aws/77_iam.py) | Controla quem pode fazer o quê na conta AWS. |
| [78 - AWS Lambda](fase_17_aws/78_lambda_aws.py) | Roda código sem você cuidar de servidor. |
| [79 - AWS S3](fase_17_aws/79_s3.py) | Armazena arquivos (objetos) em buckets. |
| [80 - AWS Secrets Manager](fase_17_aws/80_secrets_manager.py) | Guarda senhas e chaves de forma segura. |
| [81 - AWS SQS](fase_17_aws/81_sqs.py) | Fila de mensagens entre sistemas. |
| [82 - AWS SNS](fase_17_aws/82_sns.py) | Envia uma mensagem para vários inscritos. |
| [83 - AWS API Gateway](fase_17_aws/83_api_gateway.py) | A porta de entrada das suas APIs na AWS. |
| [84 - AWS CloudWatch](fase_17_aws/84_cloudwatch.py) | Métricas, logs e alarmes da AWS. |

### Fase 18: Testes com pytest

Assertions, fixtures e mock.

| Arquivo | Em uma frase |
|---|---|
| [85 - Assertions](fase_18_testes_pytest/85_assertions.py) | assert verifica se algo é verdade; se não for, o teste falha. |
| [86 - Pytest](fase_18_testes_pytest/86_pytest.py) | O framework de testes mais usado em Python. |
| [87 - Fixtures](fase_18_testes_pytest/87_fixtures.py) | Preparam o que o teste precisa e limpam depois. |
| [88 - Mock](fase_18_testes_pytest/88_mock.py) | Substitui dependências reais por versões falsas no teste. |

### Fase 19: Tipagem

Type hints, mypy e Pydantic.

| Arquivo | Em uma frase |
|---|---|
| [89 - Type hints](fase_19_tipagem/89_type_hints.py) | Anotações que dizem os tipos de entrada e saída. |
| [90 - Optional](fase_19_tipagem/90_optional.py) | Indica que o valor pode ser None. |
| [91 - List, Dict e Union](fase_19_tipagem/91_list_dict_union.py) | Tipar coleções e valores de mais de um tipo. |
| [92 - Mypy](fase_19_tipagem/92_mypy.py) | Encontra erros de tipo sem rodar o código. |
| [93 - Pydantic](fase_19_tipagem/93_pydantic.py) | Valida e converte dados usando type hints. |

### Fase 20: Projeto

Estrutura profissional de pastas.

| Arquivo | Em uma frase |
|---|---|
| [94 - Estrutura profissional de projeto](fase_20_projeto/94_estrutura_profissional.py) | Como organizar pastas e arquivos em um projeto real. |

### Fase 21: Logging

Registrar o que o programa faz.

| Arquivo | Em uma frase |
|---|---|
| [95 - Logging](fase_21_logging/95_logging.py) | Registrar o que acontece no programa, no lugar do print. |

### Fase 22: Arquitetura

SOLID, design patterns e hexagonal.

| Arquivo | Em uma frase |
|---|---|
| [96 - SOLID](fase_22_arquitetura/96_solid.py) | Cinco princípios para classes mais fáceis de manter. |
| [97 - Design patterns](fase_22_arquitetura/97_design_patterns.py) | Soluções conhecidas para problemas comuns de código. |
| [98 - Arquitetura hexagonal](fase_22_arquitetura/98_arquitetura_hexagonal.py) | Separa a regra de negócio do mundo externo. |
| [99 - Interfaces com ABC](fase_22_arquitetura/99_interfaces_abc.py) | Definir contratos formais entre classes. |

### Consulta rápida

- [dir_e_help.md](dir_e_help.md): como explorar qualquer objeto do Python com `dir()` e `help()`
- [REFERENCIA.md](REFERENCIA.md): resumo de consulta com vários recursos da linguagem

## Como rodar

Precisa do Python 3.10 ou superior. As fases 01 a 11 não usam nenhuma biblioteca externa.

```bash
git clone https://github.com/chequinato/from-zero-to-python-dev.git
cd from-zero-to-python-dev

python -m venv .venv
.venv\Scripts\activate          # Windows
source .venv/bin/activate       # Linux/Mac

pip install -r requirements.txt
```

```bash
python fase_01_fundamentos/01_tipos_de_dados.py   # roda um arquivo
pytest                                            # roda os testes da fase 18
mypy fase_19_tipagem/92_mypy.py                   # verifica os tipos
```

- **Fase 11:** os exemplos criam arquivos na pasta `arquivos_exemplo/`, que fica fora do Git.
- **Fases 14 e 15:** precisam de internet. Usam a [JSONPlaceholder](https://jsonplaceholder.typicode.com), uma API gratuita de testes.
- **Fase 17:** precisa de uma conta AWS configurada (`aws configure`). Rodar os arquivos só lista recursos; criar ou apagar na sua conta pode gerar custo.

## Ainda falta estudar

Assuntos que ainda não têm exemplo nas fases:

- [ ] PEP 8 e `input()`
- [ ] `reversed()` e `abs()`
- [ ] Debug com `breakpoint()` / `pdb`
- [ ] `seek()`, `tell()` e `StringIO`
- [ ] Pickle
- [ ] `unittest` e doctest
- [ ] Gerência de memória e GIL
- [ ] Operador walrus (`:=`), `f"{x=}"` e módulo `statistics`
- [ ] Projetos práticos juntando tudo

## Links úteis

- [Documentação do Python](https://docs.python.org/pt-br/3/)
- [Pytest](https://docs.pytest.org/) · [Pydantic](https://docs.pydantic.dev/) · [SQLAlchemy](https://docs.sqlalchemy.org/) · [boto3](https://boto3.amazonaws.com/v1/documentation/api/latest/index.html)

## Licença

Este projeto está sob a [licença MIT](LICENSE).
