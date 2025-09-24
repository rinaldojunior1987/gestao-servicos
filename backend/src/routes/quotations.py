from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from datetime import datetime, date
from src.models.user import User, db
from src.models.client import Client
from src.models.quotation import Quotation, QuotationItem

quotations_bp = Blueprint('quotations', __name__)

@quotations_bp.route('/', methods=['GET'])
@jwt_required()
def get_quotations():
    current_user_id = get_jwt_identity()
    current_user = User.query.get(current_user_id)
    
    # Verificar permissões
    if current_user.role not in ['admin', 'finance']:
        return jsonify({'error': 'Insufficient permissions'}), 403
    
    quotations = Quotation.query.all()
    return jsonify([quotation.to_dict() for quotation in quotations]), 200

@quotations_bp.route('/', methods=['POST'])
@jwt_required()
def create_quotation():
    current_user_id = get_jwt_identity()
    current_user = User.query.get(current_user_id)
    
    # Verificar permissões
    if current_user.role not in ['admin', 'finance']:
        return jsonify({'error': 'Insufficient permissions'}), 403
    
    data = request.get_json()
    
    # Validação dos dados
    required_fields = ['client_id', 'quotation_number', 'issue_date', 'total_amount']
    for field in required_fields:
        if not data.get(field):
            return jsonify({'error': f'{field} is required'}), 400
    
    # Verificar se o cliente existe
    client = Client.query.get(data['client_id'])
    if not client:
        return jsonify({'error': 'Client not found'}), 404
    
    # Verificar se o número do orçamento já existe
    if Quotation.query.filter_by(quotation_number=data['quotation_number']).first():
        return jsonify({'error': 'Quotation number already exists'}), 400
    
    # Criar novo orçamento
    quotation = Quotation(
        client_id=data['client_id'],
        quotation_number=data['quotation_number'],
        issue_date=datetime.strptime(data['issue_date'], '%Y-%m-%d').date(),
        due_date=datetime.strptime(data['due_date'], '%Y-%m-%d').date() if data.get('due_date') else None,
        total_amount=data['total_amount'],
        status=data.get('status', 'draft'),
        service_id=data.get('service_id'),
        notes=data.get('notes')
    )
    
    db.session.add(quotation)
    db.session.flush()  # Para obter o ID do orçamento
    
    # Adicionar itens do orçamento
    if data.get('items'):
        for item_data in data['items']:
            item = QuotationItem(
                quotation_id=quotation.id,
                description=item_data['description'],
                quantity=item_data['quantity'],
                unit_price=item_data['unit_price'],
                total_price=item_data['total_price'],
                order_index=item_data.get('order_index', 0)
            )
            db.session.add(item)
    
    db.session.commit()
    
    return jsonify({'message': 'Quotation created successfully', 'quotation': quotation.to_dict()}), 201

@quotations_bp.route('/<int:quotation_id>', methods=['GET'])
@jwt_required()
def get_quotation(quotation_id):
    current_user_id = get_jwt_identity()
    current_user = User.query.get(current_user_id)
    
    # Verificar permissões
    if current_user.role not in ['admin', 'finance']:
        return jsonify({'error': 'Insufficient permissions'}), 403
    
    quotation = Quotation.query.get_or_404(quotation_id)
    return jsonify(quotation.to_dict()), 200

@quotations_bp.route('/<int:quotation_id>', methods=['PUT'])
@jwt_required()
def update_quotation(quotation_id):
    current_user_id = get_jwt_identity()
    current_user = User.query.get(current_user_id)
    
    # Verificar permissões
    if current_user.role not in ['admin', 'finance']:
        return jsonify({'error': 'Insufficient permissions'}), 403
    
    quotation = Quotation.query.get_or_404(quotation_id)
    data = request.get_json()
    
    # Verificar se o número do orçamento já existe (se diferente do atual)
    if data.get('quotation_number') and data['quotation_number'] != quotation.quotation_number:
        if Quotation.query.filter_by(quotation_number=data['quotation_number']).first():
            return jsonify({'error': 'Quotation number already exists'}), 400
    
    # Atualizar campos
    if 'quotation_number' in data:
        quotation.quotation_number = data['quotation_number']
    if 'issue_date' in data:
        quotation.issue_date = datetime.strptime(data['issue_date'], '%Y-%m-%d').date()
    if 'due_date' in data:
        quotation.due_date = datetime.strptime(data['due_date'], '%Y-%m-%d').date() if data['due_date'] else None
    if 'total_amount' in data:
        quotation.total_amount = data['total_amount']
    if 'status' in data:
        quotation.status = data['status']
    if 'notes' in data:
        quotation.notes = data['notes']
    
    # Atualizar itens se fornecidos
    if 'items' in data:
        # Remover itens existentes
        QuotationItem.query.filter_by(quotation_id=quotation_id).delete()
        
        # Adicionar novos itens
        for item_data in data['items']:
            item = QuotationItem(
                quotation_id=quotation.id,
                description=item_data['description'],
                quantity=item_data['quantity'],
                unit_price=item_data['unit_price'],
                total_price=item_data['total_price'],
                order_index=item_data.get('order_index', 0)
            )
            db.session.add(item)
    
    db.session.commit()
    
    return jsonify({'message': 'Quotation updated successfully', 'quotation': quotation.to_dict()}), 200

@quotations_bp.route('/<int:quotation_id>/convert-to-invoice', methods=['POST'])
@jwt_required()
def convert_to_invoice(quotation_id):
    current_user_id = get_jwt_identity()
    current_user = User.query.get(current_user_id)
    
    # Verificar permissões
    if current_user.role not in ['admin', 'finance']:
        return jsonify({'error': 'Insufficient permissions'}), 403
    
    quotation = Quotation.query.get_or_404(quotation_id)
    
    # Verificar se o orçamento foi aprovado
    if quotation.status != 'approved':
        return jsonify({'error': 'Only approved quotations can be converted to invoices'}), 400
    
    data = request.get_json()
    
    # Validação dos dados
    required_fields = ['invoice_number', 'due_date']
    for field in required_fields:
        if not data.get(field):
            return jsonify({'error': f'{field} is required'}), 400
    
    # Importar aqui para evitar importação circular
    from src.models.invoice import Invoice, InvoiceItem
    
    # Verificar se o número da fatura já existe
    if Invoice.query.filter_by(invoice_number=data['invoice_number']).first():
        return jsonify({'error': 'Invoice number already exists'}), 400
    
    # Criar nova fatura
    invoice = Invoice(
        client_id=quotation.client_id,
        quotation_id=quotation.id,
        invoice_number=data['invoice_number'],
        issue_date=date.today(),
        due_date=datetime.strptime(data['due_date'], '%Y-%m-%d').date(),
        total_amount=quotation.total_amount,
        notes=data.get('notes')
    )
    
    db.session.add(invoice)
    db.session.flush()  # Para obter o ID da fatura
    
    # Copiar itens do orçamento para a fatura
    for quotation_item in quotation.items:
        invoice_item = InvoiceItem(
            invoice_id=invoice.id,
            description=quotation_item.description,
            quantity=quotation_item.quantity,
            unit_price=quotation_item.unit_price,
            total_price=quotation_item.total_price,
            order_index=quotation_item.order_index
        )
        db.session.add(invoice_item)
    
    db.session.commit()
    
    return jsonify({'message': 'Quotation converted to invoice successfully', 'invoice': invoice.to_dict()}), 201

