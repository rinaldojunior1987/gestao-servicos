import os
import sys
# DON'T CHANGE THIS !!!
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from flask import Flask, send_from_directory
from flask_cors import CORS
from flask_jwt_extended import JWTManager
from datetime import timedelta
from src.models.user import db
from src.models.client import Client
from src.models.service import Service, ServiceAssignment
from src.models.quotation import Quotation, QuotationItem
from src.models.invoice import Invoice, InvoiceItem
from src.models.expense import Expense
from src.routes.user import user_bp
from src.routes.auth import auth_bp
from src.routes.clients import clients_bp
from src.routes.services import services_bp
from src.routes.quotations import quotations_bp
from src.routes.invoices import invoices_bp
from src.routes.expenses import expenses_bp

app = Flask(__name__, static_folder=os.path.join(os.path.dirname(__file__), 'src', 'static'))

# Configuration
app.config['SECRET_KEY'] = 'dev-secret-key-change-in-production'
app.config['JWT_SECRET_KEY'] = 'jwt-secret-change-in-production'
app.config['JWT_ACCESS_TOKEN_EXPIRES'] = timedelta(hours=24)

# Enable CORS for all routes
CORS(app, origins="*")

# Initialize JWT
jwt = JWTManager(app)

# Register blueprints
app.register_blueprint(auth_bp, url_prefix='/api/auth')
app.register_blueprint(user_bp, url_prefix='/api/users')
app.register_blueprint(clients_bp, url_prefix='/api/clients')
app.register_blueprint(services_bp, url_prefix='/api/services')
app.register_blueprint(quotations_bp, url_prefix='/api/quotations')
app.register_blueprint(invoices_bp, url_prefix='/api/invoices')
app.register_blueprint(expenses_bp, url_prefix='/api/expenses')

# Database configuration
app.config['SQLALCHEMY_DATABASE_URI'] = f"sqlite:///{os.path.join(os.path.dirname(__file__), 'src', 'database', 'app.db')}"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db.init_app(app)

# Create tables and demo data
with app.app_context():
    db.create_all()
    
    # Create demo users if they don't exist
    from src.models.user import User
    if not User.query.filter_by(email='admin@empresa.com').first():
        admin = User(
            username='admin',
            email='admin@empresa.com',
            role='admin',
            first_name='Administrador',
            last_name='Sistema'
        )
        admin.set_password('admin123')
        db.session.add(admin)
        
        tecnico = User(
            username='tecnico',
            email='tecnico@empresa.com',
            role='technician',
            first_name='João',
            last_name='Técnico'
        )
        tecnico.set_password('tecnico123')
        db.session.add(tecnico)
        
        financeiro = User(
            username='financeiro',
            email='financeiro@empresa.com',
            role='finance',
            first_name='Maria',
            last_name='Financeira'
        )
        financeiro.set_password('financeiro123')
        db.session.add(financeiro)
        
        db.session.commit()
        print('Demo users created successfully!')

@app.route('/', defaults={'path': ''})
@app.route('/<path:path>')
def serve(path):
    static_folder_path = app.static_folder
    if static_folder_path is None:
        return "Static folder not configured", 404

    if path != "" and os.path.exists(os.path.join(static_folder_path, path)):
        return send_from_directory(static_folder_path, path)
    else:
        index_path = os.path.join(static_folder_path, 'index.html')
        if os.path.exists(index_path):
            return send_from_directory(static_folder_path, 'index.html')
        else:
            return "index.html not found", 404

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001, debug=True)

