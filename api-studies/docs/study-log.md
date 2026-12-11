# API Studies — Study Log

Registro cronológico das sessões de estudo, atividades práticas e decisões técnicas.

## 2026-11-30 — Session 001

**Módulo:** 00 — Environment Setup

**Status:** Em andamento.

### Atividades realizadas

- Definição do roadmap da disciplina.
- Seleção das referências técnicas.
- Definição do Postman como cliente HTTP principal.
- Instalação do Postman.
- Verificação do ambiente Python.
- Verificação do gerenciador de dependências uv.
- Verificação do repositório Git.
- Criação da branch de configuração.
- Organização inicial dos diretórios.
- Criação da documentação da disciplina.

### Ambiente

| Ferramenta          | Versão ou configuração   |
| ------------------- | ------------------------ |
| Sistema operacional | Windows x64              |
| Python              | 3.14.6                   |
| uv                  | 0.11.28                  |
| Repositório         | raffinlearn/formacao-dev |
| Branch              | chore/api-studies-setup  |

### Decisões técnicas

- Utilizar FastAPI como framework principal.
- Utilizar Postman para exploração e validação funcional de APIs.
- Utilizar uv para gerenciamento de dependências.
- Versionar collections e configurações não sensíveis no Git.
- Priorizar documentação oficial.
- Organizar a formação em módulos progressivos.

### Próximas atividades

- Configurar o Postman.
- Definir o versionamento das collections.
- Configurar o ambiente FastAPI.
- Executar a primeira aplicação.
- Realizar a avaliação diagnóstica.

--

## 2026-11-30 — Session 002

**Módulo:** 01 — Web, HTTP e fundamentos de APIs

**Status:** Concluído.

### Atividades realizadas

- Consumo de APIs públicas utilizando JSONPlaceholder e HTTPBin.
- Exercícios com GET, POST, PUT, PATCH e DELETE.
- Consultas com Path Parameters e Query Parameters.
- Navegação entre recursos aninhados.
- Envio e interpretação de dados JSON.
- Configuração e análise de HTTP Headers.
- Parametrização de URLs utilizando Collection Variables e Path Variables.
- Introdução à autenticação com Bearer Token.
- Experimentação dos principais status codes HTTP.
- Desafio prático independente utilizando o recurso todos.
- Avaliação teórica direcionada a entrevistas técnicas.
- Elaboração de material de revisão.

### Resultados

- Avaliação teórica: 8,1/10.
- Desafio prático: Aprovado.
- Módulo concluído.

### Decisões pedagógicas

- Priorizar aprendizagem prática combinada com fundamentação teórica.
- Realizar avaliações ao final de cada módulo.
- Reforçar vocabulário técnico direcionado a entrevistas.
- Preservar exercícios anteriores como registro da evolução.
- Centralizar materiais de revisão em docs/study-notes/.

## 2026-12-02 — Modules 02 & 03

**Módulos:** REST API Design & FastAPI Fundamentals.

**Status:** Concluídos.

### Atividades realizadas

- Estudo dos fundamentos e restrições arquiteturais de REST.
- Design dos recursos e contratos da Products API.
- Implementação de uma aplicação FastAPI.
- Desenvolvimento dos seis endpoints fundamentais de CRUD.
- Implementação de filtros opcionais e combinados.
- Introdução ao Pydantic e aos schemas de entrada.
- Tratamento de exceções HTTP.
- Exploração de OpenAPI, Swagger UI e ReDoc.
- Personalização dos metadados e documentação dos endpoints.
- Validação manual das operações.
- Elaboração de material de revisão para entrevistas.

### Resultado

Products API v0.1.0 funcional, com armazenamento em memória e documentação personalizada.

### Decisões técnicas

- Identificadores gerados pelo servidor.
- Status do produto determinado pela disponibilidade de estoque.
- Schemas distintos para cadastro e atualização parcial.
- Armazenamento temporário em memória.
- Validação avançada e utilização de Decimal no módulo 04.
- Refatoração, paginação, ordenação e versionamento no módulo 05.

--

## 2026-12-02 a 2026-12-10 — Module 04

**Módulo:** Pydantic & Validation.

**Status:** Concluído.

### Atividades realizadas

- Estudo do BaseModel e dos mecanismos de validação do Pydantic.
- Implementação de restrições utilizando Field.
- Substituição de float por Decimal nos valores monetários.
- Padronização dos tipos utilizados nos filtros e schemas.
- Implementação de validators personalizados.
- Normalização dos nomes dos produtos.
- Validação de atualizações parciais.
- Tratamento de valores nulos explícitos.
- Implementação de Response Models.
- Refatoração dos schemas utilizando herança.
- Revisão do código da Products API.
- Atualização da aplicação para a versão 0.2.0.

### Decisões técnicas

- Utilizar Decimal para valores monetários.
- Separar schemas de entrada e saída.
- Centralizar campos e comportamentos compartilhados em ProductBase.
- Preservar um schema específico para atualizações parciais.
- Utilizar PostgreSQL e SQLAlchemy nos próximos projetos.

### Próximas etapas

1. Desenvolver a WorkoutAPI — desafio de projeto da DIO.
2. Integrar os módulos 05 e 06 ao desenvolvimento da WorkoutAPI.
3. Estudar Docker, Docker Compose, Alembic e programação assíncrona.
4. Concluir os módulos restantes do intensivo.
5. Realizar a avaliação técnica final.
6. Desenvolver a camada de API do FundWatch.
