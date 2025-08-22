from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required
from models import db, Usuario

bp_admin = Blueprint('admin', __name__)

@bp_admin.route('/admin/usuarios', methods=['GET'])
@jwt_required()
def listar_usuarios():
    usuarios = Usuario.query.all()
    lista = [
        {
            'id': u.id,
            'nome': u.nome,
            'email': u.email,
            'admin': u.admin
        } for u in usuarios
    ]
    return jsonify(lista)

@bp_admin.route('/admin/usuario/<int:id>', methods=['PUT'])
@jwt_required()
def editar_usuario(id):
    usuario = Usuario.query.get_or_404(id)
    data = request.get_json()
    if not data:
        return jsonify({'msg': 'Body JSON não recebido'}), 400
    if 'nome' in data and (not isinstance(data['nome'], str) or not data['nome'].strip()):
        return jsonify({'msg': 'Nome deve ser uma string não vazia'}), 400
    if 'email' in data and (not isinstance(data['email'], str) or not data['email'].strip()):
        return jsonify({'msg': 'Email deve ser uma string não vazia'}), 400
    if 'admin' in data and not isinstance(data['admin'], bool):
        return jsonify({'msg': 'Admin deve ser booleano'}), 400
    usuario.nome = data.get('nome', usuario.nome)
    usuario.email = data.get('email', usuario.email)
    usuario.admin = data.get('admin', usuario.admin)
    db.session.commit()
    return jsonify({'msg': 'Usuário atualizado'})

@bp_admin.route('/admin/usuario/<int:id>', methods=['DELETE'])
@jwt_required()
def excluir_usuario(id):
    usuario = Usuario.query.get_or_404(id)
    db.session.delete(usuario)
    db.session.commit()
    return jsonify({'msg': 'Usuário excluído'})
