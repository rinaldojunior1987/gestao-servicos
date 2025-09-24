from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from src.models.user import User, db
from src.models.client import Client

clients_bp = Blueprint('clients', __name__)

@clients_bp.route('/', methods=['GET'])
@jwt_required()
def get_clients():
    current_user_id = get_jwt_identity()
    current_user = User.query.get(current_user_id)
    
    # Verificar permissões
    if current_user.role not in ['admin', 'finance']:
        return jsonify({'error': 'Insufficient permissions'}), 403
    
    clients = Client.query.all()
    return jsonify([client.to_dict() for client in clients]), 200

@clients_bp.route('/', methods=['POST'])
@jwt_required()
def create_client():
    current_user_id = get_jwt_identity()
    current_user = User.query.get(current_user_id)
    
    # Verificar permissões
    if current_user.role not in ['admin', 'finance']:
        return jsonify({'error': 'Insufficient permissions'}), 403
    
    data = request.get_json()
    
    # Validação dos dados
    if not data.get('name'):
        return jsonify({'error': 'Name is required'}), 400
    
    # Verificar se o NIF já existe (se fornecido)
    if data.get('nif') and Client.query.filter_by(nif=data['nif']).first():
        return jsonify({'error': 'NIF already exists'}), 400
    
    # Criar novo cliente
    client = Client(
        name=data['name'],
        contact_person=data.get('contact_person'),
        email=data.get('email'),
        phone=data.get('phone'),
        address=data.get('address'),
        nif=data.get('nif')
    )
    
    db.session.add(client)
    db.session.commit()
    
    return jsonify({'message': 'Client created successfully', 'client': client.to_dict()}), 201

@clients_bp.route('/<int:client_id>', methods=['GET'])
@jwt_required()
def get_client(client_id):
    current_user_id = get_jwt_identity()
    current_user = User.query.get(current_user_id)
    
    # Verificar permissões
    if current_user.role not in ['admin', 'finance', 'technician']:
        return jsonify({'error': 'Insufficient permissions'}), 403
    
    client = Client.query.get_or_404(client_id)
    return jsonify(client.to_dict()), 200

@clients_bp.route('/<int:client_id>', methods=['PUT'])
@jwt_required()
def update_client(client_id):
    current_user_id = get_jwt_identity()
    current_user = User.query.get(current_user_id)
    
    # Verificar permissões
    if current_user.role not in ['admin', 'finance']:
        return jsonify({'error': 'Insufficient permissions'}), 403
    
    client = Client.query.get_or_404(client_id)
    data = request.get_json()
    
    # Verificar se o NIF já existe (se fornecido e diferente do atual)
    if data.get('nif') and data['nif'] != client.nif:
        if Client.query.filter_by(nif=data['nif']).first():
            return jsonify({'error': 'NIF already exists'}), 400
    
    # Atualizar campos
    client.name = data.get('name', client.name)
    client.contact_person = data.get('contact_person', client.contact_person)
    client.email = data.get('email', client.email)
    client.phone = data.get('phone', client.phone)
    client.address = data.get('address', client.address)
    client.nif = data.get('nif', client.nif)
    
    db.session.commit()
    
    return jsonify({'message': 'Client updated successfully', 'client': client.to_dict()}), 200

@clients_bp.route('/<int:client_id>', methods=['DELETE'])
@jwt_required()
def delete_client(client_id):
    current_user_id = get_jwt_identity()
    current_user = User.query.get(current_user_id)
    
    # Apenas administradores podem eliminar clientes
    if current_user.role != 'admin':
        return jsonify({'error': 'Insufficient permissions'}), 403
    
    client = Client.query.get_or_404(client_id)
    
    # Verificar se o cliente tem serviços, orçamentos ou faturas associados
    if client.services or client.quotations or client.invoices:
        return jsonify({'error': 'Cannot delete client with associated records'}), 400
    
    db.session.delete(client)
    db.session.commit()
    
    return jsonify({'message': 'Client deleted successfully'}), 200

