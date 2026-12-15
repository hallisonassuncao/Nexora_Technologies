
# 📦 Nexora Technologies — SIGLO

### Sistema Integrado de Gestão Logística e Operacional

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-092E20?style=for-the-badge&logo=django&logoColor=white)
![Django REST Framework](https://img.shields.io/badge/Django_REST_Framework-A30000?style=for-the-badge)
![SQLite](https://img.shields.io/badge/SQLite-07405E?style=for-the-badge&logo=sqlite&logoColor=white)
![REST API](https://img.shields.io/badge/REST-API-009688?style=for-the-badge)
![Logistics](https://img.shields.io/badge/Logistics-Management-2563EB?style=for-the-badge)
![Security](https://img.shields.io/badge/Security-Access_Control-005F99?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Protótipo-orange?style=for-the-badge)

## 📋 Sobre o projeto

O **SIGLO — Sistema Integrado de Gestão Logística e Operacional**, da Nexora Technologies, é uma aplicação web desenvolvida para demonstrar soluções tecnológicas voltadas à gestão logística, ao acompanhamento operacional e à organização de informações empresariais.

A plataforma utiliza uma arquitetura Full Stack baseada em Python, Django, Django REST Framework (DRF) e SQLite, disponibilizando recursos de gerenciamento de registros, dashboard operacional, previsão de demanda, geração manual de tarefas e exportação de informações.

O projeto busca demonstrar como a transformação digital pode contribuir para a eficiência operacional, a centralização de informações e o apoio à tomada de decisões.

> [!IMPORTANT]
> O sistema possui caráter demonstrativo e está configurado para execução em ambiente de desenvolvimento local. A utilização em produção depende de avaliações técnicas, operacionais e de segurança.

---

## 🎯 Objetivos

- Centralizar informações logísticas e operacionais.
- Facilitar o gerenciamento de registros.
- Disponibilizar indicadores operacionais.
- Auxiliar no planejamento de demanda.
- Organizar tarefas operacionais.
- Disponibilizar informações por meio de uma API REST.
- Implementar autenticação e controle de acesso.
- Facilitar a exportação de informações.
- Aplicar boas práticas de desenvolvimento Full Stack.
- Demonstrar soluções tecnológicas aplicadas à logística.
- Apoiar a transformação digital dos processos empresariais.

---

## 🚀 Funcionalidades

| Funcionalidade | Descrição |
|---|---|
| 📊 Dashboard operacional | Visualização de informações operacionais |
| 📦 Gestão logística | Organização dos registros logísticos |
| ⚙️ Gestão operacional | Acompanhamento das informações cadastradas |
| 📈 Previsão de demanda | Projeção semanal baseada na demanda diária informada |
| 📋 Gestão de tarefas | Geração manual de tarefas pelo dashboard |
| 🔐 Autenticação | Acesso mediante usuário e senha |
| 👥 Administração | Gerenciamento de usuários e registros |
| 🗃️ CRUD | Operações de cadastro, consulta, edição e exclusão pelo Django Admin |
| 📡 API REST | Interface de acesso destinada a administradores |
| 📤 Exportação CSV | Exportação de informações pelo dashboard |
| 🗄️ Banco de dados | Persistência de informações com SQLite |

---

## 🛠️ Tecnologias utilizadas

| Tecnologia | Finalidade |
|---|---|
| Python | Linguagem principal do backend |
| Django | Framework de desenvolvimento web |
| Django REST Framework | Desenvolvimento da API REST |
| Django ORM | Gerenciamento e persistência dos dados |
| Django Admin | Administração de registros e usuários |
| SQLite | Banco de dados relacional |
| JSON | Representação de informações na API |
| CSV | Exportação de informações |
| PowerShell | Configuração e execução do ambiente Windows |
| Git | Controle de versão |
| GitHub | Hospedagem e documentação do código-fonte |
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

Estrutura resumida dos principais componentes identificados nas instruções de instalação.

O ambiente virtual `.venv` e o banco de dados local são criados durante a configuração do projeto.

Esses arquivos não devem ser incluídos no controle de versão quando contiverem informações locais ou sensíveis.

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

### 1. Configurar o ambiente virtual — Windows

Abra o terminal do Visual Studio Code na raiz do projeto.

Crie o ambiente virtual:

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

Informe o nome de usuário, e-mail e senha solicitados pelo Django.

### 7. Iniciar o servidor

```powershell
.\.venv\Scripts\python.exe manage.py runserver
```

Sistema disponível em:

http://127.0.0.1:8000/

Utilize as credenciais criadas durante a configuração.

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

A arquitetura conceitual representa a separação de responsabilidades entre interface, autenticação, regras de negócio, serviços, API REST e persistência de dados.

---

## 📊 Dashboard operacional

O dashboard disponibiliza informações relacionadas à gestão logística e operacional.

### Recursos

- Visualização das informações cadastradas.
- Acompanhamento operacional.
- Consulta de indicadores disponíveis.
- Projeção de demanda semanal.
- Geração manual de tarefas.
- Exportação de informações em CSV.

### Fluxo conceitual

```mermaid
flowchart LR
    A[(SQLite)] --> B[Django ORM]
    B --> C[Backend Django]
    C --> D[Processamento dos Dados]
    D --> E[Dashboard]
    D --> F[Previsão de Demanda]
    E --> G[Usuário]
    E --> H[Exportação CSV]
    E --> I[Geração Manual de Tarefas]
```

O dashboard utiliza as informações disponíveis no banco de dados da aplicação.

---

## 📦 Gestão logística e operacional

O módulo de gestão permite organizar os registros relacionados às atividades logísticas e operacionais.

As operações de gerenciamento são realizadas pelo painel administrativo do Django.

### Operações CRUD

| Operação | Descrição | Disponibilidade |
|---|---|---|
| Create | Cadastro de registros | Django Admin |
| Read | Consulta de registros | Django Admin |
| Update | Atualização de registros | Django Admin |
| Delete | Exclusão de registros | Django Admin |

As operações dependem das permissões concedidas ao usuário.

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

A versão atual não disponibiliza um módulo dedicado de gerenciamento de pedidos.

---

## 📈 Previsão de demanda

O SIGLO disponibiliza uma projeção de demanda semanal baseada em uma regra matemática simples.

O cálculo utiliza a demanda diária informada, multiplicada por sete dias.

### Fórmula

```text
Demanda Semanal = Demanda Diária × 7
```

### Exemplos de cálculo

| Demanda diária | Período | Demanda semanal |
|---:|---:|---:|
| 50 unidades | 7 dias | 350 unidades |
| 100 unidades | 7 dias | 700 unidades |
| 150 unidades | 7 dias | 1.050 unidades |
| 200 unidades | 7 dias | 1.400 unidades |
| 500 unidades | 7 dias | 3.500 unidades |

Os valores apresentados são exemplos ilustrativos.

### Fluxo de processamento

```mermaid
flowchart TD
    A[Demanda Diária Informada] --> B[Regra de Cálculo]
    B --> C[Multiplicação por 7]
    C --> D[Projeção Semanal]
    D --> E[Dashboard Operacional]
```

### Características

- Cálculo determinístico.
- Projeção para sete dias.
- Processamento baseado na demanda informada.
- Apoio ao planejamento operacional.
- Ausência de treinamento de modelos.
- Ausência de análise preditiva por Machine Learning.

> [!IMPORTANT]
> A previsão atual não utiliza inteligência artificial, aprendizado de máquina ou modelos estatísticos avançados. Trata-se de uma projeção matemática que pressupõe demanda diária constante.

---

## 📋 Gestão de tarefas operacionais

O sistema disponibiliza um recurso de geração manual de tarefas pelo dashboard.

O objetivo é demonstrar a organização de atividades relacionadas aos processos operacionais.

### Fluxo conceitual

```mermaid
flowchart TD
    A[Usuário Autenticado] --> B[Dashboard]
    B --> C[Solicitação Manual]
    C --> D[Geração de Tarefa]
    D --> E[Registro Operacional]
```

A geração depende de uma ação manual do usuário.

A versão atual não contempla um assistente virtual ou mecanismo de automação inteligente de tarefas.

---

## 🗄️ Banco de dados

O projeto utiliza SQLite integrado ao ORM do Django.

O banco de dados é criado durante a instalação, após a execução das migrações.

### Organização conceitual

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

O diagrama representa os principais grupos de informações e recursos do sistema, não necessariamente os nomes físicos das tabelas ou suas cardinalidades.

### Características

- Banco de dados relacional.
- Integração com Django ORM.
- Gerenciamento por migrações.
- Persistência local.
- Configuração simplificada.
- Adequado ao ambiente demonstrativo.

Para uma eventual implantação empresarial, recomenda-se avaliar a utilização de PostgreSQL.

---

## 📡 API REST

O sistema disponibiliza uma API REST desenvolvida com Django REST Framework.

O acesso à API é destinado a administradores.

### Endereço principal

```http
/api/
```

### Endereço local

http://127.0.0.1:8000/api/

### Características

| Recurso | Descrição |
|---|---|
| Framework | Django REST Framework |
| Arquitetura | REST |
| Acesso | Administradores |
| Representação de dados | JSON |
| Persistência | Django ORM e SQLite |

Os endpoints específicos e os métodos HTTP disponíveis devem ser consultados na configuração da API.

### Fluxo de comunicação

```mermaid
sequenceDiagram
    participant U as Administrador
    participant A as API REST
    participant D as Django REST Framework
    participant P as Permissões
    participant B as SQLite

    U->>A: Solicitação HTTP
    A->>D: Processa solicitação
    D->>P: Verifica autenticação e permissões

    alt Acesso autorizado
        P-->>D: Permissão concedida
        D->>B: Executa operação autorizada
        B-->>D: Retorna informações
        D-->>U: Resposta da API
    else Acesso não autorizado
        P-->>D: Permissão negada
        D-->>U: Acesso negado
    end
```

---

## 🔐 Autenticação e controle de acesso

O sistema utiliza os mecanismos de autenticação e autorização disponibilizados pelo Django.

### Recursos

- Autenticação por usuário e senha.
- Gerenciamento de usuários.
- Controle de permissões administrativas.
- Acesso restrito à API REST.
- Administração dos registros.
- Armazenamento de senhas por meio dos mecanismos de hash do Django.

### Fluxo de autenticação

```mermaid
flowchart TD
    A[Usuário] --> B[Tela de Login]
    B --> C[Autenticação Django]
    C --> D{Credenciais Válidas?}

    D -->|Não| E[Acesso Negado]
    D -->|Sim| F[Verificação de Permissões]

    F --> G[Dashboard]
    F --> H{Administrador Autorizado?}

    H -->|Sim| I[Django Admin e API REST]
    H -->|Não| J[Acesso Administrativo Restrito]
```

As permissões devem ser configuradas de acordo com as responsabilidades de cada usuário.

---

## ⚙️ Administração do sistema

O gerenciamento administrativo é realizado pelo Django Admin.

Para criar um superusuário:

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

> [!WARNING]
> O acesso administrativo deve ser concedido exclusivamente a usuários autorizados.

---

## 📤 Exportação de informações

O dashboard disponibiliza a exportação de informações em formato CSV.

### Formatos disponíveis

| Formato | Situação |
|---|---|
| CSV | Implementado |
| JSON | Disponível por meio da API REST |
| PDF | Não implementado |
| XLSX | Não informado no escopo atual |

Os arquivos CSV podem ser utilizados em ferramentas externas para organização e análise de informações.

### Fluxo de exportação

```mermaid
flowchart LR
    A[Dashboard] --> B[Solicitação de Exportação]
    B --> C[Backend Django]
    C --> D[Processamento dos Dados]
    D --> E[Arquivo CSV]
    E --> F[Usuário]
```

---

## 🛡️ Segurança da informação

O projeto utiliza mecanismos de segurança disponibilizados pelo Django e pelo Django REST Framework.

### Recursos atuais

- Autenticação de usuários.
- Controle de permissões.
- Proteção das credenciais de autenticação.
- Restrição administrativa da API REST.
- Gerenciamento de acesso ao Django Admin.

### Recomendações de segurança

- Utilizar senhas fortes.
- Restringir o acesso administrativo.
- Proteger as variáveis de ambiente.
- Atualizar as dependências.
- Configurar HTTPS.
- Implementar backups protegidos.
- Monitorar acessos.
- Realizar testes de segurança.
- Revisar periodicamente as permissões.
- Implementar mecanismos dedicados de auditoria.

> [!IMPORTANT]
> A versão atual não possui um módulo dedicado de auditoria operacional. Os mecanismos existentes não substituem uma avaliação completa de segurança.

---

## 🔏 Privacidade e proteção de dados

Antes da utilização do sistema em um ambiente empresarial, devem ser avaliados os requisitos relacionados à proteção de informações e à Lei Geral de Proteção de Dados (LGPD).

- Política de acesso às informações.
- Finalidade do tratamento dos dados.
- Base legal aplicável.
- Minimização dos dados coletados.
- Política de retenção e descarte.
- Proteção de credenciais.
- Segurança do banco de dados.
- Proteção de backups.
- Monitoramento de acessos.
- Procedimentos de resposta a incidentes.

A utilização de mecanismos de autenticação e autorização não representa conformidade automática com a LGPD.

---

## 🧪 Verificação e testes

Para verificar as configurações do Django:

```powershell
.\.venv\Scripts\python.exe manage.py check
```

Para executar eventuais testes automatizados disponíveis no projeto:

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
| Banco de dados | Validar a persistência das informações |
| Segurança | Identificar possíveis vulnerabilidades |

A existência, a cobertura e os resultados dos testes automatizados devem ser confirmados no ambiente de desenvolvimento.

---

## 🌐 Configuração para produção

A configuração atual é destinada à execução local do protótipo.

Antes de uma eventual implantação empresarial, recomenda-se:

| Componente | Recomendação |
|---|---|
| Banco de dados | PostgreSQL |
| Comunicação | HTTPS |
| Servidor | WSGI ou ASGI adequado à produção |
| SECRET_KEY | Chave aleatória e protegida |
| DEBUG | Desativado |
| ALLOWED_HOSTS | Configuração de hosts autorizados |
| Credenciais | Variáveis de ambiente protegidas |
| Backups | Cópias periódicas e protegidas |
| Logs | Monitoramento de operações |
| Auditoria | Implementação de módulo dedicado |
| Segurança | Testes de vulnerabilidades |
| Desempenho | Testes de carga |
| Infraestrutura | Ambiente de hospedagem adequado |
| Privacidade | Avaliação de adequação à LGPD |

O servidor de desenvolvimento do Django não deve ser utilizado como servidor de produção.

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

- Utilização do Python e Django para desenvolvimento Full Stack.
- Django REST Framework para disponibilização da API REST.
- SQLite como banco de dados local.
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
| Gestão de registros logísticos | Implementado |
| Gestão de registros operacionais | Implementado |
| CRUD pelo Django Admin | Implementado |
| Autenticação | Implementado |
| Controle de permissões | Implementado |
| API REST administrativa | Implementado |
| Django REST Framework | Implementado |
| SQLite | Implementado |
| Previsão de demanda por regra | Implementado |
| Geração manual de tarefas | Implementado |
| Exportação CSV | Implementado |
| Machine Learning | Não implementado |
| Inteligência artificial generativa | Não implementado |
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
- Monitoramento de operações em tempo real.
- Ampliação dos indicadores logísticos.
- Desenvolvimento de recursos de Business Intelligence.
- Implementação de previsão de demanda com Machine Learning.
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
- Implantação em infraestrutura de produção.

Essas funcionalidades representam possibilidades de evolução e não fazem parte do escopo atual.

---

## ⚠️ Limitações

- Protótipo destinado ao desenvolvimento local.
- Banco de dados SQLite.
- Operações CRUD concentradas no Django Admin.
- API REST destinada a administradores.
- Previsão de demanda baseada em cálculo matemático simples.
- Ausência de modelos de Machine Learning.
- Geração manual de tarefas.
- Ausência de integração com WhatsApp.
- Ausência de assistente virtual.
- Ausência de módulo de pedidos.
- Ausência de auditoria dedicada.
- Ausência de exportação PDF.
- Necessidade de revisão técnica e de segurança antes da implantação.

O sistema não substitui uma plataforma logística empresarial homologada.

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
- Automação de Processos.

---

## 👨‍💻 Autoria

- **Autor:** Hallison Assunção Costa
- **Projeto:** SIGLO
- **Organização do projeto:** Nexora Technologies
- **Área:** Desenvolvimento de Software Full Stack
- **Segmento:** Gestão Logística e Operacional
- **Localidade:** Brasília — Distrito Federal

[![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/hallisonassuncao)

---

<p align="center">
  <strong>NEXORA TECHNOLOGIES</strong>
</p>

<p align="center">
  SIGLO — Sistema Integrado de Gestão Logística e Operacional
</p>

<p align="center">
  Desenvolvido para fins acadêmicos e demonstrativos.
</p>

<p align="center">
  📦 Tecnologia • Logística • Inovação • Eficiência Operacional
</p>
