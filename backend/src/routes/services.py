from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from datetime import datetime
from src.models.user import User, db
from src.models.client import Client
from src.models.service import Service, ServiceAssignment

services_bp = Blueprint('services', __name__)

@services_bp.route('/', methods=['GET'])
@jwt_required()
def get_services():
    current_user_id = get_jwt_identity()
    current_user = User.query.get(current_user_id)
    
    # Técnicos só veem os seus serviços atribuídos
    if current_user.role == 'technician':
        assignments = ServiceAssignment.query.filter_by(technician_id=current_user_id).all()
        services = [assignment.service for assignment in assignments]
    else:
        services = Service.query.all()
    
    return jsonify([service.to_dict() for service in services]), 200

@services_bp.route('/', methods=['POST'])
@jwt_required()
def create_service():
    current_user_id = get_jwt_identity()
    current_user = User.query.get(current_user_id)
    
    # Verificar permissões
    if current_user.role not in ['admin', 'finance']:
        return jsonify({'error': 'Insufficient permissions'}), 403
    
    data = request.get_json()
    
    # Validação dos dados
    required_fields = ['client_id', 'title', 'service_type']
    for field in required_fields:
        if not data.get(field):
            return jsonify({'error': f'{field} is required'}), 400
    
    # Verificar se o cliente existe
    client = Client.query.get(data['client_id'])
    if not client:
        return jsonify({'error': 'Client not found'}), 404
    
    # Criar novo serviço
    service = Service(
        client_id=data['client_id'],
        title=data['title'],
        description=data.get('description'),
        service_type=data['service_type'],
        scheduled_start_time=datetime.fromisoformat(data['scheduled_start_time']) if data.get('scheduled_start_time') else None,
        scheduled_end_time=datetime.fromisoformat(data['scheduled_end_time']) if data.get('scheduled_end_time') else None,
        notes=data.get('notes')
    )
    
    db.session.add(service)
    db.session.commit()
    
    return jsonify({'message': 'Service created successfully', 'service': service.to_dict()}), 201

@services_bp.route('/<int:service_id>', methods=['GET'])
@jwt_required()
def get_service(service_id):
    current_user_id = get_jwt_identity()
    current_user = User.query.get(current_user_id)
    
    service = Service.query.get_or_404(service_id)
    
    # Técnicos só podem ver serviços que lhes foram atribuídos
    if current_user.role == 'technician':
        assignment = ServiceAssignment.query.filter_by(
            service_id=service_id, 
            technician_id=current_user_id
        ).first()
        if not assignment:
            return jsonify({'error': 'Service not assigned to you'}), 403
    
    return jsonify(service.to_dict()), 200

@services_bp.route('/<int:service_id>', methods=['PUT'])
@jwt_required()
def update_service(service_id):
    current_user_id = get_jwt_identity()
    current_user = User.query.get(current_user_id)
    
    service = Service.query.get_or_404(service_id)
    data = request.get_json()
    
    # Técnicos só podem atualizar o estado e notas dos seus serviços
    if current_user.role == 'technician':
        assignment = ServiceAssignment.query.filter_by(
            service_id=service_id, 
            technician_id=current_user_id
        ).first()
        if not assignment:
            return jsonify({'error': 'Service not assigned to you'}), 403
        
        # Técnicos só podem atualizar campos específicos
        allowed_fields = ['status', 'notes', 'actual_start_time', 'actual_end_time']
        for field in data:
            if field not in allowed_fields:
                return jsonify({'error': f'Technicians cannot update {field}'}), 403
    
    # Atualizar campos
    if 'title' in data:
        service.title = data['title']
    if 'description' in data:
        service.description = data['description']
    if 'service_type' in data:
        service.service_type = data['service_type']
    if 'scheduled_start_time' in data:
        service.scheduled_start_time = datetime.fromisoformat(data['scheduled_start_time']) if data['scheduled_start_time'] else None
    if 'scheduled_end_time' in data:
        service.scheduled_end_time = datetime.fromisoformat(data['scheduled_end_time']) if data['scheduled_end_time'] else None
    if 'actual_start_time' in data:
        service.actual_start_time = datetime.fromisoformat(data['actual_start_time']) if data['actual_start_time'] else None
    if 'actual_end_time' in data:
        service.actual_end_time = datetime.fromisoformat(data['actual_end_time']) if data['actual_end_time'] else None
    if 'status' in data:
        service.status = data['status']
    if 'notes' in data:
        service.notes = data['notes']
    
    db.session.commit()
    
    return jsonify({'message': 'Service updated successfully', 'service': service.to_dict()}), 200

@services_bp.route('/<int:service_id>/assign', methods=['POST'])
@jwt_required()
def assign_technician(service_id):
    current_user_id = get_jwt_identity()
    current_user = User.query.get(current_user_id)
    
    # Verificar permissões
    if current_user.role not in ['admin']:
        return jsonify({'error': 'Insufficient permissions'}), 403
    
    service = Service.query.get_or_404(service_id)
    data = request.get_json()
    
    if not data.get('technician_id'):
        return jsonify({'error': 'technician_id is required'}), 400
    
    # Verificar se o técnico existe
    technician = User.query.filter_by(id=data['technician_id'], role='technician').first()
    if not technician:
        return jsonify({'error': 'Technician not found'}), 404
    
    # Verificar se já existe uma atribuição
    existing_assignment = ServiceAssignment.query.filter_by(
        service_id=service_id,
        technician_id=data['technician_id']
    ).first()
    
    if existing_assignment:
        return jsonify({'error': 'Technician already assigned to this service'}), 400
    
    # Criar nova atribuição
    assignment = ServiceAssignment(
        service_id=service_id,
        technician_id=data['technician_id']
    )
    
    db.session.add(assignment)
    db.session.commit()
    
    return jsonify({'message': 'Technician assigned successfully', 'assignment': assignment.to_dict()}), 201

