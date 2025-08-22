from flask import Blueprint, request, jsonify
from werkzeug.security import generate_password_hash, check_password_hash
from flask_jwt_extended import create_access_token, jwt_required
from models import db, Usuario

bp_auth = Blueprint('auth', __name__)

@bp_auth.route('/cadastro', methods=['POST'])
def cadastro():
    data = request.get_json()
    print('DEBUG - Body recebido:', data)
    if not data:
        return jsonify({'msg': 'Body JSON não recebido'}), 400
    if 'email' not in data or 'nome' not in data or 'senha' not in data:
        return jsonify({'msg': 'Campos obrigatórios faltando'}), 400
    if Usuario.query.filter_by(email=data['email']).first():
        return jsonify({'msg': 'Email já cadastrado'}), 400
    senha_hash = generate_password_hash(data['senha'])
    novo_usuario = Usuario(
        nome=data['nome'],
        email=data['email'],
        senha=senha_hash
    )
    db.session.add(novo_usuario)
    db.session.commit()
    return jsonify({'msg': 'Usuário cadastrado com sucesso'})

@bp_auth.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    usuario = Usuario.query.filter_by(email=data['email']).first()
    if not usuario or not check_password_hash(usuario.senha, data['senha']):
        return jsonify({'msg': 'Credenciais inválidas'}), 401
    access_token = create_access_token(identity=str(usuario.id))
    return jsonify({'access_token': access_token})

# Rota para deletar usuário
@bp_auth.route('/usuario/<int:id>', methods=['DELETE'])
@jwt_required()
def deletar_usuario(id):
    usuario = Usuario.query.get_or_404(id)
    db.session.delete(usuario)
    db.session.commit()
    return jsonify({'msg': 'Usuário excluído com sucesso'})

@bp_auth.route('/protegida', methods=['GET'])
@jwt_required()
def protegida():
    return jsonify(msg="Acesso autorizado!")
