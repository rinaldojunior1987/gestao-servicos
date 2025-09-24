from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from datetime import datetime
from src.models.user import User, db
from src.models.expense import Expense

expenses_bp = Blueprint('expenses', __name__)

@expenses_bp.route('/', methods=['GET'])
@jwt_required()
def get_expenses():
    current_user_id = get_jwt_identity()
    current_user = User.query.get(current_user_id)
    
    # Verificar permissões
    if current_user.role not in ['admin', 'finance']:
        return jsonify({'error': 'Insufficient permissions'}), 403
    
    expenses = Expense.query.all()
    return jsonify([expense.to_dict() for expense in expenses]), 200

@expenses_bp.route('/', methods=['POST'])
@jwt_required()
def create_expense():
    current_user_id = get_jwt_identity()
    current_user = User.query.get(current_user_id)
    
    # Verificar permissões (todos os utilizadores podem registar despesas)
    data = request.get_json()
    
    # Validação dos dados
    required_fields = ['description', 'amount', 'expense_date', 'category']
    for field in required_fields:
        if not data.get(field):
            return jsonify({'error': f'{field} is required'}), 400
    
    # Criar nova despesa
    expense = Expense(
        description=data['description'],
        amount=data['amount'],
        expense_date=datetime.strptime(data['expense_date'], '%Y-%m-%d').date(),
        category=data['category'],
        user_id=current_user_id,
        receipt_file=data.get('receipt_file'),
        notes=data.get('notes')
    )
    
    db.session.add(expense)
    db.session.commit()
    
    return jsonify({'message': 'Expense created successfully', 'expense': expense.to_dict()}), 201

@expenses_bp.route('/<int:expense_id>', methods=['GET'])
@jwt_required()
def get_expense(expense_id):
    current_user_id = get_jwt_identity()
    current_user = User.query.get(current_user_id)
    
    expense = Expense.query.get_or_404(expense_id)
    
    # Utilizadores só podem ver as suas próprias despesas, exceto admin e finance
    if current_user.role not in ['admin', 'finance'] and expense.user_id != current_user_id:
        return jsonify({'error': 'Insufficient permissions'}), 403
    
    return jsonify(expense.to_dict()), 200

@expenses_bp.route('/<int:expense_id>', methods=['PUT'])
@jwt_required()
def update_expense(expense_id):
    current_user_id = get_jwt_identity()
    current_user = User.query.get(current_user_id)
    
    expense = Expense.query.get_or_404(expense_id)
    
    # Utilizadores só podem editar as suas próprias despesas, exceto admin
    if current_user.role != 'admin' and expense.user_id != current_user_id:
        return jsonify({'error': 'Insufficient permissions'}), 403
    
    data = request.get_json()
    
    # Atualizar campos
    if 'description' in data:
        expense.description = data['description']
    if 'amount' in data:
        expense.amount = data['amount']
    if 'expense_date' in data:
        expense.expense_date = datetime.strptime(data['expense_date'], '%Y-%m-%d').date()
    if 'category' in data:
        expense.category = data['category']
    if 'receipt_file' in data:
        expense.receipt_file = data['receipt_file']
    if 'notes' in data:
        expense.notes = data['notes']
    
    db.session.commit()
    
    return jsonify({'message': 'Expense updated successfully', 'expense': expense.to_dict()}), 200

@expenses_bp.route('/<int:expense_id>', methods=['DELETE'])
@jwt_required()
def delete_expense(expense_id):
    current_user_id = get_jwt_identity()
    current_user = User.query.get(current_user_id)
    
    expense = Expense.query.get_or_404(expense_id)
    
    # Utilizadores só podem eliminar as suas próprias despesas, exceto admin
    if current_user.role != 'admin' and expense.user_id != current_user_id:
        return jsonify({'error': 'Insufficient permissions'}), 403
    
    db.session.delete(expense)
    db.session.commit()
    
    return jsonify({'message': 'Expense deleted successfully'}), 200

@expenses_bp.route('/my-expenses', methods=['GET'])
@jwt_required()
def get_my_expenses():
    current_user_id = get_jwt_identity()
    
    expenses = Expense.query.filter_by(user_id=current_user_id).all()
    return jsonify([expense.to_dict() for expense in expenses]), 200

@expenses_bp.route('/by-category', methods=['GET'])
@jwt_required()
def get_expenses_by_category():
    current_user_id = get_jwt_identity()
    current_user = User.query.get(current_user_id)
    
    # Verificar permissões
    if current_user.role not in ['admin', 'finance']:
        return jsonify({'error': 'Insufficient permissions'}), 403
    
    # Obter parâmetros de consulta
    start_date = request.args.get('start_date')
    end_date = request.args.get('end_date')
    
    query = db.session.query(
        Expense.category,
        db.func.sum(Expense.amount).label('total_amount'),
        db.func.count(Expense.id).label('count')
    ).group_by(Expense.category)
    
    if start_date:
        query = query.filter(Expense.expense_date >= datetime.strptime(start_date, '%Y-%m-%d').date())
    if end_date:
        query = query.filter(Expense.expense_date <= datetime.strptime(end_date, '%Y-%m-%d').date())
    
    results = query.all()
    
    return jsonify([{
        'category': result.category,
        'total_amount': float(result.total_amount),
        'count': result.count
    } for result in results]), 200

