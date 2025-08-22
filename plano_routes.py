from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required
from models import db, Plano

bp_plano = Blueprint('plano', __name__)

@bp_plano.route('/planos', methods=['GET'])
@jwt_required()
def listar_planos():
    planos = Plano.query.all()
    lista = [
        {
            'id': p.id,
            'nome': p.nome,
            'preco': p.preco
        } for p in planos
    ]
    return jsonify(lista)

@bp_plano.route('/plano', methods=['POST'])
@jwt_required()
def criar_plano():
    data = request.get_json()
    if not data:
        return jsonify({'msg': 'Body JSON não recebido'}), 400
    if 'nome' not in data or not isinstance(data['nome'], str) or not data['nome'].strip():
        return jsonify({'msg': 'Nome é obrigatório e deve ser uma string'}), 400
    if 'preco' not in data or not isinstance(data['preco'], (int, float)) or data['preco'] < 0:
        return jsonify({'msg': 'Preço é obrigatório e deve ser um número positivo'}), 400
    plano = Plano(
        nome=data['nome'].strip(),
        preco=float(data['preco'])
    )
    db.session.add(plano)
    db.session.commit()
    return jsonify({'msg': 'Plano criado', 'id': plano.id})

@bp_plano.route('/plano/<int:id>', methods=['PUT'])
@jwt_required()
def editar_plano(id):
    plano = Plano.query.get_or_404(id)
    data = request.get_json()
    if not data:
        return jsonify({'msg': 'Body JSON não recebido'}), 400
    if 'nome' in data and (not isinstance(data['nome'], str) or not data['nome'].strip()):
        return jsonify({'msg': 'Nome deve ser uma string não vazia'}), 400
    if 'preco' in data and (not isinstance(data['preco'], (int, float)) or data['preco'] < 0):
        return jsonify({'msg': 'Preço deve ser um número positivo'}), 400
    plano.nome = data.get('nome', plano.nome)
    plano.preco = data.get('preco', plano.preco)
    db.session.commit()
    return jsonify({'msg': 'Plano atualizado'})

@bp_plano.route('/plano/<int:id>', methods=['DELETE'])
@jwt_required()
def excluir_plano(id):
    plano = Plano.query.get_or_404(id)
    db.session.delete(plano)
    db.session.commit()
    return jsonify({'msg': 'Plano excluído'})
