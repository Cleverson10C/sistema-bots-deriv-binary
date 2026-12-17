# 🤖 Plataforma de Bots para Deriv/Binary

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-22272E?style=for-the-badge&logo=flask&logoColor=white)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-A52A2A?style=for-the-badge&logo=sqlalchemy&logoColor=white)
![WebSocket](https://img.shields.io/badge/WebSocket-527866?style=for-the-badge)

## 📋 Sobre o projeto

A **Plataforma de Bots para Deriv/Binary** é um protótipo de back-end que organiza contas de usuários, configurações de bots, planos e materiais de aula em uma API.

### Como funciona na prática

1. As rotas de autenticação permitem entrar na plataforma. As operações de bots autenticadas permitem consultar, cadastrar, editar e excluir configurações associadas aos usuários.
2. Planos e aulas são recursos próprios da API. O projeto também inclui um módulo separado para comunicação com a Deriv.

### Como o projeto é construído

O Flask separa os grupos de rotas em blueprints, o JWT identifica a sessão e o SQLAlchemy armazena os registros no SQLite.

## ✨ Funcionalidades

- Autenticação JWT (login, cadastro, exclusão de usuários)
- Painel administrador de clientes
- Painel de edição e gerenciamento de bots
- Painel de planos de assinatura
- Cadastro e gestão de aulas
- Painel de operações (consulta de saldo, integração com API Deriv/Binary)
- Validações e segurança básica

## 🛠️ Tecnologias

- Python (Flask)
- SQLAlchemy
- JWT
- WebSocket (API Deriv/Binary)
- Estrutura pronta para integração com frontend


## 🗂️ Estrutura do projeto

```text
sistema-bots-deriv-binary/
├── app.py            # Inicialização da API Flask e registro das rotas
├── models.py         # Modelos de usuários, bots, planos e aulas
├── auth_routes.py    # Cadastro, login e autenticação
├── admin_routes.py   # Operações administrativas de usuários
├── bot_routes.py     # Cadastro e gerenciamento das configurações de bots
├── plano_routes.py   # Gerenciamento dos planos
├── aula_routes.py    # Gerenciamento das aulas
├── deriv_api.py      # Módulo de integração com a Deriv
├── instance/         # Diretório do banco de dados SQLite
├── requirements.txt  # Dependências do projeto
├── Procfile          # Comando de inicialização com Gunicorn
└── README.md         # Documentação do projeto
```

## 🚀 Como executar

1. Clone o repositório
2. Instale as dependências com:
	```
	pip install -r requirements.txt
	```
	O arquivo `requirements.txt` já está pronto e inclui todas as bibliotecas necessárias:
	- Flask
	- Flask-JWT-Extended
	- Flask-SQLAlchemy
	- SQLAlchemy
	- websockets
	- requests
	- e outras dependências do projeto
3. Configure o ambiente e o token da Deriv/Binary
4. Execute o servidor Flask com:
	```
	python app.py
	```

## 📌 Observações

- Para integração com a Deriv/Binary, gere seu token de API na plataforma Deriv.
- O projeto pode ser expandido com frontend, relatórios, automações e integrações de pagamento.

## 👨‍💻 Desenvolvedor

**Cleverson dos Passos**

[![GitHub](https://img.shields.io/badge/GitHub-Cleverson10C-24292F?style=for-the-badge&logo=github&logoColor=white)](https://github.com/Cleverson10C)
[![Portfólio](https://img.shields.io/badge/Portf%C3%B3lio-www.cleversondev.com.br-0F766E?style=for-the-badge)](https://www.cleversondev.com.br/)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Cleverson%20dos%20Passos-0A66C2?style=for-the-badge)](https://www.linkedin.com/in/cleverson-dos-passos/)
