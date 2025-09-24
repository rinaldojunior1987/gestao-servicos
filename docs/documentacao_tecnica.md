# Documentação Técnica - Sistema de Gestão de Serviços

**Versão:** 1.0  
**Data:** 24 de Setembro de 2025  
**Autor:** Manus AI  

## Índice

1. [Visão Geral da Arquitetura](#visão-geral-da-arquitetura)
2. [Tecnologias Utilizadas](#tecnologias-utilizadas)
3. [Estrutura da Base de Dados](#estrutura-da-base-de-dados)
4. [APIs e Endpoints](#apis-e-endpoints)
5. [Autenticação e Segurança](#autenticação-e-segurança)
6. [Instalação e Configuração](#instalação-e-configuração)
7. [Deployment e Produção](#deployment-e-produção)
8. [Manutenção e Monitorização](#manutenção-e-monitorização)

---

## Visão Geral da Arquitetura

### Arquitetura do Sistema

O Sistema de Gestão de Serviços foi desenvolvido seguindo uma arquitetura moderna de três camadas, separando claramente as responsabilidades entre apresentação, lógica de negócio e persistência de dados. Esta abordagem garante escalabilidade, manutenibilidade e flexibilidade para futuras expansões.

**Camada de Apresentação (Frontend)** - Implementada em React 18 com TypeScript, utiliza componentes funcionais e hooks para gestão de estado. A interface é responsiva e otimizada para diferentes dispositivos, desde smartphones até monitores de alta resolução.

**Camada de Lógica de Negócio (Backend)** - Desenvolvida em Python com Flask 2.3, implementa todas as regras de negócio e validações. Utiliza SQLAlchemy como ORM para abstração da base de dados e Flask-JWT-Extended para gestão de autenticação.

**Camada de Dados** - Base de dados relacional SQLite para desenvolvimento e PostgreSQL para produção. O esquema foi normalizado para garantir integridade referencial e otimizado para performance em consultas frequentes.

### Padrões Arquiteturais

O sistema implementa vários padrões arquiteturais reconhecidos:

**Model-View-Controller (MVC)** - Separação clara entre modelos de dados (SQLAlchemy), vistas (React Components) e controladores (Flask Routes).

**Repository Pattern** - Abstração do acesso a dados através de classes repository que encapsulam operações CRUD complexas.

**Dependency Injection** - Utilização de injeção de dependências para facilitar testes unitários e manutenção do código.

**RESTful API Design** - APIs seguem princípios REST com utilização adequada de métodos HTTP e códigos de resposta.

### Comunicação Entre Camadas

A comunicação entre frontend e backend é realizada exclusivamente através de APIs REST sobre HTTPS:

**Formato de Dados** - JSON para todas as trocas de dados, garantindo compatibilidade e facilidade de parsing.

**Autenticação** - JWT (JSON Web Tokens) para autenticação stateless, permitindo escalabilidade horizontal.

**Validação** - Validação dupla tanto no frontend (UX) como no backend (segurança).

**Tratamento de Erros** - Sistema consistente de códigos de erro HTTP com mensagens descritivas em português.

---

## Tecnologias Utilizadas

### Stack Frontend

**React 18.2.0** - Biblioteca JavaScript para construção de interfaces de utilizador, escolhida pela sua maturidade, comunidade ativa e excelente performance com Virtual DOM.

**TypeScript 5.0** - Superset do JavaScript que adiciona tipagem estática, melhorando a qualidade do código e reduzindo bugs em tempo de execução.

**Vite 4.4** - Build tool moderna que oferece hot module replacement extremamente rápido e otimizações avançadas para produção.

**Tailwind CSS 3.3** - Framework CSS utility-first que permite desenvolvimento rápido de interfaces responsivas e consistentes.

**Shadcn/ui** - Biblioteca de componentes baseada em Radix UI e Tailwind CSS, fornecendo componentes acessíveis e customizáveis.

**Lucide React** - Biblioteca de ícones SVG otimizados para React, garantindo consistência visual em toda a aplicação.

**React Hook Form** - Biblioteca para gestão de formulários com validação integrada e performance otimizada.

**Axios** - Cliente HTTP para comunicação com APIs, oferecendo interceptors e tratamento avançado de erros.

### Stack Backend

**Python 3.11** - Linguagem de programação escolhida pela sua legibilidade, vasta biblioteca padrão e excelente suporte para desenvolvimento web.

**Flask 2.3** - Micro-framework web minimalista que oferece flexibilidade total na arquitetura da aplicação.

**SQLAlchemy 2.0** - ORM (Object-Relational Mapping) que abstrai operações de base de dados e suporta múltiplos motores de base de dados.

**Flask-JWT-Extended** - Extensão para Flask que implementa autenticação JWT com funcionalidades avançadas como refresh tokens e blacklisting.

**Flask-CORS** - Extensão para gestão de Cross-Origin Resource Sharing, essencial para comunicação frontend-backend.

**Marshmallow** - Biblioteca para serialização/deserialização de objetos Python e validação de dados de entrada.

**Werkzeug** - Biblioteca WSGI que fornece utilitários para desenvolvimento web, incluída no Flask.

### Base de Dados

**SQLite** - Base de dados embebida utilizada em desenvolvimento pela sua simplicidade e zero configuração.

**PostgreSQL** - Base de dados relacional robusta recomendada para produção, oferecendo ACID compliance e excelente performance.

**Alembic** - Ferramenta de migração de base de dados integrada com SQLAlchemy para gestão de alterações de esquema.

### Ferramentas de Desenvolvimento

**Git** - Sistema de controlo de versões distribuído para gestão do código fonte.

**ESLint** - Linter para JavaScript/TypeScript que identifica e corrige problemas de código.

**Prettier** - Formatador de código que garante consistência de estilo em todo o projeto.

**Jest** - Framework de testes para JavaScript com suporte nativo para React e TypeScript.

**Pytest** - Framework de testes para Python com sintaxe simples e funcionalidades avançadas.

### Infraestrutura e Deployment

**Docker** - Containerização da aplicação para garantir consistência entre ambientes de desenvolvimento e produção.

**Nginx** - Servidor web utilizado como reverse proxy e para servir ficheiros estáticos.

**Gunicorn** - Servidor WSGI Python para produção, oferecendo múltiplos workers e gestão de processos.

**Let's Encrypt** - Certificados SSL gratuitos para garantir comunicação segura HTTPS.

---

## Estrutura da Base de Dados

### Modelo Entidade-Relacionamento

A base de dados foi modelada seguindo princípios de normalização até à terceira forma normal, garantindo integridade dos dados e minimizando redundância.

### Tabelas Principais

**users** - Armazena informações dos utilizadores do sistema
```sql
CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username VARCHAR(80) UNIQUE NOT NULL,
    email VARCHAR(120) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    first_name VARCHAR(100) NOT NULL,
    last_name VARCHAR(100) NOT NULL,
    role VARCHAR(20) NOT NULL CHECK (role IN ('admin', 'technician', 'finance')),
    is_active BOOLEAN DEFAULT TRUE,
    date_joined DATETIME DEFAULT CURRENT_TIMESTAMP,
    last_login DATETIME
);
```

**clients** - Informações dos clientes da empresa
```sql
CREATE TABLE clients (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name VARCHAR(200) NOT NULL,
    email VARCHAR(120),
    phone VARCHAR(20),
    address TEXT,
    city VARCHAR(100),
    postal_code VARCHAR(10),
    tax_number VARCHAR(20),
    client_type VARCHAR(20) DEFAULT 'individual' CHECK (client_type IN ('individual', 'company')),
    payment_terms INTEGER DEFAULT 30,
    credit_limit DECIMAL(10,2) DEFAULT 0.00,
    notes TEXT,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP
);
```

**services** - Registo de serviços prestados
```sql
CREATE TABLE services (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title VARCHAR(200) NOT NULL,
    description TEXT,
    client_id INTEGER NOT NULL,
    service_type VARCHAR(20) NOT NULL CHECK (service_type IN ('installation', 'maintenance', 'repair')),
    status VARCHAR(20) DEFAULT 'pending' CHECK (status IN ('pending', 'scheduled', 'in_progress', 'completed', 'cancelled')),
    priority VARCHAR(10) DEFAULT 'normal' CHECK (priority IN ('low', 'normal', 'high', 'urgent')),
    scheduled_date DATETIME,
    completed_date DATETIME,
    estimated_duration INTEGER,
    actual_duration INTEGER,
    location_address TEXT,
    materials_cost DECIMAL(10,2) DEFAULT 0.00,
    labor_cost DECIMAL(10,2) DEFAULT 0.00,
    total_cost DECIMAL(10,2) DEFAULT 0.00,
    notes TEXT,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (client_id) REFERENCES clients (id)
);
```

**service_assignments** - Atribuição de técnicos aos serviços
```sql
CREATE TABLE service_assignments (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    service_id INTEGER NOT NULL,
    user_id INTEGER NOT NULL,
    assigned_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    role VARCHAR(20) DEFAULT 'primary' CHECK (role IN ('primary', 'secondary', 'supervisor')),
    FOREIGN KEY (service_id) REFERENCES services (id),
    FOREIGN KEY (user_id) REFERENCES users (id),
    UNIQUE(service_id, user_id)
);
```

**quotations** - Orçamentos criados para clientes
```sql
CREATE TABLE quotations (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    client_id INTEGER NOT NULL,
    quotation_number VARCHAR(50) UNIQUE NOT NULL,
    title VARCHAR(200) NOT NULL,
    description TEXT,
    status VARCHAR(20) DEFAULT 'draft' CHECK (status IN ('draft', 'sent', 'approved', 'rejected', 'expired')),
    subtotal DECIMAL(10,2) NOT NULL DEFAULT 0.00,
    tax_amount DECIMAL(10,2) NOT NULL DEFAULT 0.00,
    total_amount DECIMAL(10,2) NOT NULL DEFAULT 0.00,
    valid_until DATE,
    notes TEXT,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (client_id) REFERENCES clients (id)
);
```

**quotation_items** - Itens individuais dos orçamentos
```sql
CREATE TABLE quotation_items (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    quotation_id INTEGER NOT NULL,
    description VARCHAR(500) NOT NULL,
    quantity DECIMAL(10,3) NOT NULL DEFAULT 1.000,
    unit_price DECIMAL(10,2) NOT NULL,
    total_price DECIMAL(10,2) NOT NULL,
    item_type VARCHAR(20) DEFAULT 'service' CHECK (item_type IN ('service', 'material', 'labor')),
    FOREIGN KEY (quotation_id) REFERENCES quotations (id)
);
```

**invoices** - Faturas emitidas
```sql
CREATE TABLE invoices (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    client_id INTEGER NOT NULL,
    service_id INTEGER,
    quotation_id INTEGER,
    invoice_number VARCHAR(50) UNIQUE NOT NULL,
    status VARCHAR(20) DEFAULT 'pending' CHECK (status IN ('pending', 'sent', 'paid', 'overdue', 'cancelled')),
    issue_date DATE NOT NULL,
    due_date DATE NOT NULL,
    payment_date DATE,
    subtotal DECIMAL(10,2) NOT NULL DEFAULT 0.00,
    tax_amount DECIMAL(10,2) NOT NULL DEFAULT 0.00,
    total_amount DECIMAL(10,2) NOT NULL DEFAULT 0.00,
    payment_method VARCHAR(20),
    notes TEXT,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (client_id) REFERENCES clients (id),
    FOREIGN KEY (service_id) REFERENCES services (id),
    FOREIGN KEY (quotation_id) REFERENCES quotations (id)
);
```

**invoice_items** - Itens das faturas
```sql
CREATE TABLE invoice_items (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    invoice_id INTEGER NOT NULL,
    description VARCHAR(500) NOT NULL,
    quantity DECIMAL(10,3) NOT NULL DEFAULT 1.000,
    unit_price DECIMAL(10,2) NOT NULL,
    total_price DECIMAL(10,2) NOT NULL,
    FOREIGN KEY (invoice_id) REFERENCES invoices (id)
);
```

**expenses** - Registo de despesas da empresa
```sql
CREATE TABLE expenses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    category VARCHAR(50) NOT NULL,
    description VARCHAR(500) NOT NULL,
    amount DECIMAL(10,2) NOT NULL,
    expense_date DATE NOT NULL,
    payment_method VARCHAR(20),
    receipt_number VARCHAR(100),
    notes TEXT,
    created_by INTEGER NOT NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (created_by) REFERENCES users (id)
);
```

### Índices e Otimizações

Para garantir performance adequada, foram criados índices estratégicos:

```sql
-- Índices para pesquisas frequentes
CREATE INDEX idx_services_client_id ON services(client_id);
CREATE INDEX idx_services_status ON services(status);
CREATE INDEX idx_services_scheduled_date ON services(scheduled_date);
CREATE INDEX idx_invoices_client_id ON invoices(client_id);
CREATE INDEX idx_invoices_status ON invoices(status);
CREATE INDEX idx_invoices_due_date ON invoices(due_date);
CREATE INDEX idx_expenses_category ON expenses(category);
CREATE INDEX idx_expenses_date ON expenses(expense_date);

-- Índices compostos para consultas complexas
CREATE INDEX idx_services_client_status ON services(client_id, status);
CREATE INDEX idx_invoices_client_status ON invoices(client_id, status);
```

### Triggers e Constraints

Implementação de regras de negócio ao nível da base de dados:

```sql
-- Trigger para atualizar timestamp de modificação
CREATE TRIGGER update_services_timestamp 
    AFTER UPDATE ON services
    FOR EACH ROW
    BEGIN
        UPDATE services SET updated_at = CURRENT_TIMESTAMP WHERE id = NEW.id;
    END;

-- Constraint para garantir datas lógicas
ALTER TABLE services ADD CONSTRAINT check_dates 
    CHECK (completed_date IS NULL OR completed_date >= scheduled_date);

-- Constraint para valores monetários positivos
ALTER TABLE invoices ADD CONSTRAINT check_positive_amounts 
    CHECK (subtotal >= 0 AND tax_amount >= 0 AND total_amount >= 0);
```

### Procedimentos de Backup

Estratégia de backup implementada para garantir integridade dos dados:

**Backup Incremental Diário** - Backup das alterações realizadas nas últimas 24 horas.

**Backup Completo Semanal** - Backup completo da base de dados todos os domingos.

**Backup de Arquivo Mensal** - Backup comprimido e arquivado para retenção de longo prazo.

**Teste de Recuperação** - Testes mensais de recuperação para validar integridade dos backups.


---

## APIs e Endpoints

### Estrutura das APIs

O sistema implementa uma API RESTful completa que segue as melhores práticas de design, oferecendo endpoints consistentes e bem documentados para todas as operações do sistema.

### Autenticação

**POST /api/auth/login**
```json
{
  "email": "admin@empresa.com",
  "password": "admin123"
}
```
Resposta de sucesso (200):
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "user": {
    "id": 1,
    "username": "admin",
    "email": "admin@empresa.com",
    "first_name": "Administrador",
    "last_name": "Sistema",
    "role": "admin",
    "is_active": true,
    "date_joined": "2025-09-24T11:29:04.960239"
  }
}
```

**GET /api/auth/profile**
Headers: `Authorization: Bearer <token>`
Resposta (200):
```json
{
  "id": 1,
  "username": "admin",
  "email": "admin@empresa.com",
  "first_name": "Administrador",
  "last_name": "Sistema",
  "role": "admin",
  "is_active": true,
  "date_joined": "2025-09-24T11:29:04.960239",
  "last_login": "2025-09-24T11:35:27.123456"
}
```

**POST /api/auth/register** (Apenas Administradores)
```json
{
  "username": "novo_tecnico",
  "email": "tecnico@empresa.com",
  "password": "senha_segura",
  "first_name": "João",
  "last_name": "Silva",
  "role": "technician"
}
```

### Gestão de Utilizadores

**GET /api/users/** - Lista todos os utilizadores (Apenas Administradores)
Resposta (200):
```json
[
  {
    "id": 1,
    "username": "admin",
    "email": "admin@empresa.com",
    "first_name": "Administrador",
    "last_name": "Sistema",
    "role": "admin",
    "is_active": true,
    "date_joined": "2025-09-24T11:29:04.960239"
  }
]
```

**GET /api/users/{id}** - Detalhes de utilizador específico
**PUT /api/users/{id}** - Atualizar utilizador
**DELETE /api/users/{id}** - Desativar utilizador

### Gestão de Clientes

**GET /api/clients/** - Lista todos os clientes
Parâmetros opcionais: `search`, `client_type`, `page`, `per_page`

**POST /api/clients/** - Criar novo cliente
```json
{
  "name": "Empresa ABC Lda",
  "email": "contacto@empresaabc.pt",
  "phone": "+351 123 456 789",
  "address": "Rua Principal, 123",
  "city": "Lisboa",
  "postal_code": "1000-001",
  "tax_number": "123456789",
  "client_type": "company",
  "payment_terms": 30,
  "credit_limit": 5000.00,
  "notes": "Cliente preferencial"
}
```

**GET /api/clients/{id}** - Detalhes do cliente
**PUT /api/clients/{id}** - Atualizar cliente
**DELETE /api/clients/{id}** - Eliminar cliente

**GET /api/clients/{id}/services** - Histórico de serviços do cliente
**GET /api/clients/{id}/invoices** - Faturas do cliente

### Gestão de Serviços

**GET /api/services/** - Lista todos os serviços
Parâmetros: `status`, `client_id`, `assigned_to`, `date_from`, `date_to`

**POST /api/services/** - Criar novo serviço
```json
{
  "title": "Instalação de Sistema de Ar Condicionado",
  "description": "Instalação completa de sistema split em escritório",
  "client_id": 1,
  "service_type": "installation",
  "priority": "normal",
  "scheduled_date": "2025-09-25T14:00:00",
  "estimated_duration": 240,
  "location_address": "Escritório principal do cliente",
  "notes": "Acesso pelo elevador de serviço"
}
```

**GET /api/services/{id}** - Detalhes do serviço
**PUT /api/services/{id}** - Atualizar serviço
**DELETE /api/services/{id}** - Cancelar serviço

**POST /api/services/{id}/assign** - Atribuir técnico
```json
{
  "user_id": 2,
  "role": "primary"
}
```

**PUT /api/services/{id}/status** - Atualizar estado
```json
{
  "status": "in_progress",
  "notes": "Iniciada instalação"
}
```

### Gestão de Orçamentos

**GET /api/quotations/** - Lista orçamentos
**POST /api/quotations/** - Criar orçamento
```json
{
  "client_id": 1,
  "title": "Orçamento para Instalação AC",
  "description": "Instalação de sistema de ar condicionado",
  "valid_until": "2025-10-24",
  "items": [
    {
      "description": "Unidade Split 12000 BTU",
      "quantity": 1,
      "unit_price": 450.00,
      "item_type": "material"
    },
    {
      "description": "Instalação e configuração",
      "quantity": 4,
      "unit_price": 25.00,
      "item_type": "labor"
    }
  ]
}
```

**GET /api/quotations/{id}** - Detalhes do orçamento
**PUT /api/quotations/{id}** - Atualizar orçamento
**PUT /api/quotations/{id}/status** - Alterar estado

**POST /api/quotations/{id}/convert** - Converter em ordem de serviço

### Gestão de Faturas

**GET /api/invoices/** - Lista faturas
**POST /api/invoices/** - Criar fatura
```json
{
  "client_id": 1,
  "service_id": 1,
  "due_date": "2025-10-24",
  "items": [
    {
      "description": "Serviço de instalação",
      "quantity": 1,
      "unit_price": 550.00
    }
  ]
}
```

**GET /api/invoices/{id}** - Detalhes da fatura
**PUT /api/invoices/{id}** - Atualizar fatura
**PUT /api/invoices/{id}/payment** - Registar pagamento
```json
{
  "payment_date": "2025-09-24",
  "payment_method": "transfer",
  "notes": "Pagamento por transferência bancária"
}
```

**GET /api/invoices/{id}/pdf** - Gerar PDF da fatura

### Gestão de Despesas

**GET /api/expenses/** - Lista despesas
Parâmetros: `category`, `date_from`, `date_to`, `created_by`

**POST /api/expenses/** - Registar despesa
```json
{
  "category": "fuel",
  "description": "Combustível para viatura de serviço",
  "amount": 45.50,
  "expense_date": "2025-09-24",
  "payment_method": "card",
  "receipt_number": "REC-2025-001"
}
```

**GET /api/expenses/{id}** - Detalhes da despesa
**PUT /api/expenses/{id}** - Atualizar despesa
**DELETE /api/expenses/{id}** - Eliminar despesa

### Relatórios e Estatísticas

**GET /api/reports/dashboard** - Dados para dashboard
Resposta (200):
```json
{
  "services": {
    "total": 15,
    "pending": 3,
    "in_progress": 2,
    "completed": 10
  },
  "clients": {
    "total": 8
  },
  "revenue": {
    "total": 12500.00,
    "monthly": 3200.00
  },
  "recent_services": [...]
}
```

**GET /api/reports/financial** - Relatório financeiro
Parâmetros: `date_from`, `date_to`, `format` (json/pdf)

**GET /api/reports/services** - Relatório de serviços
**GET /api/reports/clients** - Relatório de clientes

### Códigos de Resposta HTTP

O sistema utiliza códigos de resposta HTTP padrão:

- **200 OK** - Operação bem-sucedida
- **201 Created** - Recurso criado com sucesso
- **400 Bad Request** - Dados inválidos ou em falta
- **401 Unauthorized** - Autenticação necessária
- **403 Forbidden** - Permissões insuficientes
- **404 Not Found** - Recurso não encontrado
- **422 Unprocessable Entity** - Dados válidos mas regras de negócio violadas
- **500 Internal Server Error** - Erro interno do servidor

### Tratamento de Erros

Formato padrão de resposta de erro:
```json
{
  "error": "Validation failed",
  "message": "Os dados fornecidos são inválidos",
  "details": {
    "email": ["Este campo é obrigatório"],
    "phone": ["Formato de telefone inválido"]
  }
}
```

---

## Autenticação e Segurança

### Sistema de Autenticação

O sistema implementa autenticação baseada em JSON Web Tokens (JWT), proporcionando uma solução stateless e escalável para gestão de sessões de utilizador.

### Fluxo de Autenticação

**Processo de Login** - O utilizador submete credenciais (email e palavra-passe) através do endpoint `/api/auth/login`. O sistema valida as credenciais contra a base de dados, verificando se a conta está ativa e se a palavra-passe corresponde ao hash armazenado.

**Geração de Token** - Após validação bem-sucedida, o sistema gera um JWT contendo o ID do utilizador, função e timestamp de expiração. O token é assinado com uma chave secreta configurada no servidor.

**Utilização do Token** - O cliente inclui o token no cabeçalho `Authorization: Bearer <token>` em todas as requisições subsequentes. O servidor valida o token em cada requisição, verificando assinatura e expiração.

**Expiração e Renovação** - Tokens têm validade de 24 horas por padrão. Após expiração, o utilizador deve efetuar novo login. Em implementações futuras, pode ser adicionado refresh token para renovação automática.

### Estrutura do JWT

O token JWT contém as seguintes claims:
```json
{
  "sub": "1",              // ID do utilizador
  "iat": 1695123456,       // Timestamp de emissão
  "exp": 1695209856,       // Timestamp de expiração
  "jti": "unique-id",      // ID único do token
  "fresh": false,          // Indica se é um token "fresco"
  "type": "access",        // Tipo de token
  "csrf": "csrf-token"     // Token CSRF para proteção adicional
}
```

### Controlo de Acesso Baseado em Funções (RBAC)

O sistema implementa três níveis de acesso distintos:

**Administrador (admin)** - Acesso completo a todas as funcionalidades, incluindo:
- Gestão de utilizadores (criar, editar, desativar)
- Configurações do sistema
- Relatórios financeiros completos
- Backup e manutenção do sistema
- Auditoria e logs de segurança

**Técnico (technician)** - Acesso focado em operações de campo:
- Visualização e atualização de serviços atribuídos
- Registo de materiais utilizados e tempo despendido
- Comunicação com clientes sobre serviços
- Acesso limitado a dados financeiros

**Financeiro (finance)** - Acesso especializado em gestão financeira:
- Criação e gestão de orçamentos
- Emissão e controlo de faturas
- Gestão de pagamentos e recebimentos
- Relatórios financeiros e de rentabilidade
- Sem acesso a configurações do sistema

### Validação de Permissões

Cada endpoint da API implementa validação de permissões através de decoradores:

```python
@jwt_required()
@require_role(['admin', 'finance'])
def create_invoice():
    # Apenas administradores e financeiros podem criar faturas
    pass

@jwt_required()
@require_role(['admin'])
def manage_users():
    # Apenas administradores podem gerir utilizadores
    pass
```

### Segurança de Palavras-passe

**Hashing Seguro** - Utilização da biblioteca Werkzeug para hashing de palavras-passe com salt automático e algoritmo PBKDF2.

**Política de Palavras-passe** - Implementação de regras mínimas:
- Comprimento mínimo de 8 caracteres
- Combinação de letras maiúsculas e minúsculas
- Pelo menos um número
- Caracteres especiais recomendados

**Proteção contra Ataques** - Implementação de rate limiting para tentativas de login e bloqueio temporário após múltiplas tentativas falhadas.

### Proteção CSRF

**Tokens CSRF** - Geração automática de tokens CSRF incluídos nos JWTs para proteção contra ataques Cross-Site Request Forgery.

**Validação de Origem** - Verificação do cabeçalho `Origin` em requisições sensíveis para garantir que provêm do domínio autorizado.

### Comunicação Segura

**HTTPS Obrigatório** - Toda a comunicação entre cliente e servidor deve ser realizada sobre HTTPS para proteção contra interceptação.

**Headers de Segurança** - Implementação de headers de segurança padrão:
```python
@app.after_request
def add_security_headers(response):
    response.headers['X-Content-Type-Options'] = 'nosniff'
    response.headers['X-Frame-Options'] = 'DENY'
    response.headers['X-XSS-Protection'] = '1; mode=block'
    response.headers['Strict-Transport-Security'] = 'max-age=31536000; includeSubDomains'
    return response
```

### Auditoria e Logging

**Logs de Acesso** - Registo detalhado de todos os acessos ao sistema com timestamp, IP, utilizador e ação realizada.

**Logs de Segurança** - Registo específico de eventos de segurança como tentativas de login falhadas, acessos negados e alterações de permissões.

**Retenção de Logs** - Política de retenção de logs por 12 meses para análise forense e conformidade regulamentar.

### Proteção de Dados Sensíveis

**Encriptação em Repouso** - Dados sensíveis como números de cartão de crédito (se aplicável) são encriptados na base de dados.

**Mascaramento de Dados** - Informações sensíveis são mascaradas nos logs e interfaces de utilizador não autorizados.

**Conformidade RGPD** - Implementação de funcionalidades para cumprimento do Regulamento Geral de Proteção de Dados:
- Direito ao esquecimento (eliminação de dados)
- Portabilidade de dados
- Consentimento explícito para processamento
- Notificação de violações de dados

### Monitorização de Segurança

**Alertas Automáticos** - Sistema de alertas para eventos suspeitos como:
- Múltiplas tentativas de login falhadas
- Acessos de IPs não reconhecidos
- Tentativas de acesso a recursos não autorizados
- Alterações críticas de configuração

**Análise de Comportamento** - Monitorização de padrões de utilização para identificar atividades anómalas.

**Testes de Penetração** - Recomendação de testes de segurança regulares por terceiros especializados.

---

## Instalação e Configuração

### Requisitos do Sistema

**Servidor de Produção**
- Sistema Operativo: Ubuntu 20.04 LTS ou superior / CentOS 8+ / Debian 11+
- CPU: Mínimo 2 cores, recomendado 4 cores
- RAM: Mínimo 4GB, recomendado 8GB
- Armazenamento: Mínimo 50GB SSD
- Rede: Ligação estável à internet com IP estático

**Ambiente de Desenvolvimento**
- Python 3.11 ou superior
- Node.js 18 ou superior
- Git para controlo de versões
- Editor de código (VS Code recomendado)

### Instalação do Backend

**1. Clonagem do Repositório**
```bash
git clone https://github.com/empresa/gestao-servicos.git
cd gestao-servicos/backend
```

**2. Criação do Ambiente Virtual**
```bash
python3 -m venv venv
source venv/bin/activate  # Linux/Mac
# ou
venv\Scripts\activate     # Windows
```

**3. Instalação de Dependências**
```bash
pip install -r requirements.txt
```

**4. Configuração da Base de Dados**
```bash
# Criar base de dados
flask db init
flask db migrate -m "Initial migration"
flask db upgrade

# Criar utilizador administrador
python create_admin.py
```

**5. Configuração de Variáveis de Ambiente**
Criar ficheiro `.env`:
```env
FLASK_APP=app.py
FLASK_ENV=development
SECRET_KEY=sua-chave-secreta-muito-segura
JWT_SECRET_KEY=sua-chave-jwt-muito-segura
DATABASE_URL=sqlite:///app.db
MAIL_SERVER=smtp.gmail.com
MAIL_PORT=587
MAIL_USE_TLS=True
MAIL_USERNAME=seu-email@empresa.com
MAIL_PASSWORD=sua-palavra-passe-email
```

### Instalação do Frontend

**1. Navegação para Diretório Frontend**
```bash
cd ../frontend
```

**2. Instalação de Dependências**
```bash
npm install
# ou
yarn install
```

**3. Configuração de Ambiente**
Criar ficheiro `.env.local`:
```env
VITE_API_BASE_URL=http://localhost:5000/api
VITE_APP_NAME=Sistema de Gestão de Serviços
```

**4. Compilação para Desenvolvimento**
```bash
npm run dev
# ou
yarn dev
```

### Configuração de Produção

**1. Configuração do Servidor Web (Nginx)**
```nginx
server {
    listen 80;
    server_name seu-dominio.com;
    return 301 https://$server_name$request_uri;
}

server {
    listen 443 ssl http2;
    server_name seu-dominio.com;

    ssl_certificate /path/to/certificate.crt;
    ssl_certificate_key /path/to/private.key;

    # Frontend estático
    location / {
        root /var/www/gestao-servicos/frontend/dist;
        try_files $uri $uri/ /index.html;
    }

    # API Backend
    location /api {
        proxy_pass http://127.0.0.1:5000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

**2. Configuração do Gunicorn**
Criar ficheiro `gunicorn.conf.py`:
```python
bind = "127.0.0.1:5000"
workers = 4
worker_class = "sync"
worker_connections = 1000
max_requests = 1000
max_requests_jitter = 100
timeout = 30
keepalive = 2
preload_app = True
```

**3. Serviço Systemd**
Criar `/etc/systemd/system/gestao-servicos.service`:
```ini
[Unit]
Description=Sistema de Gestão de Serviços
After=network.target

[Service]
User=www-data
Group=www-data
WorkingDirectory=/var/www/gestao-servicos/backend
Environment=PATH=/var/www/gestao-servicos/backend/venv/bin
ExecStart=/var/www/gestao-servicos/backend/venv/bin/gunicorn -c gunicorn.conf.py app:app
Restart=always

[Install]
WantedBy=multi-user.target
```

**4. Ativação do Serviço**
```bash
sudo systemctl daemon-reload
sudo systemctl enable gestao-servicos
sudo systemctl start gestao-servicos
```

### Configuração da Base de Dados PostgreSQL

**1. Instalação do PostgreSQL**
```bash
sudo apt update
sudo apt install postgresql postgresql-contrib
```

**2. Criação da Base de Dados**
```bash
sudo -u postgres psql
CREATE DATABASE gestao_servicos;
CREATE USER gestao_user WITH PASSWORD 'palavra_passe_segura';
GRANT ALL PRIVILEGES ON DATABASE gestao_servicos TO gestao_user;
\q
```

**3. Atualização da Configuração**
Atualizar `DATABASE_URL` no ficheiro `.env`:
```env
DATABASE_URL=postgresql://gestao_user:palavra_passe_segura@localhost/gestao_servicos
```

### Backup Automático

**1. Script de Backup**
Criar `/usr/local/bin/backup-gestao-servicos.sh`:
```bash
#!/bin/bash
BACKUP_DIR="/var/backups/gestao-servicos"
DATE=$(date +%Y%m%d_%H%M%S)

# Criar diretório se não existir
mkdir -p $BACKUP_DIR

# Backup da base de dados
pg_dump gestao_servicos > $BACKUP_DIR/db_backup_$DATE.sql

# Backup dos ficheiros
tar -czf $BACKUP_DIR/files_backup_$DATE.tar.gz /var/www/gestao-servicos

# Remover backups antigos (manter últimos 30 dias)
find $BACKUP_DIR -name "*.sql" -mtime +30 -delete
find $BACKUP_DIR -name "*.tar.gz" -mtime +30 -delete
```

**2. Agendamento com Cron**
```bash
# Backup diário às 2:00
0 2 * * * /usr/local/bin/backup-gestao-servicos.sh
```

### Monitorização

**1. Logs da Aplicação**
```bash
# Ver logs em tempo real
sudo journalctl -u gestao-servicos -f

# Ver logs do Nginx
sudo tail -f /var/log/nginx/access.log
sudo tail -f /var/log/nginx/error.log
```

**2. Monitorização de Performance**
Instalação do htop para monitorização de recursos:
```bash
sudo apt install htop
```

**3. Alertas de Sistema**
Configuração de alertas para situações críticas como espaço em disco baixo ou alta utilização de CPU.


---

## Deployment e Produção

### Estratégia de Deployment

O sistema foi concebido para suportar múltiplas estratégias de deployment, desde instalações simples em servidor único até arquiteturas distribuídas com alta disponibilidade.

### Deployment com Docker

**1. Dockerfile para Backend**
```dockerfile
FROM python:3.11-slim

WORKDIR /app

# Instalar dependências do sistema
RUN apt-get update && apt-get install -y \
    gcc \
    libpq-dev \
    && rm -rf /var/lib/apt/lists/*

# Copiar e instalar dependências Python
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copiar código da aplicação
COPY . .

# Criar utilizador não-root
RUN useradd --create-home --shell /bin/bash app \
    && chown -R app:app /app
USER app

# Expor porta
EXPOSE 5000

# Comando de inicialização
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "--workers", "4", "app:app"]
```

**2. Dockerfile para Frontend**
```dockerfile
FROM node:18-alpine AS builder

WORKDIR /app
COPY package*.json ./
RUN npm ci --only=production

COPY . .
RUN npm run build

FROM nginx:alpine
COPY --from=builder /app/dist /usr/share/nginx/html
COPY nginx.conf /etc/nginx/nginx.conf

EXPOSE 80
CMD ["nginx", "-g", "daemon off;"]
```

**3. Docker Compose para Desenvolvimento**
```yaml
version: '3.8'

services:
  db:
    image: postgres:15
    environment:
      POSTGRES_DB: gestao_servicos
      POSTGRES_USER: gestao_user
      POSTGRES_PASSWORD: gestao_pass
    volumes:
      - postgres_data:/var/lib/postgresql/data
    ports:
      - "5432:5432"

  backend:
    build: ./backend
    environment:
      DATABASE_URL: postgresql://gestao_user:gestao_pass@db:5432/gestao_servicos
      FLASK_ENV: development
    volumes:
      - ./backend:/app
    ports:
      - "5000:5000"
    depends_on:
      - db

  frontend:
    build: ./frontend
    ports:
      - "3000:80"
    depends_on:
      - backend

volumes:
  postgres_data:
```

**4. Docker Compose para Produção**
```yaml
version: '3.8'

services:
  db:
    image: postgres:15
    environment:
      POSTGRES_DB: gestao_servicos
      POSTGRES_USER: gestao_user
      POSTGRES_PASSWORD_FILE: /run/secrets/db_password
    secrets:
      - db_password
    volumes:
      - postgres_data:/var/lib/postgresql/data
    restart: unless-stopped

  backend:
    image: gestao-servicos-backend:latest
    environment:
      DATABASE_URL: postgresql://gestao_user:gestao_pass@db:5432/gestao_servicos
      FLASK_ENV: production
    secrets:
      - jwt_secret
      - app_secret
    restart: unless-stopped
    depends_on:
      - db

  frontend:
    image: gestao-servicos-frontend:latest
    ports:
      - "80:80"
      - "443:443"
    volumes:
      - ./ssl:/etc/nginx/ssl
    restart: unless-stopped
    depends_on:
      - backend

secrets:
  db_password:
    file: ./secrets/db_password.txt
  jwt_secret:
    file: ./secrets/jwt_secret.txt
  app_secret:
    file: ./secrets/app_secret.txt

volumes:
  postgres_data:
```

### Deployment em Cloud

**1. AWS Deployment**
Configuração para deployment na Amazon Web Services:

```yaml
# docker-compose.aws.yml
version: '3.8'

services:
  backend:
    image: 123456789012.dkr.ecr.eu-west-1.amazonaws.com/gestao-servicos-backend:latest
    environment:
      DATABASE_URL: ${RDS_DATABASE_URL}
      REDIS_URL: ${ELASTICACHE_URL}
    logging:
      driver: awslogs
      options:
        awslogs-group: gestao-servicos
        awslogs-region: eu-west-1

  frontend:
    image: 123456789012.dkr.ecr.eu-west-1.amazonaws.com/gestao-servicos-frontend:latest
    ports:
      - "80:80"
      - "443:443"
```

**2. Configuração de Load Balancer**
```nginx
upstream backend {
    server backend1:5000;
    server backend2:5000;
    server backend3:5000;
}

server {
    listen 80;
    location /api {
        proxy_pass http://backend;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

### CI/CD Pipeline

**1. GitHub Actions Workflow**
```yaml
name: Deploy to Production

on:
  push:
    branches: [main]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      
      - name: Setup Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.11'
      
      - name: Install dependencies
        run: |
          pip install -r backend/requirements.txt
          pip install pytest
      
      - name: Run tests
        run: pytest backend/tests/

  build-and-deploy:
    needs: test
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      
      - name: Build Docker images
        run: |
          docker build -t gestao-backend ./backend
          docker build -t gestao-frontend ./frontend
      
      - name: Deploy to production
        run: |
          docker-compose -f docker-compose.prod.yml up -d
```

**2. Deployment Script**
```bash
#!/bin/bash
# deploy.sh

set -e

echo "Iniciando deployment..."

# Backup da base de dados
echo "Criando backup da base de dados..."
docker exec gestao-db pg_dump -U gestao_user gestao_servicos > backup_$(date +%Y%m%d_%H%M%S).sql

# Pull das novas imagens
echo "Atualizando imagens Docker..."
docker-compose pull

# Deployment com zero downtime
echo "Realizando deployment..."
docker-compose up -d --no-deps backend
sleep 10
docker-compose up -d --no-deps frontend

# Verificação de saúde
echo "Verificando saúde da aplicação..."
curl -f http://localhost/api/health || exit 1

echo "Deployment concluído com sucesso!"
```

### Configuração de SSL/TLS

**1. Certificados Let's Encrypt**
```bash
# Instalação do Certbot
sudo apt install certbot python3-certbot-nginx

# Obtenção de certificado
sudo certbot --nginx -d seu-dominio.com

# Renovação automática
echo "0 12 * * * /usr/bin/certbot renew --quiet" | sudo crontab -
```

**2. Configuração Nginx com SSL**
```nginx
server {
    listen 443 ssl http2;
    server_name seu-dominio.com;

    ssl_certificate /etc/letsencrypt/live/seu-dominio.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/seu-dominio.com/privkey.pem;
    
    ssl_protocols TLSv1.2 TLSv1.3;
    ssl_ciphers ECDHE-RSA-AES256-GCM-SHA512:DHE-RSA-AES256-GCM-SHA512;
    ssl_prefer_server_ciphers off;
    
    add_header Strict-Transport-Security "max-age=63072000" always;
    add_header X-Frame-Options DENY;
    add_header X-Content-Type-Options nosniff;
}
```

### Escalabilidade

**1. Escalabilidade Horizontal**
Configuração para múltiplas instâncias:

```yaml
# docker-compose.scale.yml
version: '3.8'

services:
  backend:
    image: gestao-servicos-backend:latest
    deploy:
      replicas: 3
    environment:
      DATABASE_URL: ${DATABASE_URL}
      REDIS_URL: ${REDIS_URL}

  nginx:
    image: nginx:alpine
    ports:
      - "80:80"
      - "443:443"
    volumes:
      - ./nginx.conf:/etc/nginx/nginx.conf
    depends_on:
      - backend
```

**2. Cache com Redis**
```python
# Configuração de cache
import redis
from flask import Flask

app = Flask(__name__)
cache = redis.Redis(host='redis', port=6379, db=0)

@app.route('/api/clients/')
def get_clients():
    # Verificar cache primeiro
    cached_data = cache.get('clients_list')
    if cached_data:
        return json.loads(cached_data)
    
    # Se não estiver em cache, buscar da base de dados
    clients = Client.query.all()
    data = [client.to_dict() for client in clients]
    
    # Armazenar em cache por 5 minutos
    cache.setex('clients_list', 300, json.dumps(data))
    
    return data
```

### Monitorização de Produção

**1. Health Checks**
```python
@app.route('/api/health')
def health_check():
    try:
        # Verificar ligação à base de dados
        db.session.execute('SELECT 1')
        
        # Verificar outros serviços críticos
        # ...
        
        return {'status': 'healthy', 'timestamp': datetime.utcnow()}
    except Exception as e:
        return {'status': 'unhealthy', 'error': str(e)}, 500
```

**2. Métricas com Prometheus**
```python
from prometheus_client import Counter, Histogram, generate_latest

REQUEST_COUNT = Counter('http_requests_total', 'Total HTTP requests', ['method', 'endpoint'])
REQUEST_LATENCY = Histogram('http_request_duration_seconds', 'HTTP request latency')

@app.before_request
def before_request():
    request.start_time = time.time()

@app.after_request
def after_request(response):
    REQUEST_COUNT.labels(method=request.method, endpoint=request.endpoint).inc()
    REQUEST_LATENCY.observe(time.time() - request.start_time)
    return response

@app.route('/metrics')
def metrics():
    return generate_latest()
```

---

## Manutenção e Monitorização

### Procedimentos de Manutenção

A manutenção adequada do Sistema de Gestão de Serviços é essencial para garantir performance otimizada, segurança e disponibilidade contínua do serviço.

### Manutenção Preventiva

**Atualizações de Segurança**
Implementação de um cronograma regular de atualizações:

```bash
#!/bin/bash
# update-system.sh

# Atualizar sistema operativo
sudo apt update && sudo apt upgrade -y

# Atualizar dependências Python
source venv/bin/activate
pip list --outdated
pip install --upgrade pip
pip-review --auto

# Atualizar dependências Node.js
npm audit
npm update

# Reiniciar serviços se necessário
sudo systemctl restart gestao-servicos
```

**Limpeza de Base de Dados**
Script para limpeza periódica de dados obsoletos:

```python
# cleanup_database.py
from datetime import datetime, timedelta
from app import db
from models import Service, Invoice, Expense

def cleanup_old_data():
    # Remover logs antigos (mais de 1 ano)
    cutoff_date = datetime.utcnow() - timedelta(days=365)
    
    # Arquivar serviços antigos concluídos
    old_services = Service.query.filter(
        Service.status == 'completed',
        Service.completed_date < cutoff_date
    ).all()
    
    for service in old_services:
        # Mover para tabela de arquivo
        archive_service(service)
    
    # Compactar base de dados
    db.session.execute('VACUUM')
    db.session.commit()

if __name__ == '__main__':
    cleanup_old_data()
```

**Otimização de Performance**
Análise e otimização regular da base de dados:

```sql
-- Análise de queries lentas
SELECT query, mean_time, calls, total_time
FROM pg_stat_statements
ORDER BY mean_time DESC
LIMIT 10;

-- Reindexação de tabelas críticas
REINDEX TABLE services;
REINDEX TABLE invoices;
REINDEX TABLE clients;

-- Análise de estatísticas
ANALYZE;
```

### Monitorização em Tempo Real

**Dashboard de Monitorização**
Implementação de dashboard para acompanhamento de métricas críticas:

```python
# monitoring.py
import psutil
import time
from flask import jsonify

@app.route('/api/monitoring/system')
def system_metrics():
    return jsonify({
        'cpu_percent': psutil.cpu_percent(interval=1),
        'memory_percent': psutil.virtual_memory().percent,
        'disk_usage': psutil.disk_usage('/').percent,
        'active_connections': get_active_connections(),
        'response_time': measure_response_time(),
        'timestamp': datetime.utcnow()
    })

def get_active_connections():
    # Contar ligações ativas à base de dados
    result = db.session.execute(
        "SELECT count(*) FROM pg_stat_activity WHERE state = 'active'"
    )
    return result.scalar()

def measure_response_time():
    # Medir tempo de resposta da base de dados
    start_time = time.time()
    db.session.execute('SELECT 1')
    return time.time() - start_time
```

**Alertas Automáticos**
Sistema de alertas para situações críticas:

```python
# alerts.py
import smtplib
from email.mime.text import MIMEText

class AlertManager:
    def __init__(self):
        self.thresholds = {
            'cpu_percent': 80,
            'memory_percent': 85,
            'disk_usage': 90,
            'response_time': 2.0
        }
    
    def check_system_health(self):
        metrics = get_system_metrics()
        
        for metric, value in metrics.items():
            if metric in self.thresholds and value > self.thresholds[metric]:
                self.send_alert(metric, value)
    
    def send_alert(self, metric, value):
        message = f"ALERTA: {metric} atingiu {value}% (limite: {self.thresholds[metric]}%)"
        
        msg = MIMEText(message)
        msg['Subject'] = 'Alerta Sistema Gestão Serviços'
        msg['From'] = 'sistema@empresa.com'
        msg['To'] = 'admin@empresa.com'
        
        # Enviar email
        smtp_server = smtplib.SMTP('localhost')
        smtp_server.send_message(msg)
        smtp_server.quit()
```

### Backup e Recuperação

**Estratégia de Backup Completa**
Implementação de múltiplas camadas de backup:

```bash
#!/bin/bash
# comprehensive-backup.sh

BACKUP_DIR="/var/backups/gestao-servicos"
DATE=$(date +%Y%m%d_%H%M%S)
RETENTION_DAYS=30

# Criar estrutura de diretórios
mkdir -p $BACKUP_DIR/{daily,weekly,monthly}

# Backup da base de dados
echo "Iniciando backup da base de dados..."
pg_dump -h localhost -U gestao_user -d gestao_servicos \
    --verbose --clean --no-owner --no-privileges \
    > $BACKUP_DIR/daily/db_backup_$DATE.sql

# Comprimir backup da base de dados
gzip $BACKUP_DIR/daily/db_backup_$DATE.sql

# Backup dos ficheiros da aplicação
echo "Iniciando backup dos ficheiros..."
tar -czf $BACKUP_DIR/daily/app_backup_$DATE.tar.gz \
    /var/www/gestao-servicos \
    --exclude='*.log' \
    --exclude='__pycache__' \
    --exclude='node_modules'

# Backup de configurações do sistema
tar -czf $BACKUP_DIR/daily/config_backup_$DATE.tar.gz \
    /etc/nginx \
    /etc/systemd/system/gestao-servicos.service

# Verificar integridade dos backups
echo "Verificando integridade dos backups..."
gunzip -t $BACKUP_DIR/daily/db_backup_$DATE.sql.gz
tar -tzf $BACKUP_DIR/daily/app_backup_$DATE.tar.gz > /dev/null

# Limpeza de backups antigos
find $BACKUP_DIR/daily -name "*.gz" -mtime +$RETENTION_DAYS -delete

# Backup semanal (aos domingos)
if [ $(date +%u) -eq 7 ]; then
    cp $BACKUP_DIR/daily/db_backup_$DATE.sql.gz $BACKUP_DIR/weekly/
    cp $BACKUP_DIR/daily/app_backup_$DATE.tar.gz $BACKUP_DIR/weekly/
fi

# Backup mensal (dia 1 de cada mês)
if [ $(date +%d) -eq 01 ]; then
    cp $BACKUP_DIR/daily/db_backup_$DATE.sql.gz $BACKUP_DIR/monthly/
    cp $BACKUP_DIR/daily/app_backup_$DATE.tar.gz $BACKUP_DIR/monthly/
fi

echo "Backup concluído com sucesso!"
```

**Procedimento de Recuperação**
Documentação detalhada para recuperação de dados:

```bash
#!/bin/bash
# restore-backup.sh

BACKUP_FILE=$1
RESTORE_DATE=$(date +%Y%m%d_%H%M%S)

if [ -z "$BACKUP_FILE" ]; then
    echo "Uso: $0 <ficheiro_backup>"
    exit 1
fi

echo "Iniciando recuperação a partir de $BACKUP_FILE..."

# Parar serviços
sudo systemctl stop gestao-servicos
sudo systemctl stop nginx

# Criar backup de segurança antes da recuperação
echo "Criando backup de segurança..."
pg_dump gestao_servicos > /tmp/pre_restore_backup_$RESTORE_DATE.sql

# Restaurar base de dados
echo "Restaurando base de dados..."
dropdb gestao_servicos
createdb gestao_servicos
gunzip -c $BACKUP_FILE | psql gestao_servicos

# Verificar integridade da base de dados restaurada
echo "Verificando integridade..."
psql gestao_servicos -c "SELECT count(*) FROM users;"
psql gestao_servicos -c "SELECT count(*) FROM clients;"
psql gestao_servicos -c "SELECT count(*) FROM services;"

# Reiniciar serviços
sudo systemctl start gestao-servicos
sudo systemctl start nginx

echo "Recuperação concluída!"
```

### Logs e Auditoria

**Configuração de Logging Avançado**
Sistema de logs estruturado para facilitar análise:

```python
# logging_config.py
import logging
import json
from datetime import datetime

class JSONFormatter(logging.Formatter):
    def format(self, record):
        log_entry = {
            'timestamp': datetime.utcnow().isoformat(),
            'level': record.levelname,
            'message': record.getMessage(),
            'module': record.module,
            'function': record.funcName,
            'line': record.lineno
        }
        
        # Adicionar informações de contexto se disponíveis
        if hasattr(record, 'user_id'):
            log_entry['user_id'] = record.user_id
        if hasattr(record, 'ip_address'):
            log_entry['ip_address'] = record.ip_address
        if hasattr(record, 'action'):
            log_entry['action'] = record.action
            
        return json.dumps(log_entry)

# Configurar logger
logger = logging.getLogger('gestao_servicos')
handler = logging.FileHandler('/var/log/gestao-servicos/app.log')
handler.setFormatter(JSONFormatter())
logger.addHandler(handler)
logger.setLevel(logging.INFO)
```

**Análise de Logs**
Scripts para análise automática de logs:

```bash
#!/bin/bash
# analyze-logs.sh

LOG_FILE="/var/log/gestao-servicos/app.log"
REPORT_FILE="/tmp/log_analysis_$(date +%Y%m%d).txt"

echo "Relatório de Análise de Logs - $(date)" > $REPORT_FILE
echo "================================================" >> $REPORT_FILE

# Contar tipos de eventos
echo "Distribuição de Eventos:" >> $REPORT_FILE
grep -o '"level":"[^"]*"' $LOG_FILE | sort | uniq -c >> $REPORT_FILE

# Identificar utilizadores mais ativos
echo -e "\nUtilizadores Mais Ativos:" >> $REPORT_FILE
grep -o '"user_id":[0-9]*' $LOG_FILE | sort | uniq -c | sort -nr | head -10 >> $REPORT_FILE

# Identificar IPs suspeitos
echo -e "\nTentativas de Login Falhadas por IP:" >> $REPORT_FILE
grep "login_failed" $LOG_FILE | grep -o '"ip_address":"[^"]*"' | sort | uniq -c | sort -nr >> $REPORT_FILE

# Verificar erros críticos
echo -e "\nErros Críticos:" >> $REPORT_FILE
grep '"level":"ERROR"' $LOG_FILE | tail -20 >> $REPORT_FILE

echo "Análise concluída. Relatório disponível em $REPORT_FILE"
```

### Performance Tuning

**Otimização de Base de Dados**
Configurações específicas para PostgreSQL:

```sql
-- postgresql.conf optimizations
shared_buffers = 256MB
effective_cache_size = 1GB
maintenance_work_mem = 64MB
checkpoint_completion_target = 0.9
wal_buffers = 16MB
default_statistics_target = 100
random_page_cost = 1.1
effective_io_concurrency = 200
```

**Otimização de Aplicação**
Configurações de performance para Flask:

```python
# performance_config.py
from flask_caching import Cache

# Configurar cache
cache = Cache(app, config={
    'CACHE_TYPE': 'redis',
    'CACHE_REDIS_URL': 'redis://localhost:6379/0',
    'CACHE_DEFAULT_TIMEOUT': 300
})

# Cache para consultas frequentes
@cache.memoize(timeout=300)
def get_dashboard_stats():
    # Consultas pesadas para dashboard
    pass

# Paginação para listas grandes
@app.route('/api/services/')
def get_services():
    page = request.args.get('page', 1, type=int)
    per_page = min(request.args.get('per_page', 20, type=int), 100)
    
    services = Service.query.paginate(
        page=page, per_page=per_page, error_out=False
    )
    
    return {
        'items': [s.to_dict() for s in services.items],
        'total': services.total,
        'pages': services.pages,
        'current_page': page
    }
```

### Documentação de Incidentes

**Template de Relatório de Incidente**
```markdown
# Relatório de Incidente - [ID]

## Resumo
- **Data/Hora:** [timestamp]
- **Duração:** [duração do incidente]
- **Severidade:** [Crítica/Alta/Média/Baixa]
- **Serviços Afetados:** [lista de serviços]

## Descrição do Problema
[Descrição detalhada do que aconteceu]

## Impacto
- **Utilizadores Afetados:** [número/percentagem]
- **Funcionalidades Indisponíveis:** [lista]
- **Perda de Dados:** [sim/não - detalhes]

## Cronologia
- **[HH:MM]** - Primeiro alerta recebido
- **[HH:MM]** - Investigação iniciada
- **[HH:MM]** - Causa identificada
- **[HH:MM]** - Correção implementada
- **[HH:MM]** - Serviço restaurado

## Causa Raiz
[Análise detalhada da causa do problema]

## Ações Corretivas
1. [Ação imediata tomada]
2. [Correção permanente implementada]

## Ações Preventivas
1. [Medidas para prevenir recorrência]
2. [Melhorias de monitorização]

## Lições Aprendidas
[Conhecimentos adquiridos e melhorias identificadas]
```

Esta documentação técnica fornece uma base sólida para a manutenção, monitorização e evolução contínua do Sistema de Gestão de Serviços, garantindo que a aplicação permaneça robusta, segura e performante ao longo do tempo.

---

**Documento gerado por:** Manus AI  
**Data de criação:** 24 de Setembro de 2025  
**Versão:** 1.0  
**Próxima revisão:** 24 de Dezembro de 2025

