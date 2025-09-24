# Análise e Planeamento da Arquitetura do Sistema

## 1. Introdução

Este documento detalha a análise e o planeamento da arquitetura para o desenvolvimento de uma aplicação web de gestão de serviços. O objetivo é criar uma solução robusta, escalável e de fácil utilização para empresas que necessitam de gerir agendamentos, orçamentos, faturação, clientes e técnicos de forma eficiente. A aplicação será responsiva, garantindo uma experiência consistente em dispositivos desktop e mobile.

## 2. Requisitos Funcionais

Os requisitos funcionais descrevem as funcionalidades específicas que o sistema deve oferecer aos utilizadores.

### 2.1. Gestão de Serviços

- **Agenda de serviços:** O sistema deve permitir a criação, visualização, edição e cancelamento de agendamentos de serviços com um calendário integrado.
- **Registo de pedidos de clientes:** Deve ser possível registar novos pedidos de clientes para instalações, manutenções e reparações.
- **Atribuição de técnicos:** O sistema deve permitir a atribuição de técnicos a serviços específicos, considerando a sua disponibilidade.
- **Controlo do estado do serviço:** Deve ser possível atualizar e visualizar o estado de cada serviço (pendente, em execução, concluído).
- **Notificações automáticas:** O sistema deve enviar notificações automáticas (e-mail/SMS) para clientes e técnicos sobre agendamentos, alterações e conclusões de serviços.

### 2.2. Orçamentos e Faturação

- **Criação de orçamentos:** Capacidade de criar orçamentos personalizados em euros (€) de forma rápida e intuitiva.
- **Conversão de orçamentos:** Orçamentos aprovados devem poder ser convertidos em ordens de serviço com um clique.
- **Gestão de faturas e recibos:** O sistema deve permitir a criação, gestão e emissão de faturas e recibos.
- **Exportação de documentos:** Faturas e recibos devem ser exportáveis em formato PDF.

### 2.3. Gestão Financeira e Contabilidade

- **Controlo de despesas:** Registo e categorização de despesas da empresa (combustível, materiais, salários, etc.).
- **Relatórios financeiros:** Geração de relatórios de lucros, custos e fluxo de caixa.
- **Exportação de relatórios:** Relatórios financeiros devem ser exportáveis para Excel/PDF.

### 2.4. Gestão de Clientes

- **Base de dados de clientes:** Manutenção de uma base de dados completa com contactos, histórico de serviços e orçamentos associados a cada cliente.
- **Pesquisa rápida:** Funcionalidade de pesquisa eficiente por cliente, serviço ou data.

### 2.5. Gestão de Técnicos/Funcionários

- **Registo de técnicos:** Registo e gestão de informações de técnicos e funcionários.
- **Disponibilidade de técnicos:** Registo da disponibilidade de cada técnico para atribuição de serviços.
- **Controlo de horas e serviços:** Monitorização das horas trabalhadas e dos serviços executados por cada técnico.

### 2.6. Melhorias Sugeridas (Funcionalidades Adicionais)

- **Dashboard inicial:** Um painel de controlo com uma visão geral dos próximos serviços, pagamentos pendentes e faturação do mês.
- **Pedidos online de clientes:** Formulário online para clientes enviarem pedidos de serviço diretamente.
- **Relatórios de produtividade:** Relatórios detalhados de produtividade por técnico e estatísticas dos serviços mais executados.
- **Backup automático:** Funcionalidade de backup automático da base de dados.
- **Multiusuário e níveis de acesso:** Suporte a múltiplos utilizadores com diferentes níveis de acesso (Administrador, Técnico, Financeiro).

## 3. Requisitos Não Funcionais

Os requisitos não funcionais descrevem como o sistema deve funcionar, focando em atributos de qualidade.

