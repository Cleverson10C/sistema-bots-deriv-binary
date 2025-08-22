# Imports iniciais para o backend
from flask import Flask, request, jsonify
# Removidos imports diretos do SQLAlchemy e modelos
from flask_jwt_extended import JWTManager, create_access_token, jwt_required
import requests
from models import db, Usuario, Plano, Bot

# Configuração do app Flask
app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///plataforma.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['JWT_SECRET_KEY'] = 'sua_chave_secreta_aqui'  # Troque por uma chave segura

# Inicialização do banco e JWT
db.init_app(app)
jwt = JWTManager(app)

# ...modelos agora estão em models.py...

# Criação do banco de dados
with app.app_context():
	db.create_all()

from auth_routes import bp_auth
app.register_blueprint(bp_auth)

from admin_routes import bp_admin
app.register_blueprint(bp_admin)

from bot_routes import bp_bot
app.register_blueprint(bp_bot)

from plano_routes import bp_plano
app.register_blueprint(bp_plano)

from aula_routes import bp_aula
app.register_blueprint(bp_aula)

if __name__ == "__main__":
	app.run(debug=True)
