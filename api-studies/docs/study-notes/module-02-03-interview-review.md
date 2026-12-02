# API Studies — Modules 02 & 03 | Interview Review

REST API Design e FastAPI Fundamentals — revisão para entrevistas de estágio e backend júnior.

## 1. O que é REST?

REST (Representational State Transfer) é um estilo arquitetural para sistemas distribuídos, baseado em restrições que orientam a comunicação e a organização dos recursos. HTTP é um protocolo; REST é um estilo arquitetural; FastAPI é um framework. Usar HTTP e FastAPI não garante, por si só, que uma API seja RESTful.

### Quais são as restrições REST?

| Restrição | Explicação |
|---|---|
| Client-Server | Separa as responsabilidades do cliente e do servidor. |
| Stateless | Cada requisição contém o contexto necessário, sem depender de uma sessão de cliente mantida no servidor. |
| Cacheable | As respostas indicam se podem ser reutilizadas em cache. |
| Uniform Interface | Interface uniforme: identificação de recursos, manipulação por representações, mensagens autodescritivas e hipermídia como motor do estado da aplicação. |
| Layered System | Permite camadas intermediárias sem exigir que o cliente conheça toda a arquitetura. |
| Code on Demand | Permite disponibilizar código executável ao cliente; é opcional. |

Nesta etapa praticamos principalmente recursos, contratos e stateless. As demais restrições serão reforçadas posteriormente. A Products API segue convenções REST, mas não implementamos hipermídia nem demonstramos conformidade com todas as restrições.

**Stateless significa que o servidor não pode armazenar dados?** Não. O servidor pode armazenar produtos, contas e pedidos. O que não deve fazer é depender do contexto de sessão de requisições anteriores do cliente. Em endpoints protegidos por Bearer Token, cada requisição precisa apresentar as credenciais exigidas.

## 2. O que é API Design?

É o planejamento da interface e do contrato da API: recursos, caminhos, métodos, parâmetros, schemas, respostas, erros e regras de negócio. A URL identifica o recurso; o método HTTP expressa a operação.

| Método | Rota | Finalidade |
|---|---|---|
| GET | /products | Listar ou filtrar produtos |
| GET | /products/{product_id} | Consultar um produto |
| POST | /products | Criar um produto |
| PUT | /products/{product_id} | Substituir os atributos editáveis |
| PATCH | /products/{product_id} | Atualizar parcialmente |
| DELETE | /products/{product_id} | Excluir |

Preferimos substantivos no plural, como `/products`, em vez de caminhos como `/getProducts`. É uma convenção de design, não uma restrição REST isolada.

**Nested Resources:** `/categories/3/products` representa produtos associados à categoria 3. O relacionamento foi estudado no design, não implementado na Products API.

**Filtros:** `/products?active=true&min_stock=10` combina critérios de consulta. Uma coleção sem resultados retorna 200 com `[]`; um recurso individual inexistente retorna 404.

## 3. O que são FastAPI, Uvicorn e ASGI?

- **FastAPI:** framework Python para desenvolvimento de APIs, com roteamento, validação automática e geração de documentação OpenAPI.
- **Uvicorn:** servidor ASGI que recebe requisições HTTP e executa a aplicação.
- **ASGI:** padrão de comunicação entre servidores e aplicações Python com suporte a operações assíncronas.
- **Pydantic:** biblioteca Python para modelagem, validação, conversão e serialização de dados.

Fluxo: cliente HTTP → Uvicorn → interface ASGI → FastAPI → validação e função do endpoint → resposta HTTP.

Comando utilizado na raiz do repositório:

```powershell
fastapi dev api-studies/projects/products-api/main.py
```

O modo dev habilita recarregamento automático. Ainda não estudamos concorrência nem programação assíncrona em profundidade.

## 4. Como funcionam rotas e decoradores?

```python
from fastapi import FastAPI

app = FastAPI()

@app.get('/example')
def example():
    return {'message': 'Hello'}
```

`app` é a instância da aplicação. O decorador registra a operação GET no caminho `/example`. O FastAPI chama a função associada quando recebe uma requisição correspondente e constrói uma resposta HTTP, normalmente serializando os dados em JSON.

**Erro comum:** `return {products}` tenta construir um set com uma lista, que não é hashable. Para retornar a lista diretamente, use `return products`.

## 5. Como o FastAPI identifica Path, Query e Body?

```python
@app.put('/products/{product_id}')
def replace_product(product_id: int, product: ProductCreate):
    ...
```

`product_id` está no caminho e é um Path Parameter. `product` é um modelo Pydantic e, neste exemplo, é recebido no Request Body. Um parâmetro simples que não aparece no caminho é normalmente interpretado como Query Parameter, salvo configuração explícita em contrário.

