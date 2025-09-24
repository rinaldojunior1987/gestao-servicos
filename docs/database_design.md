# Design da Base de Dados e Estrutura Backend

## 1. Introdução

Esta fase do projeto foca no design detalhado da base de dados e na estrutura do backend para a aplicação de gestão de serviços. Com base na análise arquitetural realizada na fase anterior, iremos agora detalhar o esquema da base de dados, definir os modelos de dados no backend e configurar o ambiente de desenvolvimento.

## 2. Esquema Detalhado da Base de Dados

O esquema da base de dados foi projetado seguindo os princípios de normalização para garantir a integridade dos dados, minimizar a redundância e facilitar a manutenção. Utilizaremos PostgreSQL como sistema de gestão de base de dados relacional.

### 2.1. Tabela: users

Esta tabela armazena informações sobre todos os utilizadores do sistema, incluindo administradores, técnicos e pessoal financeiro.

| Campo | Tipo | Restrições | Descrição |
|-------|------|------------|-----------|
| id | SERIAL | PRIMARY KEY | Identificador único do utilizador |
| username | VARCHAR(150) | UNIQUE, NOT NULL | Nome de utilizador único |
| email | VARCHAR(254) | UNIQUE, NOT NULL | Endereço de e-mail único |
| password_hash | VARCHAR(128) | NOT NULL | Hash da palavra-passe |
| role | VARCHAR(20) | NOT NULL | Função do utilizador ('admin', 'technician', 'finance') |
| first_name | VARCHAR(30) | NOT NULL | Primeiro nome |
| last_name | VARCHAR(150) | NOT NULL | Apelido |
| is_active | BOOLEAN | DEFAULT TRUE | Indica se o utilizador está ativo |
| date_joined | TIMESTAMP | DEFAULT NOW() | Data de registo no sistema |
| created_at | TIMESTAMP | DEFAULT NOW() | Data de criação do registo |
| updated_at | TIMESTAMP | DEFAULT NOW() | Data da última atualização |

### 2.2. Tabela: clients

Esta tabela contém informações sobre os clientes da empresa.

| Campo | Tipo | Restrições | Descrição |
|-------|------|------------|-----------|
| id | SERIAL | PRIMARY KEY | Identificador único do cliente |
| name | VARCHAR(200) | NOT NULL | Nome ou razão social do cliente |
| contact_person | VARCHAR(100) | | Pessoa de contacto |
| email | VARCHAR(254) | | Endereço de e-mail |
| phone | VARCHAR(20) | | Número de telefone |
| address | TEXT | | Morada completa |
| nif | VARCHAR(20) | UNIQUE | Número de Identificação Fiscal |
| created_at | TIMESTAMP | DEFAULT NOW() | Data de criação do registo |
| updated_at | TIMESTAMP | DEFAULT NOW() | Data da última atualização |

### 2.3. Tabela: services

Esta tabela armazena informações sobre os serviços agendados ou realizados.

| Campo | Tipo | Restrições | Descrição |
|-------|------|------------|-----------|
| id | SERIAL | PRIMARY KEY | Identificador único do serviço |
| client_id | INTEGER | FOREIGN KEY (clients.id), NOT NULL | Referência ao cliente |
| title | VARCHAR(200) | NOT NULL | Título do serviço |
| description | TEXT | | Descrição detalhada do serviço |
| service_type | VARCHAR(50) | NOT NULL | Tipo de serviço ('installation', 'maintenance', 'repair') |
| scheduled_start_time | TIMESTAMP | | Data e hora agendadas para início |
| scheduled_end_time | TIMESTAMP | | Data e hora agendadas para fim |
| actual_start_time | TIMESTAMP | | Data e hora reais de início |
| actual_end_time | TIMESTAMP | | Data e hora reais de fim |
| status | VARCHAR(20) | DEFAULT 'pending' | Estado do serviço ('pending', 'in_progress', 'completed', 'cancelled') |
| notes | TEXT | | Notas adicionais sobre o serviço |
| created_at | TIMESTAMP | DEFAULT NOW() | Data de criação do registo |
| updated_at | TIMESTAMP | DEFAULT NOW() | Data da última atualização |

