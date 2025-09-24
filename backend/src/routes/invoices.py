from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from datetime import datetime, date
from src.models.user import User, db
from src.models.client import Client
from src.models.invoice import Invoice, InvoiceItem

invoices_bp = Blueprint('invoices', __name__)

@invoices_bp.route('/', methods=['GET'])
@jwt_required()
def get_invoices():
    current_user_id = get_jwt_identity()
    current_user = User.query.get(current_user_id)
    
    # Verificar permissões
    if current_user.role not in ['admin', 'finance']:
        return jsonify({'error': 'Insufficient permissions'}), 403
    
    invoices = Invoice.query.all()
    return jsonify([invoice.to_dict() for invoice in invoices]), 200

@invoices_bp.route('/', methods=['POST'])
@jwt_required()
def create_invoice():
    current_user_id = get_jwt_identity()
    current_user = User.query.get(current_user_id)
    
    # Verificar permissões
    if current_user.role not in ['admin', 'finance']:
        return jsonify({'error': 'Insufficient permissions'}), 403
    
    data = request.get_json()
    
    # Validação dos dados
    required_fields = ['client_id', 'invoice_number', 'issue_date', 'due_date', 'total_amount']
    for field in required_fields:
        if not data.get(field):
            return jsonify({'error': f'{field} is required'}), 400
    
    # Verificar se o cliente existe
    client = Client.query.get(data['client_id'])
    if not client:
        return jsonify({'error': 'Client not found'}), 404
    
    # Verificar se o número da fatura já existe
    if Invoice.query.filter_by(invoice_number=data['invoice_number']).first():
        return jsonify({'error': 'Invoice number already exists'}), 400
    
    # Criar nova fatura
    invoice = Invoice(
        client_id=data['client_id'],
        quotation_id=data.get('quotation_id'),
        invoice_number=data['invoice_number'],
        issue_date=datetime.strptime(data['issue_date'], '%Y-%m-%d').date(),
        due_date=datetime.strptime(data['due_date'], '%Y-%m-%d').date(),
        total_amount=data['total_amount'],
        status=data.get('status', 'pending'),
        notes=data.get('notes')
    )
    
    db.session.add(invoice)
    db.session.flush()  # Para obter o ID da fatura
    
    # Adicionar itens da fatura
    if data.get('items'):
        for item_data in data['items']:
            item = InvoiceItem(
                invoice_id=invoice.id,
                description=item_data['description'],
                quantity=item_data['quantity'],
                unit_price=item_data['unit_price'],
                total_price=item_data['total_price'],
                order_index=item_data.get('order_index', 0)
            )
            db.session.add(item)
    
    db.session.commit()
    
    return jsonify({'message': 'Invoice created successfully', 'invoice': invoice.to_dict()}), 201

@invoices_bp.route('/<int:invoice_id>', methods=['GET'])
@jwt_required()
def get_invoice(invoice_id):
    current_user_id = get_jwt_identity()
    current_user = User.query.get(current_user_id)
    
    # Verificar permissões
    if current_user.role not in ['admin', 'finance']:
        return jsonify({'error': 'Insufficient permissions'}), 403
    
    invoice = Invoice.query.get_or_404(invoice_id)
    return jsonify(invoice.to_dict()), 200

@invoices_bp.route('/<int:invoice_id>', methods=['PUT'])
@jwt_required()
def update_invoice(invoice_id):
    current_user_id = get_jwt_identity()
    current_user = User.query.get(current_user_id)
    
    # Verificar permissões
    if current_user.role not in ['admin', 'finance']:
        return jsonify({'error': 'Insufficient permissions'}), 403
    
    invoice = Invoice.query.get_or_404(invoice_id)
    data = request.get_json()
    
    # Verificar se o número da fatura já existe (se diferente do atual)
    if data.get('invoice_number') and data['invoice_number'] != invoice.invoice_number:
        if Invoice.query.filter_by(invoice_number=data['invoice_number']).first():
            return jsonify({'error': 'Invoice number already exists'}), 400
    
    # Atualizar campos
    if 'invoice_number' in data:
        invoice.invoice_number = data['invoice_number']
    if 'issue_date' in data:
        invoice.issue_date = datetime.strptime(data['issue_date'], '%Y-%m-%d').date()
    if 'due_date' in data:
        invoice.due_date = datetime.strptime(data['due_date'], '%Y-%m-%d').date()
    if 'total_amount' in data:
        invoice.total_amount = data['total_amount']
    if 'status' in data:
        invoice.status = data['status']
        # Se o estado for 'paid', definir a data de pagamento
        if data['status'] == 'paid' and not invoice.payment_date:
            invoice.payment_date = date.today()
    if 'payment_date' in data:
        invoice.payment_date = datetime.strptime(data['payment_date'], '%Y-%m-%d').date() if data['payment_date'] else None
    if 'notes' in data:
        invoice.notes = data['notes']
    
    # Atualizar itens se fornecidos
    if 'items' in data:
        # Remover itens existentes
        InvoiceItem.query.filter_by(invoice_id=invoice_id).delete()
        
        # Adicionar novos itens
        for item_data in data['items']:
            item = InvoiceItem(
                invoice_id=invoice.id,
                description=item_data['description'],
                quantity=item_data['quantity'],
                unit_price=item_data['unit_price'],
                total_price=item_data['total_price'],
                order_index=item_data.get('order_index', 0)
            )
            db.session.add(item)
    
    db.session.commit()
    
    return jsonify({'message': 'Invoice updated successfully', 'invoice': invoice.to_dict()}), 200

@invoices_bp.route('/<int:invoice_id>/mark-paid', methods=['POST'])
@jwt_required()
def mark_invoice_paid(invoice_id):
    current_user_id = get_jwt_identity()
    current_user = User.query.get(current_user_id)
    
    # Verificar permissões
    if current_user.role not in ['admin', 'finance']:
        return jsonify({'error': 'Insufficient permissions'}), 403
    
    invoice = Invoice.query.get_or_404(invoice_id)
    data = request.get_json()
    
    # Marcar como paga
    invoice.status = 'paid'
    invoice.payment_date = datetime.strptime(data['payment_date'], '%Y-%m-%d').date() if data.get('payment_date') else date.today()
    
    db.session.commit()
    
    return jsonify({'message': 'Invoice marked as paid', 'invoice': invoice.to_dict()}), 200

@invoices_bp.route('/overdue', methods=['GET'])
@jwt_required()
def get_overdue_invoices():
    current_user_id = get_jwt_identity()
    current_user = User.query.get(current_user_id)
    
    # Verificar permissões
    if current_user.role not in ['admin', 'finance']:
        return jsonify({'error': 'Insufficient permissions'}), 403
    
    # Buscar faturas em atraso
    today = date.today()
    overdue_invoices = Invoice.query.filter(
        Invoice.due_date < today,
        Invoice.status == 'pending'
    ).all()
    
    return jsonify([invoice.to_dict() for invoice in overdue_invoices]), 200

