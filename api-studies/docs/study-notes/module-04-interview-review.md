# API Studies — Module 04 | Interview Review

Pydantic & Validation — revisão para entrevistas de estágio e backend júnior.

## 1. O que é Pydantic?

Pydantic é uma biblioteca Python para modelagem, validação, conversão e serialização de dados. FastAPI integra esses modelos à validação das requisições, à serialização das respostas e à geração da documentação OpenAPI.

### BaseModel e POO

`BaseModel` é a classe base da qual herdamos funcionalidades de inicialização, validação, conversão e serialização. Não é o próprio `__init__`: fornece, entre outras funcionalidades, o mecanismo de inicialização do modelo.

```python
from pydantic import BaseModel

class Product(BaseModel):
    name: str
    stock: int

product = Product(name="Keyboard", stock="20")
# product.stock == 20 (int)
```

Em uma classe Python convencional, type hints não validam valores automaticamente em tempo de execução. No Pydantic, a entrada incompatível gera `ValidationError`; na validação de uma requisição pelo FastAPI, normalmente resulta em HTTP 422.

**Schema:** estrutura que define campos, tipos e restrições de um contrato de dados. Pydantic não é exclusivo de APIs.

## 2. Field e validação declarativa

```python
from decimal import Decimal
from pydantic import BaseModel, Field

class ProductCreate(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    price: Decimal = Field(gt=0, max_digits=10, decimal_places=2)
    stock: int = Field(ge=0, default=0)
```

| Argumento               | Significado                               |
| ----------------------- | ----------------------------------------- |
| gt                      | Greater than: maior que                   |
| ge                      | Greater than or equal: maior ou igual     |
| lt                      | Less than: menor que                      |
| le                      | Less than or equal: menor ou igual        |
| min_length / max_length | Comprimento mínimo / máximo               |
| default                 | Valor padrão                              |
| max_digits              | Limite de dígitos decimais                |
| decimal_places          | Limite de casas decimais                  |
| strict                  | Restringe a conversão automática de tipos |
| description             | Descrição do campo                        |

`price` deve ser positivo; `stock` pode ser zero. Nome e preço são obrigatórios; estoque pode ser omitido. Validar tipos não basta para validar regras de negócio. As restrições declarativas aparecem no JSON Schema incorporado ao OpenAPI, por exemplo `minimum`, `exclusiveMinimum` e `minLength`.

## 3. Decimal e valores monetários

```python
0.1 + 0.2  # 0.30000000000000004
Decimal("0.1") + Decimal("0.2")  # Decimal('0.3')
```

`float` usa representação binária aproximada. `Decimal`, da biblioteca padrão, permite aritmética decimal com precisão configurável. Ao construir preços manualmente, prefira `Decimal("149.90")` a `Decimal(149.90)`, que incorpora a aproximação do float. Uma string isolada não é um Decimal.

Na Products API, os preços iniciais, os schemas e o filtro `max_price` utilizam Decimal. `max_digits=10` e `decimal_places=2` limitam o valor; não arredondam automaticamente. Com o contrato adotado, `0.01` é válido, `0`, `-1` e `1.999` não são. O maior valor permitido é `99999999.99`. Zeros decimais finais não são contados da mesma maneira que dígitos significativos na validação do Pydantic.

Com um Response Model Pydantic, Decimal é serializado por padrão como string JSON, por exemplo `"149.90"`. O tipo interno permanece Decimal.

## 4. Field validators e normalização

```python
from pydantic import field_validator

@field_validator("name")
@classmethod
def validate_name(cls, value: str) -> str:
    value = value.strip()
    if not value:
        raise ValueError("Product name cannot be blank")
    return value
```

O decorador associa o método ao campo pelo **nome do atributo**, não pelo `Field()` nem pelo nome do método. `@classmethod` recebe a classe (`cls`) e é a forma explícita recomendada nesse contexto. O Pydantic chama o validator automaticamente; não é preciso invocá-lo no endpoint.