### 2.4. Tabela: service_assignments

Esta tabela liga técnicos aos serviços, permitindo que múltiplos técnicos sejam atribuídos ao mesmo serviço.

| Campo | Tipo | Restrições | Descrição |
|-------|------|------------|-----------|
| id | SERIAL | PRIMARY KEY | Identificador único da atribuição |
| service_id | INTEGER | FOREIGN KEY (services.id), NOT NULL | Referência ao serviço |
| technician_id | INTEGER | FOREIGN KEY (users.id), NOT NULL | Referência ao técnico |
| assigned_at | TIMESTAMP | DEFAULT NOW() | Data e hora da atribuição |
| completed_at | TIMESTAMP | | Data e hora de conclusão pelo técnico |
| hours_worked | DECIMAL(5,2) | | Número de horas trabalhadas |
| notes | TEXT | | Notas do técnico sobre o trabalho realizado |

### 2.5. Tabela: quotations

Esta tabela armazena os orçamentos criados para os clientes.

| Campo | Tipo | Restrições | Descrição |
|-------|------|------------|-----------|
| id | SERIAL | PRIMARY KEY | Identificador único do orçamento |
| client_id | INTEGER | FOREIGN KEY (clients.id), NOT NULL | Referência ao cliente |
| quotation_number | VARCHAR(50) | UNIQUE, NOT NULL | Número único do orçamento |
| issue_date | DATE | NOT NULL | Data de emissão |
| due_date | DATE | | Data de validade |
| total_amount | DECIMAL(10,2) | NOT NULL | Valor total do orçamento |
| status | VARCHAR(20) | DEFAULT 'draft' | Estado ('draft', 'sent', 'approved', 'rejected') |
| service_id | INTEGER | FOREIGN KEY (services.id) | Referência opcional ao serviço |
| notes | TEXT | | Notas adicionais |
| created_at | TIMESTAMP | DEFAULT NOW() | Data de criação do registo |
| updated_at | TIMESTAMP | DEFAULT NOW() | Data da última atualização |

### 2.6. Tabela: quotation_items

Esta tabela contém os itens individuais de cada orçamento.

| Campo | Tipo | Restrições | Descrição |
|-------|------|------------|-----------|
| id | SERIAL | PRIMARY KEY | Identificador único do item |
| quotation_id | INTEGER | FOREIGN KEY (quotations.id), NOT NULL | Referência ao orçamento |
| description | VARCHAR(500) | NOT NULL | Descrição do item |
| quantity | DECIMAL(8,2) | NOT NULL | Quantidade |
| unit_price | DECIMAL(8,2) | NOT NULL | Preço unitário |
| total_price | DECIMAL(10,2) | NOT NULL | Preço total (quantity * unit_price) |
| order_index | INTEGER | DEFAULT 0 | Ordem de apresentação do item |

### 2.7. Tabela: invoices

Esta tabela armazena as faturas emitidas aos clientes.

| Campo | Tipo | Restrições | Descrição |
|-------|------|------------|-----------|
| id | SERIAL | PRIMARY KEY | Identificador único da fatura |
| client_id | INTEGER | FOREIGN KEY (clients.id), NOT NULL | Referência ao cliente |
| quotation_id | INTEGER | FOREIGN KEY (quotations.id) | Referência opcional ao orçamento |
| invoice_number | VARCHAR(50) | UNIQUE, NOT NULL | Número único da fatura |
| issue_date | DATE | NOT NULL | Data de emissão |
| due_date | DATE | NOT NULL | Data de vencimento |
| total_amount | DECIMAL(10,2) | NOT NULL | Valor total da fatura |
| status | VARCHAR(20) | DEFAULT 'pending' | Estado ('pending', 'paid', 'overdue') |
| payment_date | DATE | | Data de pagamento |
| notes | TEXT | | Notas adicionais |
| created_at | TIMESTAMP | DEFAULT NOW() | Data de criação do registo |
| updated_at | TIMESTAMP | DEFAULT NOW() | Data da última atualização |

### 2.8. Tabela: invoice_items

