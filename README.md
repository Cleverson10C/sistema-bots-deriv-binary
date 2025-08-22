# Plataforma de Bots Automatizados para Deriv/Binary

Sistema web completo para gestão e operação de bots conectados à corretora Deriv/Binary via API.
Inclui painéis administrativos, cadastro de clientes, gerenciamento de planos, bots, aulas e operações automatizadas.

## Funcionalidades
- Autenticação JWT (login, cadastro, exclusão de usuários)
- Painel administrador de clientes
- Painel de edição e gerenciamento de bots
- Painel de planos de assinatura
- Cadastro e gestão de aulas
- Painel de operações (consulta de saldo, integração com API Deriv/Binary)
- Validações e segurança básica

## Tecnologias
- Python (Flask)
- SQLAlchemy
- JWT
- WebSocket (API Deriv/Binary)
- Estrutura pronta para integração com frontend


## Como usar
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

## Observações
- Para integração com a Deriv/Binary, gere seu token de API na plataforma Deriv.
- O projeto pode ser expandido com frontend, relatórios, automações e integrações de pagamento.

---

Desenvolvido por [Cleverson].
