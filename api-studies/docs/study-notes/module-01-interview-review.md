# Module 01 — HTTP & API Fundamentals

## Guia de revisão para entrevistas | Backend Python

**Objetivo:** explicar os fundamentos de APIs com precisão e relacioná-los à prática realizada no Postman. Leia as perguntas, tente responder em voz alta e só então compare com as respostas sugeridas.

## 1. Fundamentos

### O que é uma API?

Uma API (Application Programming Interface) é uma interface que define como componentes de software podem interagir, acessar funcionalidades e trocar informações sem conhecer a implementação interna uns dos outros.

**Exemplo:** um aplicativo financeiro consulta informações de fundos por meio de uma API do FundWatch. A aplicação cliente não precisa saber como o backend consulta seu banco de dados.

Uma API não precisa utilizar HTTP, JSON ou a internet: bibliotecas também expõem APIs.

### Qual é a diferença entre HTTP, REST e FastAPI?

- **HTTP (Hypertext Transfer Protocol):** protocolo da camada de aplicação que define a comunicação por requisições e respostas.
- **REST (Representational State Transfer):** estilo arquitetural para sistemas distribuídos, baseado em um conjunto de restrições.
- **FastAPI:** framework Python para desenvolvimento de APIs Web, com roteamento, validação e documentação automática.

**Para lembrar:** HTTP é o protocolo; REST é o estilo arquitetural; FastAPI é o framework. Usar FastAPI não torna uma API automaticamente RESTful.

### Como funciona uma API Web?

O cliente envia uma requisição HTTP; o servidor identifica a operação solicitada, executa o processamento necessário e retorna uma resposta com status, headers e, quando aplicável, body.

```text
Cliente (Postman) -> HTTP Request -> Servidor / aplicação
Cliente (Postman) <- HTTP Response <- Servidor / aplicação
```

HTTPS é HTTP protegido por TLS, que fornece criptografia em trânsito, integridade e autenticação do servidor por meio de certificados.

## 2. Métodos HTTP e CRUD

| Método | Finalidade                                                             | Exemplo             | Seguro? | Idempotente?      |
| ------ | ---------------------------------------------------------------------- | ------------------- | ------- | ----------------- |
| GET    | Obter a representação de um recurso                                    | GET /products/15    | Sim     | Sim               |
| POST   | Enviar conteúdo para processamento, frequentemente para criar recursos | POST /products      | Não     | Não por definição |
| PUT    | Substituir ou criar a representação no endereço indicado               | PUT /products/15    | Não     | Sim               |
| PATCH  | Aplicar modificações parciais                                          | PATCH /products/15  | Não     | Não por definição |
| DELETE | Solicitar a remoção de um recurso                                      | DELETE /products/15 | Não     | Sim               |

Um método seguro não solicita uma alteração de estado do servidor como efeito pretendido. Isso não impede efeitos auxiliares, como logs.

### Qual é a diferença entre PUT e PATCH?

PUT solicita a substituição da representação do recurso; PATCH aplica um conjunto de modificações parciais. Por exemplo, posso substituir os dados de um produto com PUT ou alterar apenas seu preço com PATCH.

### O que é CRUD?

Create, Read, Update e Delete são operações fundamentais de manipulação de dados. Habitualmente correspondem a POST, GET, PUT/PATCH e DELETE, respectivamente. CRUD e HTTP não são sinônimos; os métodos HTTP possuem semânticas próprias.

### O que é idempotência?

É a propriedade pela qual o efeito pretendido no servidor de várias requisições idênticas é o mesmo de uma única requisição.

- PUT para definir um limite de R$ 1.000: após três execuções, o limite permanece R$ 1.000.
- POST para depositar R$ 1.000: sem proteção contra duplicidade, três execuções bem-sucedidas geram R$ 3.000 em depósitos.
- DELETE: o recurso permanece inexistente após a primeira exclusão, mesmo que a primeira resposta seja 204 e a seguinte seja 404.

**Atenção:** não idempotente não significa que a operação gera erro ao ser repetida. Idempotência não exige respostas idênticas. POST pode receber mecanismos adicionais de idempotência; PATCH também pode ser implementado de forma idempotente.

## 3. Estrutura de uma mensagem HTTP

```http
POST /products?source=web HTTP/1.1
Host: api.example.com
Content-Type: application/json
Accept: application/json

{"name": "Keyboard", "price": 150}
```

```http
HTTP/1.1 201 Created
Content-Type: application/json
Location: /products/15

{"id": 15, "name": "Keyboard", "price": 150}
```