Esta tabela contém os itens individuais de cada fatura.

| Campo | Tipo | Restrições | Descrição |
|-------|------|------------|-----------|
| id | SERIAL | PRIMARY KEY | Identificador único do item |
| invoice_id | INTEGER | FOREIGN KEY (invoices.id), NOT NULL | Referência à fatura |
| description | VARCHAR(500) | NOT NULL | Descrição do item |
| quantity | DECIMAL(8,2) | NOT NULL | Quantidade |
| unit_price | DECIMAL(8,2) | NOT NULL | Preço unitário |
| total_price | DECIMAL(10,2) | NOT NULL | Preço total |
| order_index | INTEGER | DEFAULT 0 | Ordem de apresentação do item |

### 2.9. Tabela: expenses

Esta tabela regista as despesas da empresa.

| Campo | Tipo | Restrições | Descrição |
|-------|------|------------|-----------|
| id | SERIAL | PRIMARY KEY | Identificador único da despesa |
| description | VARCHAR(500) | NOT NULL | Descrição da despesa |
| amount | DECIMAL(10,2) | NOT NULL | Valor da despesa |
| expense_date | DATE | NOT NULL | Data da despesa |
| category | VARCHAR(50) | NOT NULL | Categoria ('fuel', 'materials', 'salaries', 'equipment', 'other') |
| user_id | INTEGER | FOREIGN KEY (users.id), NOT NULL | Utilizador que registou a despesa |
| receipt_file | VARCHAR(255) | | Caminho para o ficheiro do recibo |
| notes | TEXT | | Notas adicionais |
| created_at | TIMESTAMP | DEFAULT NOW() | Data de criação do registo |
| updated_at | TIMESTAMP | DEFAULT NOW() | Data da última atualização |

### 2.10. Tabela: notifications

Esta tabela armazena as notificações enviadas aos utilizadores.

| Campo | Tipo | Restrições | Descrição |
|-------|------|------------|-----------|
| id | SERIAL | PRIMARY KEY | Identificador único da notificação |
| user_id | INTEGER | FOREIGN KEY (users.id), NOT NULL | Destinatário da notificação |
| title | VARCHAR(200) | NOT NULL | Título da notificação |
| message | TEXT | NOT NULL | Conteúdo da notificação |
| notification_type | VARCHAR(50) | NOT NULL | Tipo ('service_reminder', 'payment_due', 'system_alert') |
| is_read | BOOLEAN | DEFAULT FALSE | Indica se foi lida |
| sent_at | TIMESTAMP | DEFAULT NOW() | Data e hora de envio |
| read_at | TIMESTAMP | | Data e hora de leitura |

## 3. Índices e Otimizações

Para garantir a performance da aplicação, serão criados índices estratégicos nas colunas mais utilizadas em consultas e junções.

### 3.1. Índices Principais

```sql
-- Índices para melhorar performance de consultas
CREATE INDEX idx_services_client_id ON services(client_id);
CREATE INDEX idx_services_status ON services(status);
CREATE INDEX idx_services_scheduled_start ON services(scheduled_start_time);
CREATE INDEX idx_service_assignments_service_id ON service_assignments(service_id);
CREATE INDEX idx_service_assignments_technician_id ON service_assignments(technician_id);
CREATE INDEX idx_quotations_client_id ON quotations(client_id);
CREATE INDEX idx_quotations_status ON quotations(status);
CREATE INDEX idx_invoices_client_id ON invoices(client_id);
CREATE INDEX idx_invoices_status ON invoices(status);
CREATE INDEX idx_invoices_due_date ON invoices(due_date);
CREATE INDEX idx_expenses_user_id ON expenses(user_id);
CREATE INDEX idx_expenses_category ON expenses(category);
CREATE INDEX idx_expenses_date ON expenses(expense_date);
CREATE INDEX idx_notifications_user_id ON notifications(user_id);
CREATE INDEX idx_notifications_is_read ON notifications(is_read);
```

### 3.2. Triggers para Atualização Automática

Serão implementados triggers para atualizar automaticamente os campos `updated_at` sempre que um registo for modificado.

