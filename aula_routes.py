from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required
from models import db, Aula

bp_aula = Blueprint('aula', __name__)

@bp_aula.route('/aulas', methods=['GET'])
@jwt_required()
def listar_aulas():
    aulas = Aula.query.all()
    lista = [
        {
            'id': a.id,
            'titulo': a.titulo,
            'descricao': a.descricao,
            'link': a.link
        } for a in aulas
    ]
    return jsonify(lista)

@bp_aula.route('/aula', methods=['POST'])
@jwt_required()
def criar_aula():
    data = request.get_json()
    if not data:
        return jsonify({'msg': 'Body JSON não recebido'}), 400
    if 'titulo' not in data or not isinstance(data['titulo'], str) or not data['titulo'].strip():
        return jsonify({'msg': 'Título é obrigatório e deve ser uma string'}), 400
    if 'link' in data and data['link'] and not isinstance(data['link'], str):
        return jsonify({'msg': 'Link deve ser uma string'}), 400
    aula = Aula(
        titulo=data['titulo'].strip(),
        descricao=data.get('descricao'),
        link=data.get('link')
    )
    db.session.add(aula)
    db.session.commit()
    return jsonify({'msg': 'Aula criada', 'id': aula.id})

@bp_aula.route('/aula/<int:id>', methods=['PUT'])
@jwt_required()
def editar_aula(id):
    aula = Aula.query.get_or_404(id)
    data = request.get_json()
    if not data:
        return jsonify({'msg': 'Body JSON não recebido'}), 400
    if 'titulo' in data and (not isinstance(data['titulo'], str) or not data['titulo'].strip()):
        return jsonify({'msg': 'Título deve ser uma string não vazia'}), 400
    if 'link' in data and data['link'] and not isinstance(data['link'], str):
        return jsonify({'msg': 'Link deve ser uma string'}), 400
    aula.titulo = data.get('titulo', aula.titulo)
    aula.descricao = data.get('descricao', aula.descricao)
    aula.link = data.get('link', aula.link)
    db.session.commit()
    return jsonify({'msg': 'Aula atualizada'})

@bp_aula.route('/aula/<int:id>', methods=['DELETE'])
@jwt_required()
def excluir_aula(id):
    aula = Aula.query.get_or_404(id)
    db.session.delete(aula)
    db.session.commit()
    return jsonify({'msg': 'Aula excluída'})