- **Performance:** O sistema deve ser rápido e responsivo, com tempos de carregamento de página e resposta de API otimizados.
- **Segurança:** Implementação de autenticação segura (login, gestão de sessões, permissões baseadas em funções) e proteção contra vulnerabilidades comuns (SQL injection, XSS).
- **Usabilidade:** Interface moderna, intuitiva e fácil de usar para todos os tipos de utilizadores.
- **Responsividade:** A aplicação deve ser totalmente responsiva, adaptando-se a diferentes tamanhos de ecrã (desktop, tablet, mobile).
- **Escalabilidade:** A arquitetura deve permitir o crescimento futuro do número de utilizadores e dados sem degradação significativa da performance.
- **Manutenibilidade:** O código deve ser bem estruturado, documentado e fácil de manter e estender.
- **Fiabilidade:** O sistema deve ser estável e robusto, minimizando falhas e garantindo a integridade dos dados.
- **Disponibilidade:** Alta disponibilidade do serviço, com mecanismos de recuperação de desastres e backup.

## 4. Arquitetura do Sistema

A arquitetura proposta para a aplicação será baseada num modelo cliente-servidor, com uma abordagem de API RESTful para a comunicação entre o frontend e o backend. Será adotada uma arquitetura em camadas para garantir modularidade e separação de responsabilidades.

### 4.1. Camadas da Arquitetura

- **Camada de Apresentação (Frontend):** Responsável pela interface de utilizador e interação com o cliente. Será uma Single Page Application (SPA) para uma experiência fluida.
- **Camada de Lógica de Negócio (Backend):** Contém a lógica central da aplicação, processa os pedidos do frontend, interage com a base de dados e implementa as regras de negócio.
- **Camada de Dados (Base de Dados):** Armazena todos os dados da aplicação de forma persistente e segura.

### 4.2. Diagrama de Arquitetura (Conceitual)

```mermaid
graph TD
    A[Utilizador] -->|Acede via| B(Browser Web/Mobile)
    B -->|Faz requisições HTTP/HTTPS| C[Frontend (SPA)]
    C -->|API RESTful (JSON)| D[Backend (API)]
    D -->|Queries SQL| E[Base de Dados Relacional]
    D -->|Serviço de Notificações| F(E-mail/SMS)
```

## 5. Escolha de Tecnologias

Com base nos requisitos funcionais e não funcionais, e considerando as 


melhorias sugeridas, as seguintes tecnologias são propostas:

### 5.1. Frontend

- **Framework:** React.js (com Next.js para otimização e SSR/SSG) ou Vue.js. Ambos são frameworks modernos, robustos e com grandes comunidades, ideais para construir SPAs responsivas e interfaces de utilizador complexas. A escolha final dependerá de fatores como a experiência da equipa e a necessidade de Server-Side Rendering (SSR) ou Static Site Generation (SSG).
- **Linguagem:** JavaScript/TypeScript. TypeScript é fortemente recomendado para projetos de maior dimensão devido à sua tipagem estática, que melhora a manutenibilidade e reduz erros.
- **Estilização:** Tailwind CSS ou Styled Components. Tailwind CSS oferece uma abordagem utilitária para CSS, acelerando o desenvolvimento e garantindo consistência. Styled Components permite escrever CSS diretamente em componentes React/Vue, facilitando a gestão de estilos.
- **Componentes UI:** Bibliotecas como Material-UI (para React) ou Vuetify (para Vue) podem ser utilizadas para acelerar o desenvolvimento da interface, fornecendo componentes pré-construídos e acessíveis.

### 5.2. Backend

- **Linguagem/Framework:** Python com Django REST Framework ou Node.js com Express.js. Ambos são excelentes escolhas para construir APIs RESTful. Python/Django é conhecido pela sua 


rapidez de desenvolvimento e vasta gama de bibliotecas, enquanto Node.js/Express.js é ideal para aplicações em tempo real e para equipas que já utilizam JavaScript no frontend, permitindo uma stack unificada. Para este projeto, Python com Django REST Framework será a escolha inicial devido à sua robustez, segurança e ferramentas ORM maduras, que facilitam a interação com bases de dados relacionais.
- **Autenticação:** JWT (JSON Web Tokens) para autenticação stateless, permitindo que o frontend armazene o token e o envie em cada requisição autenticada. OAuth2 pode ser considerado para integrações futuras com serviços externos.

### 5.3. Base de Dados

