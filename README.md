# Atividade-avaliativa-Back-End
API RESTful para gerenciamento de clínicas veterinárias. Desenvolvida com Python, FastAPI e PostgreSQL, utilizando arquitetura em camadas, migrações com Alembic e infraestrutura conteinerizada via Docker para pontuação da disciplina Laboratório de Programação Back End

# 🐾 API Clínica Veterinária

> Sistema de gerenciamento de atendimentos e internações veterinárias, construído com FastAPI, PostgreSQL e arquitetura em camadas.

[![Python](https://img.shields.io/badge/Python-3.11-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-005571?style=for-the-badge&logo=fastapi)](https://fastapi.tiangolo.com/)
[![Pydantic](https://img.shields.io/badge/Pydantic-v2-E92063?style=for-the-badge&logo=pydantic&logoColor=white)](https://docs.pydantic.dev/latest/)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-336791?style=for-the-badge&logo=postgresql&logoColor=white)](https://www.postgresql.org/)
[![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-ORM-D71F00?style=for-the-badge&logo=python&logoColor=white)](https://www.sqlalchemy.org/)
[![Alembic](https://img.shields.io/badge/Alembic-Migrations-6BA539?style=for-the-badge)](https://alembic.sqlalchemy.org/)
[![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)](https://www.docker.com/)

**Autor:** Matheus Souza Marins

---

## 📑 Índice

- [Sobre o Projeto](#-sobre-o-projeto)
- [Stack Tecnológico](#-stack-tecnológico)
- [Arquitetura do Projeto](#-arquitetura-do-projeto)
- [Funcionalidades e Regras de Negócio](#-funcionalidades-e-regras-de-negócio)
- [Pré-requisitos](#-pré-requisitos)
- [Instalação e Execução](#-instalação-e-execução)
- [Acessando a Aplicação](#-acessando-a-aplicação)
- [Decisões de Design](#-decisões-de-design)
- [Estrutura de Pastas](#-estrutura-de-pastas)
- [Autor](#-autor)

---

## 🩺 Sobre o Projeto

A **API Clínica Veterinária** é um sistema back-end RESTful desenvolvido para apoiar a rotina de uma clínica veterinária, através de uma estudante de Medicina Veterinaria, pude realizar diversos e separar diversos aspectos necessários dentro de uma clínica. Nesse projeto se está centralizando o cadastro de tutores e animais e servindo como base para a gestão completa de atendimentos, internações e prescrições médicas.

O projeto foi desenvolvido como trabalho acadêmico com foco em aplicar, na prática, conceitos sólidos de engenharia de software: arquitetura em camadas, modelagem relacional de dados, versionamento de schema de banco de dados e containerização de ambientes de desenvolvimento.

---

## 🛠 Stack Tecnológico

| Tecnologia | Função no Projeto |
|---|---|
| **Python** | Linguagem principal da aplicação |
| **FastAPI** | Framework web para construção da API REST |
| **Pydantic v2** | Validação e serialização de dados de entrada/saída (Schemas) |
| **PostgreSQL** | Banco de dados relacional para persistência dos dados |
| **SQLAlchemy** | ORM para mapeamento objeto-relacional |
| **Alembic** | Controle de versão e migrações do schema do banco de dados |
| **Docker / Docker Compose** | Orquestração e containerização de toda a infraestrutura |

---

## 🏗 Arquitetura do Projeto

O projeto segue o padrão de **Arquitetura em Camadas (Layered Architecture)**, separando claramente as responsabilidades de cada parte do sistema. Essa abordagem facilita a manutenção, os testes e a evolução do código, evitando que regras de negócio fiquem misturadas com lógica de banco de dados ou com a camada HTTP.

```
Requisição HTTP
       │
       ▼
  ┌─────────┐      ┌──────────┐      ┌─────────┐      ┌────────┐
  │ Routers │ ───▶ │ Services │ ───▶ │ Schemas │      │ Models │
  └─────────┘      └────┬─────┘      └─────────┘      └───┬────┘
                         │                                  │
                         └──────────────▶  Banco de Dados ◀─┘
```

| Camada | Responsabilidade |
|---|---|
| **Routers** | Define os endpoints da API e recebe as requisições HTTP, delegando o processamento para a camada de serviço. |
| **Services** | Concentra toda a lógica de negócio e a manipulação direta do banco de dados via SQLAlchemy. |
| **Schemas** | Modelos Pydantic responsáveis pela validação dos dados de entrada (Create/Update) e formatação dos dados de saída (Response). |
| **Models** | Entidades do SQLAlchemy mapeadas para as tabelas reais do banco de dados PostgreSQL. |
| **Core** | Configurações de ambiente (variáveis do `.env`), credenciais e gerenciamento de dependências, como a injeção da sessão do banco de dados. |

---

## ✅ Funcionalidades e Regras de Negócio

### CRUD Implementado

- 🐶 **Animais:** cadastro, consulta, atualização e remoção.
- 👤 **Tutores:** cadastro, consulta, atualização e remoção.

### Regras de Validação e Integridade

- **Identificadores únicos:** todas as chaves primárias e estrangeiras utilizam **UUID**, em vez de IDs sequenciais.
- **Integridade referencial:** o sistema impede o cadastro de um animal sem um tutor previamente existente, através de restrição de chave estrangeira (Foreign Key) no banco de dados.
- **Validação de domínio:** regras de negócio específicas são garantidas via Pydantic, como a obrigatoriedade de `peso_kg` ser um valor maior que zero.

### Regras de Negócio Mapeadas para Evolução do Sistema

As regras abaixo já foram especificadas e fazem parte do roadmap de evolução do módulo de **Atendimentos e Prescrições**:

| Código | Regra de Negócio |
|---|---|
| **RN-001** | Limite de vagas diárias disponíveis para internação. |
| **RN-002** | Restrição de alta médica sem o preenchimento de observações legais/termo de responsabilidade. |
| **RN-003** | Impedimento de alta enquanto houver prescrições (medicação ou vacina) pendentes ou atrasadas. |
| **RN-004** | Bloqueio do agendamento de prescrições com horários retroativos. |
| **RN-005** | Proteção de estado terminal: bloqueio de edição em atendimentos já finalizados com status de Óbito ou Alta. |

---

## 📦 Pré-requisitos

Antes de iniciar, certifique-se de ter instalado em sua máquina:

- [Docker](https://docs.docker.com/get-docker/)
- [Docker Compose](https://docs.docker.com/compose/install/)
- [Git](https://git-scm.com/)

> Não é necessário ter Python ou PostgreSQL instalados localmente — toda a infraestrutura é provisionada via containers.

---

## 🚀 Instalação e Execução

### 1. Clonar o repositório

```bash
git clone <url-do-repositorio>
cd api-clinica-veterinaria
```

### 2. Subir a infraestrutura com Docker Compose

Este comando constrói as imagens e inicializa os containers da API e do banco de dados PostgreSQL:

```bash
docker compose up --build
```

### 3. Aplicar as migrações do banco de dados

Com os containers em execução, abra um novo terminal e rode as migrações do Alembic para criar as tabelas no banco:

```bash
docker compose exec api alembic upgrade head
```

> 💡 Esse passo é essencial: sem ele, o schema do banco de dados ficará desatualizado em relação aos modelos da aplicação.

---

## 🌐 Acessando a Aplicação

Após subir os containers e aplicar as migrações, os seguintes serviços estarão disponíveis:

| Serviço | URL | Descrição |
|---|---|---|
| 📘 **Swagger UI** | [http://localhost:8000/docs](http://localhost:8000/docs) | Documentação interativa da API, com todos os endpoints disponíveis para teste. |
| 🗄 **Adminer** | [http://localhost:8080](http://localhost:8080) | Painel de administração visual do banco de dados PostgreSQL. |

---

## 🧠 Decisões de Design

### Por que UUID em vez de IDs sequenciais (Auto Increment)?

A escolha do **UUID** como identificador único para todas as entidades (tutores, animais, atendimentos) foi feita por questões de segurança e escalabilidade:

- **Não enumerabilidade:** IDs sequenciais (1, 2, 3...) permitem que um agente mal-intencionado deduza e enumere registros existentes no sistema (ex: tentar acessar `/animais/1`, `/animais/2`...). UUIDs eliminam esse vetor de ataque.
- **Geração distribuída:** UUIDs podem ser gerados de forma independente por diferentes serviços ou instâncias sem risco de colisão, o que facilita uma futura migração para uma arquitetura distribuída ou com múltiplos bancos.
- **Desacoplamento:** identificadores não sequenciais não expõem informações sobre o volume de registros do negócio (ex: quantos animais já foram cadastrados).

### Por que Pydantic v2 para validação?

O uso do **Pydantic** como camada de validação de Schemas garante:

- **Validação declarativa:** as regras de negócio relacionadas ao formato dos dados (tipos, obrigatoriedade, restrições como `peso_kg > 0`) são definidas de forma clara e centralizada nos Schemas, em vez de validações manuais espalhadas pelo código.
- **Separação entre Schema e Model:** schemas de entrada (Create/Update) e saída (Response) são desacoplados das entidades do banco de dados (Models), permitindo que a API exponha apenas os dados necessários e evitando o vazamento de informações sensíveis ou internas.
- **Performance:** o Pydantic v2 utiliza um núcleo de validação escrito em Rust (`pydantic-core`), o que proporciona ganhos relevantes de performance em relação a versões anteriores.

### Por que Alembic para migrações?

A versão do banco de dados é controlada via **Alembic** em vez de depender apenas da criação automática de tabelas (`create_all`). Isso garante que alterações no schema (como adição de colunas ou novas tabelas) sejam rastreadas, versionadas e aplicadas de forma incremental e segura, sem risco de perda de dados em ambientes já populados.

---

## 📂 Estrutura de Pastas

```
app/
├── core/           # Configurações de ambiente, .env e dependências
├── models/         # Entidades SQLAlchemy mapeadas para o banco
├── schemas/        # Modelos Pydantic (entrada e saída de dados)
├── services/       # Lógica de negócio e acesso ao banco de dados
├── routers/        # Definição dos endpoints da API
└── main.py         # Ponto de entrada da aplicação FastAPI

alembic/             # Scripts de migração do banco de dados
docker-compose.yml    # Orquestração dos containers (API + banco)
Dockerfile            # Build da imagem da API
```

---

## 👨‍💻 Autor

Desenvolvido por **Matheus Souza Marins** como projeto acadêmico.
