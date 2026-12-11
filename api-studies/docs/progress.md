# API Studies — Progress

## Níveis de domínio

| Nível | Classificação          | Descrição                                                  |
| ----- | ---------------------- | ---------------------------------------------------------- |
| 0     | Não avaliado           | Competência ainda não avaliada.                            |
| 1     | Conhecimento teórico   | Reconhece e explica os fundamentos.                        |
| 2     | Aplicação guiada       | Implementa com orientação.                                 |
| 3     | Aplicação independente | Implementa utilizando documentação e conhecimento próprio. |
| 4     | Domínio técnico        | Implementa, explica, justifica, corrige e adapta soluções. |

## Progresso dos módulos

| Módulo                    | Status    |
| ------------------------- | --------- |
| 00 — Environment Setup    | Concluído |
| 01 — HTTP Fundamentals    | Concluído |
| 02 — REST API Design      | Concluído |
| 03 — FastAPI Fundamentals | Concluído |
| 04 — Pydantic Validation  | Pendente  |
| 05 — CRUD & Architecture  | Pendente  |
| 06 — Database Integration | Pendente  |
| 07 — Automated Testing    | Pendente  |
| 08 — API Security         | Pendente  |
| 09 — Async & Production   | Pendente  |
| 10 — Final Assessment     | Pendente  |

## Matriz de competências

| Competência                   | Nível atual | Meta do intensivo |
| ----------------------------- | ----------- | ----------------- |
| HTTP                          | 3           | 4                 |
| REST                          | 2           | 4                 |
| API Design                    | 3           | 4                 |
| FastAPI                       | 2           | 4                 |
| Postman                       | 3           | 3                 |
| OpenAPI / Swagger             | 3           | 3                 |
| Pydantic                      | 2           | 3                 |
| CRUD                          | 2           | 3                 |
| Arquitetura de APIs           | 0           | 3                 |
| Integração com banco de dados | 0           | 3                 |
| Testes automatizados de APIs  | 0           | 3                 |
| Autenticação e autorização    | 0           | 3                 |
| Programação assíncrona        | 0           | 3                 |
| Docker                        | 0           | 3                 |
| GraphQL                       | 0           | 1                 |
| SOAP                          | 0           | 1                 |

## Avaliação final

| Categoria                    | Pontuação máxima | Resultado |
| ---------------------------- | ---------------- | --------- |
| Fundamentos teóricos         | 20               | —         |
| Entrevista técnica simulada  | 20               | —         |
| Desenvolvimento independente | 40               | —         |
| Code reading e debugging     | 20               | —         |
| Total                        | 100              | —         |

Nota mínima: 80 pontos.

A aprovação também exige demonstração prática das competências fundamentais.

## Histórico de avaliações

### 2026-11-30 — Module 01: HTTP Fundamentals

- **Avaliação teórica:** 8,1/10.
- **Desafio prático:** Aprovado.
- **Resultado:** Módulo concluído.

#### Competências demonstradas

- Consumo de APIs externas.
- Utilização dos métodos GET, POST, PUT, PATCH e DELETE.
- Path Parameters e Query Parameters.
- Request Body e Response Body.
- Manipulação de dados JSON.
- Configuração e interpretação de HTTP Headers.
- Interpretação de status codes.
- Autenticação introdutória com Bearer Token.
- Collections, environments e variáveis no Postman.

#### Pontos de reforço

- Precisão do vocabulário técnico.
- Status codes 422 e 500.
- Cache-Control.
- Idempotência aplicada a regras de negócio.
- Princípios arquiteturais de REST.

### 2026-12-02 — Modules 02 & 03: REST API Design & FastAPI Fundamentals

- **Avaliação prática:** Aprovado.
- **Projeto:** Products API v0.1.0.
- **Resultado:** Módulos concluídos.

#### Competências demonstradas

- Design de recursos e endpoints REST.
- Definição de contratos de API.
- Desenvolvimento de aplicações FastAPI.
- Implementação de CRUD em memória.
- Path Parameters e Query Parameters.
- Combinação de filtros opcionais.
- Introdução aos modelos Pydantic.
- Tratamento de erros com HTTPException.
- Utilização de OpenAPI, Swagger UI e ReDoc.
- Personalização da documentação da API.
- Validação manual de endpoints.

#### Pontos de reforço

- Autonomia na implementação de endpoints.
- Validação avançada com Pydantic.
- Manipulação de modelos e dicionários.
- Separação de responsabilidades.
- Princípios arquiteturais de REST.

### 2026-12-10 — Module 04: Pydantic & Validation

- **Avaliação prática:** Aprovado na revisão de código.
- **Projeto:** Products API v0.2.0.
- **Resultado:** Conteúdo do módulo concluído.

#### Competências demonstradas

- Modelagem de dados com BaseModel.
- Validação declarativa com Field.
- Representação de valores monetários com Decimal.
- Validação personalizada com field_validator.
- Normalização de dados.
- Validação de atualizações parciais.
- Rejeição de valores nulos explícitos.
- Utilização de model_dump(exclude_unset=True).
- Validação, filtragem e serialização de respostas com Response Models.
- Herança multinível e reutilização de schemas.
- Aplicação dos princípios de POO e DRY.

#### Pontos de reforço

- BaseModel e sua relação com POO.
- Model dump, exclude_unset e exclude_none.
- Documentação dos endpoints: tags, summary, description e responses.
- Status codes HTTP.
- Implementação independente de endpoints e schemas.
- Code reading e debugging.
- Revisão geral dos fundamentos de APIs.

A avaliação independente será realizada durante a continuidade do intensivo.

#### Limitações conhecidas

- O OpenAPI do ProductUpdate ainda descreve campos anuláveis, embora os validators rejeitem valores nulos explícitos.
- Os dados permanecem armazenados em memória.
- A confirmação reproduzível dos testes de regressão permanece pendente.

A avaliação técnica integrada será realizada ao final do módulo 05.
