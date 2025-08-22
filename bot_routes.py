from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required
from models import db, Bot

bp_bot = Blueprint('bot', __name__)

@bp_bot.route('/bots', methods=['GET'])
@jwt_required()
def listar_bots():
    bots = Bot.query.all()
    lista = [
        {
            'id': b.id,
            'nome': b.nome,
            'config': b.config,
            'usuario_id': b.usuario_id
        } for b in bots
    ]
    return jsonify(lista)

@bp_bot.route('/bot', methods=['POST'])
@jwt_required()
def criar_bot():
    data = request.get_json()
    if not data:
        return jsonify({'msg': 'Body JSON não recebido'}), 400
    if 'nome' not in data or not isinstance(data['nome'], str) or not data['nome'].strip():
        return jsonify({'msg': 'Nome é obrigatório e deve ser uma string'}), 400
    if 'config' not in data or not isinstance(data['config'], str) or not data['config'].strip():
        return jsonify({'msg': 'Config é obrigatória e deve ser uma string'}), 400
    bot = Bot(
        nome=data['nome'].strip(),
        config=data['config'].strip(),
        usuario_id=data.get('usuario_id')
    )
    db.session.add(bot)
    db.session.commit()
    return jsonify({'msg': 'Bot criado', 'id': bot.id})

@bp_bot.route('/bot/<int:id>', methods=['PUT'])
@jwt_required()
def editar_bot(id):
    bot = Bot.query.get_or_404(id)
    data = request.get_json()
    if not data:
        return jsonify({'msg': 'Body JSON não recebido'}), 400
    if 'nome' in data and (not isinstance(data['nome'], str) or not data['nome'].strip()):
        return jsonify({'msg': 'Nome deve ser uma string não vazia'}), 400
    if 'config' in data and (not isinstance(data['config'], str) or not data['config'].strip()):
        return jsonify({'msg': 'Config deve ser uma string não vazia'}), 400
    bot.nome = data.get('nome', bot.nome)
    bot.config = data.get('config', bot.config)
    db.session.commit()
    return jsonify({'msg': 'Bot atualizado'})

@bp_bot.route('/bot/<int:id>', methods=['DELETE'])
@jwt_required()
def excluir_bot(id):
    bot = Bot.query.get_or_404(id)
    db.session.delete(bot)
    db.session.commit()
    return jsonify({'msg': 'Bot excluído'})