- **Tipo:** Base de dados relacional.
- **Sistema:** PostgreSQL. É uma base de dados relacional open-source robusta, escalável e rica em funcionalidades, ideal para aplicações empresariais. Oferece excelente suporte a integridade de dados, transações complexas e extensões geoespaciais, se necessário.
- **ORM (Object-Relational Mapping):** Django ORM (se usar Django) ou SQLAlchemy (para Python genérico). Um ORM simplifica a interação com a base de dados, permitindo manipular dados usando objetos Python em vez de SQL puro.

## 6. Estrutura de Autenticação e Autorização

A segurança é um pilar fundamental desta aplicação. Será implementado um sistema de autenticação e autorização robusto para proteger os dados e garantir que os utilizadores acedam apenas aos recursos para os quais têm permissão.

### 6.1. Autenticação

- **Registo de Utilizadores:** Os novos utilizadores (administradores, técnicos, financeiros) serão registados no sistema, com validação de e-mail e políticas de palavra-passe fortes.
- **Login:** Os utilizadores farão login com credenciais (e-mail/nome de utilizador e palavra-passe). Após a autenticação bem-sucedida, um JWT será emitido e enviado para o cliente.
- **JWT (JSON Web Tokens):** O token JWT será utilizado para autenticar requisições subsequentes. O token conterá informações sobre o utilizador e as suas permissões, sendo assinado digitalmente para garantir a sua integridade e autenticidade. O token terá um tempo de expiração para aumentar a segurança.
- **Gestão de Sessões:** O frontend será responsável por armazenar o JWT (preferencialmente em `localStorage` ou `sessionStorage` para conveniência, ou `httpOnly cookies` para maior segurança contra XSS, dependendo da configuração do projeto) e incluí-lo no cabeçalho `Authorization` de cada requisição para o backend.

### 6.2. Autorização (Controlo de Acesso Baseado em Funções - RBAC)

- **Funções de Utilizador:** Serão definidas diferentes funções com permissões específicas:
    - **Administrador:** Acesso total a todas as funcionalidades do sistema, incluindo gestão de utilizadores, configurações e relatórios financeiros.
    - **Técnico:** Acesso à agenda de serviços atribuídos, atualização do estado dos serviços, registo de horas e materiais. Não terá acesso a informações financeiras sensíveis ou gestão de utilizadores.
    - **Financeiro:** Acesso a orçamentos, faturação, gestão de despesas e relatórios financeiros. Não terá acesso à gestão de serviços ou técnicos.
- **Permissões:** Cada função terá um conjunto granular de permissões (e.g., `can_create_service`, `can_view_invoice`, `can_edit_user`).
- **Verificação de Permissões:** O backend verificará as permissões do utilizador (extraídas do JWT) em cada requisição para garantir que o utilizador tem autorização para realizar a ação solicitada. Middleware ou decoradores serão utilizados para simplificar esta verificação.

## 7. Considerações de Segurança Adicionais

- **HTTPS:** Todas as comunicações entre o cliente e o servidor serão encriptadas usando HTTPS para proteger os dados em trânsito.
- **Validação de Entrada:** Todas as entradas do utilizador serão rigorosamente validadas no backend para prevenir ataques como SQL Injection e Cross-Site Scripting (XSS).
- **Proteção CSRF:** Será implementada proteção contra Cross-Site Request Forgery (CSRF) para requisições que modificam dados.
- **Rate Limiting:** Implementação de limites de taxa para endpoints críticos (e.g., login) para mitigar ataques de força bruta.
- **Segurança de Palavra-passe:** As palavras-passe dos utilizadores serão armazenadas de forma segura, utilizando hashing forte (e.g., bcrypt) e salting.

## 8. Próximos Passos

Com esta análise e planeamento da arquitetura concluídos, os próximos passos incluem o design detalhado da base de dados e a configuração do ambiente de desenvolvimento do backend, conforme descrito na Fase 2 do plano de tarefas.



## 9. Esboço do Modelo de Dados Inicial

O modelo de dados inicial será projetado para suportar todas as funcionalidades identificadas, com foco na normalização para garantir a integridade e eficiência da base de dados. Abaixo, apresentamos um esboço das principais entidades e seus relacionamentos.

### 9.1. Entidades Principais

- **Utilizador (User):** Representa os utilizadores do sistema (Administradores, Técnicos, Financeiros).
    - `id` (PK)
    - `username` (Unique)
    - `email` (Unique)
    - `password_hash`
    - `role` (e.g., 'admin', 'technician', 'finance')
    - `first_name`
    - `last_name`
    - `is_active`
    - `date_joined`