```python
@app.get('/products')
def list_products(active: bool | None = None,
                  max_price: float | None = None,
                  min_stock: int | None = None):
    ...
```

O valor padrão `None` permite omitir o filtro. Use `is not None` para distinguir `False` de ausência do filtro. A anotação `bool | None` admite o tipo None; o valor padrão determina a possibilidade de omissão neste caso.

**Por que `/products/abc` retorna 422?** O FastAPI valida e converte o parâmetro anotado como `int` antes de executar a função. Não precisamos de `isinstance` manual para esse caso.

## 6. Como tratar erros?

```python
from fastapi import HTTPException

@app.get('/products/{product_id}')
def get_product(product_id: int):
    for product in products:
        if product['id'] == product_id:
            return product
    raise HTTPException(status_code=404, detail='Product not found')
```

`HTTPException` interrompe a operação e é tratada pelo FastAPI como uma resposta HTTP de erro. O 404 deve ser disparado somente após terminar a busca, nunca ao encontrar o primeiro elemento diferente.

| Status | Aplicação |
|---|---|
| 200 OK | Consulta ou atualização bem-sucedida |
| 201 Created | Cadastro bem-sucedido |
| 204 No Content | Exclusão bem-sucedida sem corpo |
| 404 Not Found | Produto individual inexistente |
| 422 Unprocessable Content | Dados ou parâmetros inválidos conforme a validação |
| 500 Internal Server Error | Falha interna inesperada |

## 7. O que é Pydantic e para que serve BaseModel?

`BaseModel` é a classe base utilizada para definir modelos com campos tipados. O FastAPI integra esses modelos à validação do Request Body e à geração da especificação OpenAPI.

```python
from pydantic import BaseModel

class ProductCreate(BaseModel):
    name: str
    price: float
    stock: int = 0

class ProductUpdate(BaseModel):
    name: str | None = None
    price: float | None = None
    stock: int | None = None
```

O primeiro schema exige nome e preço; o estoque pode ser omitido e assume zero. O segundo permite atualizar campos individualmente. ID e active são controlados pelo servidor.

| Declaração | Pode omitir? | Aceita None? |
|---|---|---|
| `stock: int` | Não | Não |
| `stock: int = 0` | Sim | Não |
| `stock: int \| None = None` | Sim | Sim |
| `stock: int \| None` | Não | Sim |

Os modelos atuais validam tipos, mas ainda não aplicam todas as regras de negócio: nome não vazio, preço positivo e estoque não negativo. A validação avançada pertence ao módulo 04.

## 8. O que é model_dump()?

É um método de modelos Pydantic que produz uma representação em dicionário Python para os modelos utilizados neste projeto. `model_dump_json()` produz uma string JSON.

```python
product = ProductUpdate(stock=15)
product.model_dump()
# {'name': None, 'price': None, 'stock': 15}
product.model_dump(exclude_unset=True)
# {'stock': 15}
```

`exclude_unset=True` exclui campos não informados explicitamente; `exclude_none=True` exclui campos cujo valor é None. Um campo explicitamente enviado como null não é excluído por `exclude_unset`.

## 9. Como funciona o CRUD implementado?

**GET:** busca ou filtra a lista de dicionários. Filtros sucessivos atuam sobre a lista resultante, sem modificar a original. A busca individual retorna um dicionário, não uma lista.

**POST:** recebe `ProductCreate`, calcula um ID, determina active, constrói o dicionário, adiciona à lista e retorna 201. `max((p['id'] for p in products), default=0) + 1` é uma estratégia didática, não segura para concorrência nem garantia contra reutilização de IDs.

**PUT:** recebe o ID e todos os atributos editáveis do contrato, substitui os dados armazenados, preserva o ID e recalcula active. Nesta API, se stock for omitido, assume zero.

**PATCH:** recebe `ProductUpdate`, converte apenas os campos informados com `model_dump(exclude_unset=True)` e atualiza o dicionário armazenado com `update()`. Os campos omitidos permanecem inalterados.

**DELETE:** localiza o produto, remove da lista e encerra a função com `return`, usando `status_code=204`. Sem esse return, a execução poderia chegar ao 404 mesmo após excluir o produto.

Regra de negócio escolhida para o exercício: `active = stock > 0`. Em sistemas comerciais reais, status administrativo e disponibilidade podem ser independentes.

**PUT e DELETE são idempotentes?** Sim, segundo sua semântica HTTP. Repetir a mesma operação tem o mesmo efeito pretendido, embora o segundo DELETE possa retornar 404. POST não é idempotente por definição; PATCH não tem garantia geral de idempotência, embora atribuições simples como as deste exercício possam ser idempotentes.