```sql
-- Função para atualizar updated_at
CREATE OR REPLACE FUNCTION update_updated_at_column()
RETURNS TRIGGER AS $$
BEGIN
    NEW.updated_at = NOW();
    RETURN NEW;
END;
$$ language 'plpgsql';

-- Triggers para cada tabela relevante
CREATE TRIGGER update_users_updated_at BEFORE UPDATE ON users FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();
CREATE TRIGGER update_clients_updated_at BEFORE UPDATE ON clients FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();
CREATE TRIGGER update_services_updated_at BEFORE UPDATE ON services FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();
-- (continuar para outras tabelas conforme necessário)
```

## 4. Estrutura do Backend

O backend será desenvolvido utilizando Python com o framework Flask, seguindo uma arquitetura modular e escalável. A estrutura será organizada de forma a facilitar a manutenção e a extensão futura da aplicação.

### 4.1. Estrutura de Diretórios

```
service_management_backend/
├── app/
│   ├── __init__.py
│   ├── models/
│   │   ├── __init__.py
│   │   ├── user.py
│   │   ├── client.py
│   │   ├── service.py
│   │   ├── quotation.py
│   │   ├── invoice.py
│   │   ├── expense.py
│   │   └── notification.py
│   ├── api/
│   │   ├── __init__.py
│   │   ├── auth.py
│   │   ├── users.py
│   │   ├── clients.py
│   │   ├── services.py
│   │   ├── quotations.py
│   │   ├── invoices.py
│   │   ├── expenses.py
│   │   └── reports.py
│   ├── utils/
│   │   ├── __init__.py
│   │   ├── auth_utils.py
│   │   ├── email_utils.py
│   │   ├── pdf_utils.py
│   │   └── validators.py
│   └── config.py
├── migrations/
├── tests/
├── requirements.txt
├── run.py
└── README.md
```

### 4.2. Configuração do Ambiente

O ficheiro `config.py` conterá todas as configurações necessárias para diferentes ambientes (desenvolvimento, teste, produção).

```python
import os
from datetime import timedelta

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key-change-in-production'
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or 'postgresql://user:password@localhost/service_management'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    JWT_SECRET_KEY = os.environ.get('JWT_SECRET_KEY') or 'jwt-secret-change-in-production'
    JWT_ACCESS_TOKEN_EXPIRES = timedelta(hours=24)
    
    # Email configuration
    MAIL_SERVER = os.environ.get('MAIL_SERVER')
    MAIL_PORT = int(os.environ.get('MAIL_PORT') or 587)
    MAIL_USE_TLS = os.environ.get('MAIL_USE_TLS', 'true').lower() in ['true', 'on', '1']
    MAIL_USERNAME = os.environ.get('MAIL_USERNAME')
    MAIL_PASSWORD = os.environ.get('MAIL_PASSWORD')
    
    # File upload configuration
    UPLOAD_FOLDER = os.environ.get('UPLOAD_FOLDER') or 'uploads'
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB max file size

class DevelopmentConfig(Config):
    DEBUG = True

class ProductionConfig(Config):
    DEBUG = False

class TestingConfig(Config):
    TESTING = True
    SQLALCHEMY_DATABASE_URI = 'sqlite:///:memory:'

config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'testing': TestingConfig,
    'default': DevelopmentConfig
}
```

### 4.3. Modelos de Dados (SQLAlchemy)

Os modelos de dados serão implementados utilizando SQLAlchemy ORM, proporcionando uma interface Python para interagir com a base de dados PostgreSQL.

#### 4.3.1. Modelo User (app/models/user.py)

