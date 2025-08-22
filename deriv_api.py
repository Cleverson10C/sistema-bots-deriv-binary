import asyncio
import websockets
import json
import socket

DERIV_WS_URL = 'ws.deriv.com'

async def deriv_auth(token):
    async with websockets.connect(DERIV_WS_URL) as ws:
        # Envia mensagem de autenticação
        auth_req = {
            "authorize": token
        }
        await ws.send(json.dumps(auth_req))
        auth_res = await ws.recv()
        print('Resposta de autenticação:', auth_res)
        return json.loads(auth_res)

# Teste de autenticação
if __name__ == "__main__":
    token = "<SEU_TOKEN_AQUI>"  # Substitua pelo seu token
    print(socket.gethostbyname('ws.deriv.com'))
    asyncio.run(deriv_auth(token))
