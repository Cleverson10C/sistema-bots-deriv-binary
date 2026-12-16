# 🤖 Plataforma de Bots para Deriv/Binary

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-22272E?style=for-the-badge&logo=flask&logoColor=white)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-A52A2A?style=for-the-badge&logo=sqlalchemy&logoColor=white)
![WebSocket](https://img.shields.io/badge/WebSocket-527866?style=for-the-badge)

## 📋 Sobre o projeto

Sistema web completo para gestão e operação de bots conectados à corretora Deriv/Binary via API.
Inclui painéis administrativos, cadastro de clientes, gerenciamento de planos, bots, aulas e operações automatizadas.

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