```python
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime

db = SQLAlchemy()

class User(db.Model):
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(150), unique=True, nullable=False)
    email = db.Column(db.String(254), unique=True, nullable=False)
    password_hash = db.Column(db.String(128), nullable=False)
    role = db.Column(db.String(20), nullable=False)
    first_name = db.Column(db.String(30), nullable=False)
    last_name = db.Column(db.String(150), nullable=False)
    is_active = db.Column(db.Boolean, default=True)
    date_joined = db.Column(db.DateTime, default=datetime.utcnow)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relacionamentos
    service_assignments = db.relationship('ServiceAssignment', backref='technician', lazy=True)
    expenses = db.relationship('Expense', backref='user', lazy=True)
    notifications = db.relationship('Notification', backref='user', lazy=True)
    
    def set_password(self, password):
        self.password_hash = generate_password_hash(password)
    
    def check_password(self, password):
        return check_password_hash(self.password_hash, password)
    
    def to_dict(self):
        return {
            'id': self.id,
            'username': self.username,
            'email': self.email,
            'role': self.role,
            'first_name': self.first_name,
            'last_name': self.last_name,
            'is_active': self.is_active,
            'date_joined': self.date_joined.isoformat() if self.date_joined else None
        }
```

#### 4.3.2. Modelo Client (app/models/client.py)

```python
from app.models.user import db
from datetime import datetime

class Client(db.Model):
    __tablename__ = 'clients'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False)
    contact_person = db.Column(db.String(100))
    email = db.Column(db.String(254))
    phone = db.Column(db.String(20))
    address = db.Column(db.Text)
    nif = db.Column(db.String(20), unique=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relacionamentos
    services = db.relationship('Service', backref='client', lazy=True)
    quotations = db.relationship('Quotation', backref='client', lazy=True)
    invoices = db.relationship('Invoice', backref='client', lazy=True)
    
    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'contact_person': self.contact_person,
            'email': self.email,
            'phone': self.phone,
            'address': self.address,
            'nif': self.nif,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None
        }
```

### 4.4. APIs RESTful

As APIs serão organizadas por funcionalidade, seguindo os princípios REST e utilizando Flask-RESTful para estruturação consistente.

#### 4.4.1. API de Autenticação (app/api/auth.py)

```python
from flask import Blueprint, request, jsonify
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity
from app.models.user import User, db
from app.utils.validators import validate_email, validate_password

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    
    if not data or not data.get('email') or not data.get('password'):
        return jsonify({'error': 'Email and password are required'}), 400
    
    user = User.query.filter_by(email=data['email']).first()
    
    if user and user.check_password(data['password']) and user.is_active:
        access_token = create_access_token(identity=user.id)
        return jsonify({
            'access_token': access_token,
            'user': user.to_dict()
        }), 200
    
    return jsonify({'error': 'Invalid credentials'}), 401

@auth_bp.route('/register', methods=['POST'])
@jwt_required()
def register():
    current_user_id = get_jwt_identity()
    current_user = User.query.get(current_user_id)
    
    # Apenas administradores podem registar novos utilizadores
    if current_user.role != 'admin':
        return jsonify({'error': 'Insufficient permissions'}), 403
    
    data = request.get_json()
    
    # Validação dos dados
    required_fields = ['username', 'email', 'password', 'role', 'first_name', 'last_name']
    for field in required_fields:
        if not data.get(field):
            return jsonify({'error': f'{field} is required'}), 400
    
    # Verificar se o utilizador já existe
    if User.query.filter_by(email=data['email']).first():
        return jsonify({'error': 'Email already exists'}), 400
    
    if User.query.filter_by(username=data['username']).first():
        return jsonify({'error': 'Username already exists'}), 400
    
    # Criar novo utilizador
    user = User(
        username=data['username'],
        email=data['email'],
        role=data['role'],
        first_name=data['first_name'],
        last_name=data['last_name']
    )
    user.set_password(data['password'])
    
    db.session.add(user)
    db.session.commit()
    
    return jsonify({'message': 'User created successfully', 'user': user.to_dict()}), 201

@auth_bp.route('/profile', methods=['GET'])
@jwt_required()
def get_profile():
    current_user_id = get_jwt_identity()
    user = User.query.get(current_user_id)
    return jsonify(user.to_dict()), 200
```

## 5. Próximos Passos

Com o design detalhado da base de dados e a estrutura inicial do backend definidos, os próximos passos incluem a implementação completa dos modelos de dados, a criação das APIs RESTful para todas as funcionalidades e a configuração do ambiente de desenvolvimento. Estas tarefas serão abordadas na Fase 3 do projeto.