## 10. Qual é a diferença entre OpenAPI, Swagger UI e ReDoc?

- **OpenAPI:** especificação padronizada que descreve o contrato de uma API HTTP: operações, parâmetros, schemas e respostas documentadas. Não descreve toda a implementação Python.
- **Swagger UI:** interface visual e interativa que interpreta OpenAPI e permite executar requisições HTTP reais.
- **ReDoc:** interface de documentação de referência que apresenta a especificação OpenAPI de forma organizada para leitura e consulta.
- **Postman:** cliente HTTP para consumir, explorar e testar APIs; também pode importar contratos OpenAPI.

| Endereço local | Finalidade |
|---|---|
| `/openapi.json` | Documento OpenAPI gerado pelo FastAPI |
| `/docs` | Swagger UI |
| `/redoc` | ReDoc |

O FastAPI gera o contrato a partir das declarações da aplicação. Swagger UI e ReDoc interpretam o mesmo documento. Nenhuma dessas interfaces é necessária para executar os endpoints: o Postman continua podendo consumir a API se elas forem desabilitadas.

No OpenAPI, procure `info`, `paths`, `parameters`, `requestBody`, `responses` e `components/schemas`. Um Path Parameter aparece com `in: path`; Query Parameter com `in: query`.

## 11. Como personalizar a documentação?

```python
app = FastAPI(
    title='Products API',
    description='REST API for product and inventory management.',
    version='0.1.0',
)
```

São argumentos nomeados do construtor, não um dicionário. A versão identifica a aplicação, não a versão do FastAPI ou do OpenAPI.

```python
@app.get(
    '/products/{product_id}',
    tags=['Products'],
    summary='Get product by ID',
    description='Retrieve a specific product by its identifier.',
    responses={404: {'description': 'Product not found'}},
)
```

`tags` agrupa operações; `summary` resume; `description` detalha; `responses` documenta respostas adicionais. Documentar 404 não faz a API retornar 404 automaticamente. A lógica e a HTTPException implementam o erro. O FastAPI não deduz todas as exceções possíveis a partir do corpo da função.

## 12. Como explicar a experiência prática em entrevista?

Desenvolvi uma API de gerenciamento de produtos em FastAPI, com CRUD em memória, filtros opcionais, Path Parameters, schemas Pydantic, tratamento de exceções e documentação OpenAPI personalizada. Validei manualmente os endpoints no Swagger UI, incluindo situações de sucesso, recursos inexistentes e parâmetros inválidos. Estou evoluindo a aplicação para validações mais completas, arquitetura organizada e persistência em banco de dados.

Não afirmar que a versão atual utiliza banco, autenticação real, Docker, testes automatizados ou arquitetura de produção. Os dados em memória são perdidos quando o processo reinicia.

## 13. Limitações e próximos módulos

- Módulo 04: Decimal para valores monetários, validações de campos, rejeição de null explícito no PATCH, response models e schemas específicos. Atualmente stock null pode corromper o estado em memória e provocar erro 500.
- Módulo 05: refatoração, separação de responsabilidades, paginação, ordenação, versionamento e avaliação integrada.
- Módulo 06: persistência e integração com banco de dados; geração robusta de IDs.
- Desafio DIO: avaliar ao final do módulo 05 ou 06, conforme o enunciado.

## 14. Perguntas para praticar sem consultar as respostas

1. Diferencie HTTP, REST e FastAPI.
2. Explique stateless e sua relação com autenticação e persistência.
3. Diferencie Path Parameter, Query Parameter e Request Body.
4. Como o FastAPI valida um identificador inteiro?
5. Por que retornar 200 com [] em uma consulta sem resultados?
6. O que é Pydantic e qual sua relação com FastAPI?
7. Diferencie campo opcional de campo que aceita None.
8. O que faz model_dump(exclude_unset=True)?
9. Diferencie PUT e PATCH e explique idempotência.
10. Por que a exclusão retorna 204 e não possui corpo?
11. Diferencie Uvicorn e ASGI.
12. Diferencie OpenAPI, Swagger UI e ReDoc.
13. A API funciona sem Swagger UI? Justifique.
14. Qual a diferença entre responses e HTTPException?
15. Como você implementou o CRUD e quais são suas limitações?

## Registro de progresso

Módulos 02 e 03 concluídos no escopo introdutório. Seis operações CRUD implementadas e testes manuais confirmados pelo estudante. Avaliação integrada adiada para o final do módulo 05; nenhuma nota numérica atribuída nesta etapa.