| Componente      | Responsabilidade                                    |
| --------------- | --------------------------------------------------- |
| Method          | Qual operação é solicitada?                         |
| Path            | Qual é o caminho do recurso?                        |
| Path parameter  | Qual valor variável integra o caminho?              |
| Query parameter | Quais parâmetros complementam a operação?           |
| Headers         | Quais informações adicionais acompanham a mensagem? |
| Request body    | Qual conteúdo o cliente envia?                      |
| Response body   | Qual conteúdo o servidor retorna?                   |
| Status code     | Qual foi o resultado da requisição?                 |

### Path vs. Query

- GET /products/15: consulta um produto específico; 15 é o valor de um parâmetro de caminho.
- GET /products?category=electronics&limit=10: consulta uma coleção com filtros e limite.
- GET /posts/15/comments: consulta um recurso relacionado, expressando hierarquia.

`?` inicia a query string, `&` separa os parâmetros e `=` associa nomes a valores. Os nomes e significados dos parâmetros dependem do contrato de cada API.

Request e response são mensagens completas. Seus respectivos bodies são apenas partes dessas mensagens.

## 4. Status Codes

| Família | Significado                                |
| ------- | ------------------------------------------ |
| 1xx     | Informacional                              |
| 2xx     | Sucesso                                    |
| 3xx     | Redirecionamento e respostas relacionadas  |
| 4xx     | Erros relacionados à requisição do cliente |
| 5xx     | Falhas do servidor                         |

| Código | Nome                  | Quando utilizar                                                       |
| ------ | --------------------- | --------------------------------------------------------------------- |
| 200    | OK                    | Operação bem-sucedida                                                 |
| 201    | Created               | Recurso criado                                                        |
| 204    | No Content            | Sucesso sem corpo de resposta                                         |
| 400    | Bad Request           | Requisição inválida ou malformada                                     |
| 401    | Unauthorized          | Credenciais de autenticação ausentes ou inválidas                     |
| 403    | Forbidden             | Servidor compreende a requisição, mas recusa o acesso                 |
| 404    | Not Found             | Recurso não encontrado                                                |
| 405    | Method Not Allowed    | Método não permitido para o recurso                                   |
| 409    | Conflict              | Conflito com o estado atual do recurso                                |
| 422    | Unprocessable Content | Conteúdo compreendido, mas cujas instruções não podem ser processadas |
| 500    | Internal Server Error | Falha interna inesperada                                              |

### Qual é a diferença entre 400, 422 e 500?

400 indica um problema na requisição, como uma mensagem malformada. 422 indica que o conteúdo foi compreendido, mas não pode ser processado conforme as instruções, por exemplo, devido a uma validação. FastAPI costuma retornar 422 em erros de validação da requisição. 500 indica uma falha interna inesperada no servidor.

### Qual é a diferença entre 401 e 403?

401 está relacionado à ausência de credenciais válidas. 403 significa que o servidor recusa o acesso, por exemplo, quando um usuário autenticado não tem a permissão necessária.

**Importante:** ECONNREFUSED não é um status HTTP; significa que a conexão foi recusada antes de receber uma resposta HTTP. Já um 200 não garante que a operação de negócio desejada foi realizada: é necessário conferir recurso, conteúdo e resultado.

## 5. Headers

### O que são Headers?

São campos que transportam metadados e informações de controle de uma requisição ou resposta HTTP. Eles ajudam o cliente e o servidor a interpretar e processar a mensagem.

| Header           | Significado                                     |
| ---------------- | ----------------------------------------------- |
| Content-Type     | Tipo de mídia do conteúdo enviado               |
| Accept           | Tipos de mídia aceitos pelo cliente na resposta |
| Authorization    | Credenciais de autenticação                     |
| Cache-Control    | Regras de armazenamento e reutilização em cache |
| Content-Encoding | Codificações aplicadas ao conteúdo, como gzip   |
| Accept-Encoding  | Codificações que o cliente aceita               |
| Content-Length   | Comprimento do conteúdo em bytes                |
| Host             | Host de destino (em HTTP/1.1)                   |
| User-Agent       | Informações sobre o software cliente            |

Exemplos:

```http
Content-Type: application/json
Accept: application/json
Authorization: Bearer example-token
Cache-Control: max-age=43200
Content-Encoding: gzip
```

- Content-Type indica o formato enviado; Accept indica os formatos aceitos na resposta.
- `max-age=43200` significa que a resposta pode ser considerada fresca por 12 horas segundo as regras de cache. Não é um intervalo de atualização da API.
- `no-cache` exige revalidação antes de reutilizar uma resposta armazenada; `no-store` instrui que ela não seja armazenada.
- gzip é uma codificação de compressão, não um formato de dados como JSON.
- Os nomes dos headers HTTP não diferenciam maiúsculas de minúsculas.

## 6. JSON e serialização