- **Cliente (Client):** Informações sobre os clientes da empresa.
    - `id` (PK)
    - `name`
    - `contact_person`
    - `email`
    - `phone`
    - `address`
    - `nif` (Número de Identificação Fiscal)
    - `created_at`
    - `updated_at`

- **Serviço (Service):** Detalhes de cada serviço agendado ou realizado.
    - `id` (PK)
    - `client_id` (FK para Cliente)
    - `title`
    - `description`
    - `service_type` (e.g., 'installation', 'maintenance', 'repair')
    - `scheduled_start_time`
    - `scheduled_end_time`
    - `actual_start_time`
    - `actual_end_time`
    - `status` (e.g., 'pending', 'in_progress', 'completed', 'cancelled')
    - `notes`
    - `created_at`
    - `updated_at`

- **Atribuição de Serviço (ServiceAssignment):** Liga um técnico a um serviço.
    - `id` (PK)
    - `service_id` (FK para Serviço)
    - `technician_id` (FK para Utilizador, onde `role` = 'technician')
    - `assigned_at`
    - `completed_at`

- **Orçamento (Quotation):** Detalhes dos orçamentos criados.
    - `id` (PK)
    - `client_id` (FK para Cliente)
    - `quotation_number` (Unique)
    - `issue_date`
    - `due_date`
    - `total_amount`
    - `status` (e.g., 'draft', 'sent', 'approved', 'rejected')
    - `service_id` (FK opcional para Serviço, se o orçamento for gerado a partir de um serviço)
    - `created_at`
    - `updated_at`

- **Item de Orçamento (QuotationItem):** Itens individuais dentro de um orçamento.
    - `id` (PK)
    - `quotation_id` (FK para Orçamento)
    - `description`
    - `quantity`
    - `unit_price`
    - `total_price`

- **Fatura (Invoice):** Detalhes das faturas emitidas.
    - `id` (PK)
    - `client_id` (FK para Cliente)
    - `quotation_id` (FK opcional para Orçamento)
    - `invoice_number` (Unique)
    - `issue_date`
    - `due_date`
    - `total_amount`
    - `status` (e.g., 'pending', 'paid', 'overdue')
    - `created_at`
    - `updated_at`

- **Item de Fatura (InvoiceItem):** Itens individuais dentro de uma fatura.
    - `id` (PK)
    - `invoice_id` (FK para Fatura)
    - `description`
    - `quantity`
    - `unit_price`
    - `total_price`

- **Despesa (Expense):** Registo das despesas da empresa.
    - `id` (PK)
    - `description`
    - `amount`
    - `expense_date`
    - `category` (e.g., 'fuel', 'materials', 'salaries')
    - `user_id` (FK para Utilizador, quem registou a despesa)
    - `created_at`
    - `updated_at`

### 9.2. Relacionamentos (Exemplos)

- Um `Cliente` pode ter múltiplos `Serviços`, `Orçamentos` e `Faturas`.
- Um `Serviço` pode ter múltiplos `ServiceAssignment` (se houver mais de um técnico).
- Um `Utilizador` (Técnico) pode ser atribuído a múltiplos `ServiceAssignment`.
- Um `Orçamento` pode ter múltiplos `QuotationItem`.
- Uma `Fatura` pode ter múltiplos `InvoiceItem`.
- Um `Utilizador` pode registar múltiplas `Despesas`.

### 9.3. Diagrama ER (Conceitual)

```mermaid
erDiagram
    USER ||--o{ SERVICEASSIGNMENT : 


assigns
    USER ||--o{ EXPENSE : records
    CLIENT ||--o{ SERVICE : requests
    CLIENT ||--o{ QUOTATION : receives
    CLIENT ||--o{ INVOICE : receives
    SERVICE ||--o{ SERVICEASSIGNMENT : has
    QUOTATION ||--o{ QUOTATIONITEM : contains
    INVOICE ||--o{ INVOICEITEM : contains
    QUOTATION }|..| INVOICE : converts_to
    SERVICE }|..| QUOTATION : generates_from


