
# 📦 Nexora Technologies — SIGLO

## Sistema Integrado de Gestão Logística e Operacional

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-092E20?style=for-the-badge&logo=django&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-07405E?style=for-the-badge&logo=sqlite&logoColor=white)
![DRF](https://img.shields.io/badge/Django_REST_Framework-A30000?style=for-the-badge)
![REST API](https://img.shields.io/badge/REST-API-009688?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Protótipo-orange?style=for-the-badge)

## 📋 Sobre o projeto

O **SIGLO — Sistema Integrado de Gestão Logística e Operacional** é uma aplicação web desenvolvida no contexto do projeto Nexora Technologies, destinada ao gerenciamento e acompanhamento de informações logísticas e operacionais.

A aplicação utiliza uma arquitetura Full Stack baseada em Python, Django, Django REST Framework e SQLite, disponibilizando um dashboard operacional, gerenciamento de registros, projeção de demanda, geração de tarefas e exportação de informações.

O projeto busca demonstrar a aplicação de soluções tecnológicas na organização dos processos empresariais, no planejamento operacional e na transformação digital.

> [!IMPORTANT]
> O projeto possui caráter demonstrativo e está configurado para execução em ambiente de desenvolvimento local.

---

## 🎯 Objetivos

- Centralizar informações logísticas e operacionais.
- Facilitar o gerenciamento de registros.
- Disponibilizar indicadores operacionais.
- Auxiliar no planejamento de demanda.
- Organizar tarefas operacionais.
- Implementar autenticação e controle de acesso.
- Disponibilizar uma API REST.
- Facilitar a exportação de informações.
- Aplicar boas práticas de desenvolvimento de software.
- Contribuir para a transformação digital dos processos empresariais.

---

## 🚀 Funcionalidades

- Dashboard operacional.
- Gerenciamento de registros logísticos.
- Acompanhamento de informações operacionais.
- Cadastro, consulta, edição e exclusão pelo Django Admin.
- Projeção semanal de demanda.
- Geração manual de tarefas.
- Autenticação de usuários.
- Controle de permissões administrativas.
- API REST destinada a administradores.
- Exportação de informações em CSV.
- Persistência de dados com SQLite.
- Administração de usuários e registros.

---

## 🛠️ Tecnologias utilizadas

| Tecnologia | Finalidade |
|---|---|
| Python | Linguagem principal do backend |
| Django | Framework de desenvolvimento web |
| Django REST Framework | Desenvolvimento da API REST |
| Django ORM | Gerenciamento e persistência dos dados |
| Django Admin | Administração de usuários e registros |
| SQLite | Banco de dados relacional |
| JSON | Representação de informações na API |
| CSV | Exportação de informações |
| PowerShell | Configuração e execução do ambiente |
| Git e GitHub | Controle de versão |
| Visual Studio Code | Ambiente de desenvolvimento |

---

## 📂 Estrutura do projeto

```text
SIGLO/
│
├── core/
│
├── manage.py
├── requirements.txt
└── README.md
```

Estrutura resumida dos principais componentes do sistema.

O ambiente virtual `.venv` e o banco de dados SQLite são criados durante a instalação.

---

## ⚙️ Pré-requisitos

Antes de executar o projeto, instale:

- Python em versão compatível com as dependências.
- Windows PowerShell.
- Git (opcional).
- Visual Studio Code (recomendado).
- Navegador web atualizado.

---

## 💻 Instalação e execução

### 1. Criar o ambiente virtual

Abra o terminal na raiz do projeto.

```powershell
py -m venv .venv
```

### 2. Instalar as dependências

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

### 3. Gerar as migrações

```powershell
.\.venv\Scripts\python.exe manage.py makemigrations core
```

### 4. Configurar o banco de dados

```powershell
.\.venv\Scripts\python.exe manage.py migrate
```

### 5. Carregar os dados demonstrativos

```powershell
.\.venv\Scripts\python.exe manage.py seed
```

### 6. Criar o usuário administrador

```powershell
.\.venv\Scripts\python.exe manage.py createsuperuser
```

Informe os dados solicitados pelo Django.

### 7. Iniciar o servidor

```powershell
.\.venv\Scripts\python.exe manage.py runserver
```

Sistema disponível em:

http://127.0.0.1:8000/

Utilize as credenciais cadastradas durante a criação do usuário.

---

## 🖥️ Ambiente de execução

| Serviço | Endereço |
|---|---|
| Sistema Web | http://127.0.0.1:8000/ |
| Django Admin | http://127.0.0.1:8000/admin/ |
| API REST | http://127.0.0.1:8000/api/ |

> [!NOTE]
> Os endereços estão disponíveis somente enquanto o servidor local estiver em execução.

---

## 🏗️ Arquitetura do sistema

```mermaid
flowchart LR
    A[Usuário] --> B[Interface Web]
    B --> C[Autenticação Django]
    C --> D[Backend Django]

    D --> E[Dashboard Operacional]
    D --> F[Gestão Logística]
    D --> G[Previsão de Demanda]
    D --> H[Geração de Tarefas]
    D --> I[Exportação CSV]

    D --> J[Django ORM]
    J --> K[(SQLite)]

    L[Administrador] --> M[Django Admin]
    M --> J

    L --> N[API REST]
    N --> O[Django REST Framework]
    O --> P[Controle de Permissões]
    P --> J
```

A arquitetura conceitual utiliza separação de responsabilidades entre interface, autenticação, regras de negócio, API REST e persistência de dados.

---

## 📊 Dashboard operacional

O dashboard disponibiliza uma visão das informações logísticas e operacionais cadastradas no sistema.

### Recursos disponíveis

- Visualização de informações operacionais.
- Consulta de indicadores disponíveis.
- Acompanhamento dos registros.
- Projeção semanal de demanda.
- Geração manual de tarefas.
- Exportação de informações em CSV.

### Fluxo de processamento

```mermaid
flowchart LR
    A[(SQLite)] --> B[Django ORM]
    B --> C[Backend Django]
    C --> D[Processamento dos Dados]
    D --> E[Dashboard]
    E --> F[Indicadores]
    E --> G[Previsão de Demanda]
    E --> H[Exportação CSV]
    E --> I[Geração de Tarefas]
```

---

## 📦 Gestão logística e operacional

O gerenciamento dos registros é realizado pelo painel administrativo do Django.

### Operações CRUD

| Operação | Descrição | Disponibilidade |
|---|---|---|
| Create | Cadastro de registros | Implementado |
| Read | Consulta de registros | Implementado |
| Update | Atualização de registros | Implementado |
| Delete | Exclusão de registros | Implementado |

As operações são realizadas pelo Django Admin, conforme as permissões concedidas ao usuário.

### Fluxo de gerenciamento

```mermaid
flowchart TD
    A[Administrador] --> B[Django Admin]
    B --> C{Operação CRUD}

    C --> D[Cadastro]
    C --> E[Consulta]
    C --> F[Edição]
    C --> G[Exclusão]

    D --> H[Django ORM]
    E --> H
    F --> H
    G --> H

    H --> I[(SQLite)]
```

A versão atual não possui um módulo dedicado de gerenciamento de pedidos.

---

## 📈 Previsão de demanda

O sistema disponibiliza uma projeção semanal de demanda baseada em uma regra matemática.

### Fórmula utilizada

```text
Demanda Semanal = Demanda Diária × 7
```

### Exemplos demonstrativos

| Demanda diária | Período | Demanda semanal |
|---:|---:|---:|
| 50 unidades | 7 dias | 350 unidades |
| 100 unidades | 7 dias | 700 unidades |
| 150 unidades | 7 dias | 1.050 unidades |
| 200 unidades | 7 dias | 1.400 unidades |
| 500 unidades | 7 dias | 3.500 unidades |

### Fluxo de cálculo

```mermaid
flowchart TD
    A[Demanda Diária Informada] --> B[Processamento]
    B --> C[Multiplicação por 7]
    C --> D[Projeção Semanal]
    D --> E[Dashboard Operacional]
```

> [!IMPORTANT]
> A previsão utiliza uma regra matemática determinística, considerando uma demanda diária constante. Não utiliza inteligência artificial, Machine Learning ou modelos estatísticos avançados.

---

## 📋 Gestão de tarefas

O sistema disponibiliza a geração manual de tarefas operacionais por meio do dashboard.

### Fluxo de funcionamento

```mermaid
flowchart TD
    A[Usuário Autenticado] --> B[Dashboard]
    B --> C[Solicitação Manual]
    C --> D[Geração de Tarefa]
    D --> E[Registro Operacional]
```

A geração de tarefas depende de uma ação manual do usuário.

A versão atual não possui assistente virtual ou automação inteligente de tarefas.

---

## 🗄️ Banco de dados

O projeto utiliza SQLite integrado ao ORM do Django.

O banco de dados é criado durante a instalação, após a execução das migrações.

### Organização conceitual dos dados

```mermaid
flowchart LR
    A[(SQLite)] --> B[Usuários]
    A --> C[Grupos e Permissões]
    A --> D[Registros Logísticos]
    A --> E[Registros Operacionais]
    A --> F[Tarefas]

    B --> C
    D --> G[Dashboard]
    E --> G
    F --> G
```

O diagrama representa conceitualmente os principais grupos de informações do sistema, não necessariamente os nomes físicos das tabelas.

### Características

- Banco de dados relacional.
- Integração com Django ORM.
- Gerenciamento por migrações.
- Persistência local.
- Configuração simplificada.
- Adequado ao ambiente demonstrativo.

---

## 📡 API REST

O sistema disponibiliza uma API REST desenvolvida com Django REST Framework.

### Endereço principal

```http
/api/
```

### Características

| Recurso | Descrição |
|---|---|
| Framework | Django REST Framework |
| Arquitetura | REST |
| Acesso | Administradores |
| Formato de dados | JSON |
| Persistência | Django ORM e SQLite |

### Fluxo de comunicação

```mermaid
sequenceDiagram
    participant U as Administrador
    participant A as API REST
    participant D as Django REST Framework
    participant B as SQLite

    U->>A: Solicitação HTTP
    A->>D: Valida autenticação e permissões
    D->>B: Executa operação autorizada
    B-->>D: Retorna informações
    D-->>A: Processa resposta
    A-->>U: Retorna dados
```

Os endpoints específicos e os métodos HTTP disponíveis devem ser consultados na configuração da API.

---

## 🔐 Autenticação e controle de acesso

O sistema utiliza os mecanismos de autenticação e autorização disponibilizados pelo Django.

### Recursos

- Autenticação por usuário e senha.
- Gerenciamento de usuários.
- Controle de permissões.
- Restrição administrativa da API REST.
- Administração dos registros.
- Armazenamento de senhas com hash pelo Django.

### Fluxo de autenticação

```mermaid
flowchart TD
    A[Usuário] --> B[Autenticação Django]
    B --> C{Credenciais válidas?}

    C -->|Não| D[Acesso negado]
    C -->|Sim| E[Verificação de permissões]

    E --> F[Dashboard]
    E --> G{Administrador autorizado?}

    G -->|Sim| H[Django Admin e API REST]
    G -->|Não| I[Acesso administrativo restrito]
```

---

## ⚙️ Administração do sistema

Para criar um superusuário, execute:

```powershell
.\.venv\Scripts\python.exe manage.py createsuperuser
```

Acesse:

http://127.0.0.1:8000/admin/

### Recursos administrativos

- Gerenciamento de usuários.
- Configuração de grupos.
- Gerenciamento de permissões.
- Cadastro de registros.
- Consulta de informações.
- Atualização de registros.
- Exclusão de registros conforme autorização.

O acesso administrativo deve ser concedido exclusivamente a usuários autorizados.

---

## 📤 Exportação de informações

O dashboard disponibiliza a exportação de informações em formato CSV.

| Formato | Situação |
|---|---|
| CSV | Implementado |
| JSON | Disponível pela API REST |
| PDF | Não implementado |

### Fluxo de exportação

```mermaid
flowchart LR
    A[Dashboard] --> B[Solicitação de Exportação]
    B --> C[Backend Django]
    C --> D[Processamento dos Dados]
    D --> E[Arquivo CSV]
    E --> F[Usuário]
```

Os arquivos CSV podem ser utilizados em ferramentas externas de análise e organização de dados.

---

## 🛡️ Segurança da informação

O projeto utiliza mecanismos de segurança disponibilizados pelo Django e Django REST Framework.

### Recursos atuais

- Autenticação de usuários.
- Controle de permissões.
- Armazenamento de senhas com hash.
- Restrição de acesso administrativo.
- API REST destinada a administradores.
- Gerenciamento de usuários e grupos.

### Recomendações de segurança

- Utilizar senhas fortes.
- Proteger as variáveis de ambiente.
- Restringir o acesso administrativo.
- Atualizar as dependências.
- Configurar HTTPS.
- Implementar backups protegidos.
- Monitorar acessos.
- Realizar testes de segurança.
- Implementar mecanismos dedicados de auditoria.

> [!WARNING]
> A versão atual não possui um módulo dedicado de auditoria operacional.

---

## 🔏 Privacidade e proteção de dados

Antes da utilização do sistema em um ambiente empresarial, devem ser avaliados os requisitos relacionados à Lei Geral de Proteção de Dados (LGPD).

- Política de acesso às informações.
- Finalidade do tratamento dos dados.
- Base legal aplicável.
- Minimização dos dados coletados.
- Política de retenção e descarte.
- Proteção das credenciais.
- Segurança do banco de dados.
- Proteção dos backups.
- Monitoramento de acessos.
- Procedimentos de resposta a incidentes.

A implementação de mecanismos de segurança não representa conformidade automática com a LGPD.

---

## 🧪 Testes e verificações

Para verificar as configurações do Django:

```powershell
.\.venv\Scripts\python.exe manage.py check
```

Para executar os testes automatizados disponíveis, caso tenham sido implementados:

```powershell
.\.venv\Scripts\python.exe manage.py test
```

### Validações recomendadas

| Componente | Finalidade |
|---|---|
| Autenticação | Verificar o acesso dos usuários |
| Permissões | Validar as restrições administrativas |
| Dashboard | Conferir as informações apresentadas |
| CRUD | Validar as operações administrativas |
| Previsão de demanda | Conferir o cálculo semanal |
| Tarefas | Validar a geração manual |
| API REST | Verificar autenticação e permissões |
| Exportação CSV | Conferir os dados exportados |
| Banco de dados | Validar a persistência |
| Segurança | Identificar possíveis vulnerabilidades |

A existência, a cobertura e os resultados dos testes devem ser confirmados no ambiente de desenvolvimento.

---

## 🌐 Configuração para produção

A configuração atual é destinada exclusivamente à execução local.

Antes de uma eventual implantação empresarial, recomenda-se:

| Componente | Recomendação |
|---|---|
| Banco de dados | PostgreSQL |
| Comunicação | HTTPS |
| Servidor | WSGI ou ASGI |
| SECRET_KEY | Chave aleatória e protegida |
| DEBUG | Desativado |
| ALLOWED_HOSTS | Configuração de hosts autorizados |
| Credenciais | Variáveis de ambiente protegidas |
| Backups | Cópias periódicas e protegidas |
| Logs | Monitoramento de operações |
| Auditoria | Implementação de módulo dedicado |
| Segurança | Testes de vulnerabilidades |
| Desempenho | Testes de carga |
| Privacidade | Avaliação de adequação à LGPD |

O servidor de desenvolvimento do Django não deve ser utilizado em produção.

---

## 🔧 Solução de problemas

| Problema | Solução |
|---|---|
| Python não encontrado | Verifique a instalação e o PATH |
| Django não encontrado | Instale as dependências |
| DRF não encontrado | Execute a instalação do requirements.txt |
| manage.py não encontrado | Execute os comandos na raiz do projeto |
| Banco de dados indisponível | Execute as migrações |
| Dashboard sem informações | Execute o comando seed |
| Usuário indisponível | Execute createsuperuser |
| API inacessível | Verifique as permissões administrativas |
| Acesso negado | Confira as credenciais e permissões |
| Página não abre | Verifique se o servidor está em execução |
| Porta 8000 ocupada | Utilize outra porta disponível |

Para iniciar o servidor em outra porta:

```powershell
.\.venv\Scripts\python.exe manage.py runserver 8001
```

Acesse:

http://127.0.0.1:8001/

---

## 📐 Decisões de projeto

- Utilização do Python e Django para desenvolvimento web.
- Django REST Framework para disponibilização da API REST.
- SQLite como banco de dados padrão.
- ORM do Django para gerenciamento dos dados.
- Django Admin para operações CRUD.
- Controle de acesso administrativo.
- Dashboard para acompanhamento operacional.
- Projeção de demanda baseada em regra matemática.
- Geração manual de tarefas.
- Exportação de informações em CSV.
- Separação entre ambiente demonstrativo e produção.

---

## 📊 Escopo do projeto

| Componente | Situação |
|---|---|
| Sistema Web Django | Implementado |
| Dashboard operacional | Implementado |
| Gestão logística | Implementado |
| Gestão operacional | Implementado |
| CRUD pelo Django Admin | Implementado |
| Autenticação | Implementado |
| Controle de permissões | Implementado |
| API REST administrativa | Implementado |
| SQLite | Implementado |
| Projeção de demanda por regra | Implementado |
| Geração manual de tarefas | Implementado |
| Exportação CSV | Implementado |
| Machine Learning | Não implementado |
| Assistente virtual | Não implementado |
| Integração com WhatsApp | Não implementado |
| Gestão de pedidos | Não implementado |
| Auditoria dedicada | Não implementado |
| Exportação PDF | Não implementado |
| Implantação em produção | Pendente |

---

## 📈 Melhorias futuras

- Desenvolvimento de interface CRUD dedicada.
- Implementação de gerenciamento de pedidos.
- Gerenciamento avançado de estoques.
- Controle de fornecedores.
- Gerenciamento de transportadoras.
- Rastreamento de entregas.
- Planejamento e otimização de rotas.
- Integração com mapas interativos.
- Ampliação dos indicadores operacionais.
- Desenvolvimento de recursos de Business Intelligence.
- Previsão de demanda com Machine Learning.
- Desenvolvimento de assistente virtual.
- Integração com WhatsApp Business API.
- Notificações automatizadas.
- Geração de relatórios em PDF.
- Implementação de auditoria dedicada.
- Migração para PostgreSQL.
- Documentação da API com Swagger e OpenAPI.
- Ampliação da cobertura de testes.
- Containerização com Docker.
- Integração contínua com GitHub Actions.
- Automação de pipelines CI/CD.
- Monitoramento da aplicação.
- Implantação em ambiente de produção.

Essas funcionalidades representam possibilidades de evolução e não fazem parte do escopo atual.

---

## ⚠️ Limitações

- Protótipo destinado ao desenvolvimento local.
- Banco de dados SQLite.
- Operações CRUD concentradas no Django Admin.
- API REST destinada a administradores.
- Projeção de demanda baseada em cálculo matemático simples.
- Ausência de Machine Learning.
- Geração manual de tarefas.
- Ausência de integração com WhatsApp.
- Ausência de assistente virtual.
- Ausência de gerenciamento de pedidos.
- Ausência de auditoria dedicada.
- Ausência de exportação PDF.
- Necessidade de revisão técnica e de segurança antes da implantação.

---

## 🎓 Contexto técnico e acadêmico

Projeto voltado à aplicação de conhecimentos relacionados a:

- Desenvolvimento de Software Full Stack.
- Engenharia de Software.
- Desenvolvimento de Sistemas Web.
- Banco de Dados Relacionais.
- APIs REST.
- Segurança da Informação.
- Controle de Acesso.
- Gestão Logística.
- Gestão Operacional.
- Planejamento de Demanda.
- Análise de Dados.
- Indicadores Operacionais.
- Supply Chain Management.
- Transformação Digital.

---

## 👨‍💻 Autoria

- **Autor:** Hallison Assunção Costa
- **Projeto:** SIGLO — Sistema Integrado de Gestão Logística e Operacional
- **Organização do projeto:** Nexora Technologies
- **Área:** Desenvolvimento de Software Full Stack
- **Segmento:** Gestão Logística e Operacional

[![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/hallisonassuncao)

---

<p align="center">
  <strong>Nexora Technologies</strong>
</p>

<p align="center">
  Sistema Integrado de Gestão Logística e Operacional — SIGLO
</p>

<p align="center">
  Desenvolvido para fins acadêmicos e demonstrativos.
</p>

<p align="center">
  Tecnologia, inovação e eficiência operacional.
</p>