O modo padrão `after` executa após a validação interna. Assim, `min_length` e `max_length` são verificados antes do `strip()`. Um nome vazio falha no Field; um nome contendo apenas espaços passa pelo comprimento mínimo, mas falha no validator. O modo `before` permite tratar a entrada bruta antes da validação interna.

Prefira Field para restrições declarativas e validators para lógica personalizada. Um validator associado a vários campos recebe um valor por execução, não todos simultaneamente. Regras que dependam de vários campos em conjunto podem usar `model_validator`, assunto não aprofundado nesta etapa.

## 5. PATCH: omissão não significa null

```python
class ProductUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=1, max_length=100)
    price: Decimal | None = Field(default=None, gt=0, max_digits=10, decimal_places=2)
    stock: int | None = Field(default=None, ge=0)

    @field_validator("name", "price", "stock")
    @classmethod
    def reject_null(cls, value):
        if value is None:
            raise ValueError("Field cannot be null")
        return value

    @field_validator("name")
    @classmethod
    def validate_name(cls, value: str) -> str:
        return ProductBase.validate_name(value)
```

O exemplo depende de `ProductBase`, definido na seção de herança. Por padrão, validators não são executados sobre defaults omitidos. Portanto, `{}` é aceito e `{"stock": null}` é rejeitado. Não use `if not value` para rejeitar nulos: zero é estoque válido. Os validators `after` do nome são executados na ordem declarada, rejeitando None antes do strip.

| Entrada                 | Resultado esperado        |
| ----------------------- | ------------------------- |
| `{}`                    | 200, sem alterações       |
| `{"stock": 0}`          | 200, active passa a false |
| `{"stock": null}`       | 422                       |
| `{"price": -10}`        | 422                       |
| `{"name": "  Mouse  "}` | 200, nome Mouse           |
| `{"name": "   "}`       | 422                       |

### Obrigatoriedade e nulabilidade

| Declaração                  | Pode omitir? | Aceita None antes de validators adicionais? |
| --------------------------- | ------------ | ------------------------------------------- |
| `stock: int`                | Não          | Não                                         |
| `stock: int = 0`            | Sim          | Não                                         |
| `stock: int \| None`        | Não          | Sim                                         |
| `stock: int \| None = None` | Sim          | Sim                                         |

## 6. model_dump e serialização

```python
product = ProductUpdate(stock=0)
product.model_dump()
# {'name': None, 'price': None, 'stock': 0}

product.model_dump(exclude_unset=True)
# {'stock': 0}
```

- `model_dump()` produz um dicionário Python para os nossos modelos.
- `model_dump_json()` produz uma string JSON.
- `exclude_unset=True` exclui campos não fornecidos explicitamente.
- `exclude_none=True` exclui valores None, independentemente de terem sido informados.

Essas opções não são equivalentes. Em um modelo que aceite null explicitamente, `exclude_unset` preserva esse null, enquanto `exclude_none` o remove. Nenhuma delas substitui uma regra de validação.

### Aplicação no endpoint

```python
@app.patch('/products/{product_id}', response_model=ProductResponse)
def update_product(product_id: int, product: ProductUpdate):
    for stored_product in products:
        if product_id == stored_product['id']:
            update_data = product.model_dump(exclude_unset=True)
            stored_product.update(update_data)
            stored_product['active'] = stored_product['stock'] > 0
            return stored_product
    raise HTTPException(status_code=404, detail='Product not found')
```

O modelo é validado antes de executar a função. A atualização preserva campos omitidos e recalcula `active`. A regra de negócio adotada é disponibilidade determinada pelo estoque.

## 7. Response Models

Um Response Model define o contrato de saída. FastAPI usa o modelo para validar, filtrar, serializar e documentar os retornos comuns dos endpoints. Isso também ajuda a evitar exposição de campos internos não declarados no modelo.

| Endpoint                      | response_model         |
| ----------------------------- | ---------------------- |
| GET /products                 | list[ProductResponse]  |
| GET /products/{product_id}    | ProductResponse        |
| POST /products                | ProductResponse        |
| PUT /products/{product_id}    | ProductResponse        |
| PATCH /products/{product_id}  | ProductResponse        |
| DELETE /products/{product_id} | Nenhum (204 sem corpo) |