JSON (JavaScript Object Notation) é um formato textual de representação e intercâmbio de dados.

```json
{
  "userId": 3,
  "title": "Study FastAPI",
  "completed": false
}
```

As chaves e strings usam aspas duplas. Booleanos são true/false e o valor nulo é null. Não há vírgula após o último elemento.

**Serialização:** converter uma estrutura de dados em um formato de representação, como JSON. **Desserialização:** converter essa representação novamente em uma estrutura utilizável. Um JSON válido pode ainda violar o contrato da API (campos ou tipos incorretos).

## 7. Autenticação e autorização

Autenticação verifica a identidade ou a validade das credenciais do cliente. Autorização determina quais operações e recursos ele pode acessar.

```http
Authorization: Bearer example-token
```

Bearer é um esquema de autenticação baseado na apresentação de um token. JWT é um formato de token, não um sinônimo de Bearer. Uma aplicação real precisa validar as credenciais e verificar permissões.

No HTTPBin, utilizamos um token fictício para demonstrar o envio do header e observar respostas 401 e de sucesso. Isso não constitui uma implementação real de autenticação ou JWT.

Nunca versionar tokens reais, senhas ou API keys em arquivos públicos. Utilizar mecanismos adequados de armazenamento de segredos.

## 8. Postman: como descrever minha experiência?

**Resposta sugerida:** Utilizo o Postman para explorar e testar APIs, enviar requisições com diferentes métodos HTTP, configurar parâmetros, headers e bodies JSON, interpretar códigos de status e investigar erros. Organizo as requisições em collections, utilizo variáveis e environments e versiono os recursos de estudo com Git por meio do Native Git.

| Recurso             | Finalidade                                          |
| ------------------- | --------------------------------------------------- |
| Workspace           | Organizar recursos de trabalho                      |
| Collection          | Agrupar requisições relacionadas                    |
| Environment         | Configurar variáveis de um ambiente                 |
| Collection variable | Reutilizar valores dentro da collection             |
| Path variable       | Parametrizar segmentos do caminho de uma requisição |

Exemplo: `{{jsonplaceholder_url}}/todos/:id`, com `id = 25` na seção Path Variables. Valores não sensíveis podem ser compartilhados e versionados; segredos reais não devem ser incluídos.

**Prática realizada:** JSONPlaceholder (consultas, filtros, POST, PUT, PATCH e DELETE) e HTTPBin (headers, corpo, autenticação demonstrativa e status codes). JSONPlaceholder simula alterações sem persistir os recursos.

## 9. Perguntas de entrevista para praticar sem consulta

1. O que é uma API? Dê um exemplo de uso sem HTTP.
2. Diferencie HTTP, REST e FastAPI.
3. Descreva o fluxo de uma requisição HTTP e sua resposta.
4. Quando usar GET, POST, PUT, PATCH e DELETE?
5. Qual é a diferença entre path parameter e query parameter?
6. O que são headers? Diferencie Content-Type e Accept.
7. Qual é a diferença entre request body e response body?
8. Diferencie os códigos 401 e 403, 400 e 422, 200 e 204.
9. Por que DELETE é idempotente mesmo quando retorna códigos diferentes?
10. Um depósito repetido via POST necessariamente gera erro? Por quê?
11. O que significa Cache-Control: max-age=43200?
12. Qual é a diferença entre serialização e desserialização?
13. Como você utiliza Postman no desenvolvimento backend?
14. Uma requisição retornou 200, mas modificou o recurso errado. O que você verificaria?

## 10. Resultado e próximos passos

Avaliação teórica: 56,5/70 (aproximadamente 8,1/10). Desafio prático: operações com o recurso todos realizadas; houve correção de rota na atividade DELETE. A reexecução após a correção não foi explicitamente confirmada.

**Prioridades de revisão:**

- Formular definições precisas de API, HTTP, REST e headers.
- Consolidar os status 422 e 500 e a distinção entre autenticação e autorização.
- Reforçar Cache-Control e a semântica de idempotência em regras de negócio.
- Praticar a implementação independente de endpoints FastAPI nos próximos módulos.

**Limite da competência atual:** consumo de APIs e fundamentos HTTP já praticados. Arquitetura REST em profundidade, implementação independente com FastAPI, Pydantic, persistência e segurança real serão consolidados posteriormente.

## Referências para consulta

- HTTP: https://developer.mozilla.org/pt-BR/docs/Web/HTTP
- HTTP Semantics (RFC 9110): https://www.rfc-editor.org/rfc/rfc9110
- FastAPI: https://fastapi.tiangolo.com/
- JSONPlaceholder: https://jsonplaceholder.typicode.com/guide/
- HTTPBin: https://httpbin.org/
- Postman: https://learning.postman.com/