O tipo depende da estrutura retornada, não do método HTTP. Uma lista vazia é válida para `list[ProductResponse]`. Retornar uma lista quando o contrato exige um objeto pode causar erro de validação de resposta e HTTP 500. Dados inválidos na entrada normalmente geram 422; falhas de validação da saída indicam erro interno.

## 8. Herança e refatoração dos schemas

```python
class ProductBase(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    price: Decimal = Field(gt=0, max_digits=10, decimal_places=2)
    stock: int = Field(ge=0)

    @field_validator("name")
    @classmethod
    def validate_name(cls, value: str) -> str:
        value = value.strip()
        if not value:
            raise ValueError("Product name cannot be blank")
        return value

class ProductCreate(ProductBase):
    stock: int = Field(ge=0, default=0)

class ProductResponse(ProductBase):
    id: int
    active: bool
```

```mermaid
classDiagram
    BaseModel <|-- ProductBase
    ProductBase <|-- ProductCreate
    ProductBase <|-- ProductResponse
    BaseModel <|-- ProductUpdate
```

Herança multinível: ProductCreate herda de ProductBase, que herda de BaseModel. Herança hierárquica: ProductCreate e ProductResponse compartilham a mesma classe pai. Ambas continuam tendo acesso aos métodos de BaseModel. Não precisamos chamar `super().__init__()` nesta estrutura.

ProductCreate sobrescreve o campo stock para acrescentar default zero. ProductResponse mantém stock obrigatório e acrescenta id e active. ProductUpdate possui contrato parcial e permanece separado; reutiliza a lógica de normalização através de uma chamada ao método de ProductBase. As restrições declarativas ainda estão duplicadas no ProductUpdate, por decisão didática.

**DRY:** evitar duplicação desnecessária de conhecimento e lógica. **Refatoração:** melhorar a estrutura interna preservando o comportamento pretendido. Nesta etapa, também reforçamos a validação de saída, tornando o contrato mais restritivo.

## 9. Reforço: documentação dos endpoints

```python
@app.put(
    '/products/{product_id}',
    response_model=ProductResponse,
    tags=['Products'],
    summary='Replace product',
    description='Replace an existing product.',
    responses={404: {'description': 'Product not found'}},
)
```

| Argumento      | Finalidade                      |
| -------------- | ------------------------------- |
| tags           | Agrupar operações               |
| summary        | Título resumido                 |
| description    | Descrição detalhada             |
| responses      | Documentar respostas adicionais |
| response_model | Definir contrato da resposta    |
| status_code    | Configurar status de sucesso    |

`responses` documenta a possibilidade de erro, mas não dispara a exceção. `HTTPException` implementa a resposta de erro. OpenAPI é a especificação do contrato; Swagger UI é a interface interativa; ReDoc é a interface voltada à consulta. A API funciona sem essas interfaces.

## 10. Reforço: status codes HTTP

| Código | Significado                                                                |
| ------ | -------------------------------------------------------------------------- |
| 200    | OK: consulta ou atualização bem-sucedida                                   |
| 201    | Created: recurso criado                                                    |
| 204    | No Content: sucesso sem corpo                                              |
| 400    | Bad Request: requisição inválida                                           |
| 401    | Unauthorized: credenciais ausentes ou inválidas                            |
| 403    | Forbidden: acesso não autorizado                                           |
| 404    | Not Found: recurso inexistente                                             |
| 409    | Conflict: conflito com o estado atual                                      |
| 422    | Unprocessable Content: dados não atendem à validação, no contexto estudado |
| 500    | Internal Server Error: falha interna inesperada                            |

DELETE repetido pode retornar 404 mesmo sendo idempotente quanto ao efeito pretendido. Coleção sem resultados retorna 200 com lista vazia. No desafio DIO, o README solicita 303 para conflito de CPF; 409 seria semanticamente mais adequado, mas o requisito da atividade deverá ser considerado.

## 11. Perguntas para entrevista (responda sem consultar)

1. O que é Pydantic e qual sua relação com FastAPI?
2. O que é BaseModel e como se diferencia de **init**?
3. Por que type hints sozinhos não garantem validação em Python?
4. Diferencie Field e field_validator.
5. Como o validator reconhece o campo associado?
6. Qual é a função de classmethod e cls?
7. O que significa mode="after"?
8. Por que usar Decimal em vez de float para dinheiro?
9. Diferencie gt e ge.
10. Diferencie omitir um campo e enviar null.
11. Diferencie model_dump, model_dump_json, exclude_unset e exclude_none.
12. Por que o PATCH utiliza exclude_unset=True?
13. Como o Response Model protege e documenta a saída?
14. Quando usar list[ProductResponse]?
15. Diferencie erro de validação de entrada e de saída.
16. Explique a herança multinível utilizada na Products API.
17. Diferencie responses e HTTPException.
18. Explique tags, summary e description.
19. Por que DELETE retorna 204? E por que GET sem resultados retorna 200?
20. Quais limitações da versão atual ainda serão tratadas?

## 12. Code reading, debugging e prática independente

### A — Por que este PATCH pode apagar dados?

```python
update_data = product.model_dump()
stored_product.update(update_data)
```

### B — Qual é o erro desta validação?

```python
if not value:
    raise ValueError('Field cannot be null')
```

### C — Qual é o contrato incorreto?

```python
@app.get('/products', response_model=ProductResponse)
def list_products():
    return products
```

### D — Qual é a diferença entre estas instâncias?

```python
Decimal(0.1)
Decimal('0.1')
```

### E — Exercício de implementação

Sem consultar o código original, crie schemas de cadastro, atualização parcial e resposta para um recurso de livros. Valide título, preço e quantidade. Utilize Decimal, Field, herança e um validator para rejeitar null explícito no PATCH. Implemente um GET de listagem e um PATCH com tratamento de 404. Documente as operações.

### Gabarito dos exercícios de leitura

- A: model_dump inclui defaults dos campos omitidos; use exclude_unset=True para preservar dados.
- B: zero é falsy e é estoque válido; use `value is None`.
- C: o retorno é uma lista; use `list[ProductResponse]`.
- D: a primeira instanciação incorpora a aproximação binária; a segunda representa exatamente 0.1.

## 13. Como apresentar a experiência em entrevista

Desenvolvi uma API de gerenciamento de produtos com FastAPI, CRUD em memória, filtros, documentação OpenAPI e schemas Pydantic. Evoluí a aplicação para validar regras de negócio, trabalhar com Decimal, normalizar nomes, proteger atualizações parciais contra valores inválidos e controlar o contrato de saída. Reutilizei schemas com herança e estou avançando para arquitetura e persistência com PostgreSQL e SQLAlchemy.

Não afirmar que a Products API já possui persistência, autenticação, Docker ou uma suíte automatizada versionada.

## 14. Estado final e próximos passos

- Products API v0.2.0: conteúdo introdutório do módulo 04 concluído, com revisão de código.
- O contrato OpenAPI do ProductUpdate ainda anuncia nulabilidade, embora os validators rejeitem null explícito.
- Os dados continuam em memória; reiniciar o processo descarta alterações.
- A geração de IDs por max + 1 não é segura para concorrência e pode reutilizar identificadores.
- Os testes manuais de Field e Decimal foram confirmados pelo estudante. A confirmação reproduzível da suíte de regressão completa permanece pendente; não há relatório verificável de execução anexado a este material.
- Próximo projeto: WorkoutAPI da DIO, integrando módulos 05 e 06, arquitetura, SQLAlchemy, PostgreSQL, Alembic, Docker Compose, async e paginação.
- Após o intensivo: revisão geral, avaliação independente e desenvolvimento da camada de API do FundWatch.

Pontos prioritários de revisão: BaseModel e POO, model_dump e exclude_unset, documentação dos decoradores, status codes e capacidade de reescrever e explicar os endpoints sem depender de exemplos prontos.
