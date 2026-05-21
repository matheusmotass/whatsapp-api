from fastapi import APIRouter, Request

router = APIRouter()


@router.post("/webhook")
async def receber_mensagem(request: Request):
    dados = await request.json()

    # Verifica se é uma mensagem de texto recebida
    if dados.get("event") != "messages.upsert":
        return {"status": "ignorado"}

    mensagem = dados.get("data", {})
    texto = mensagem.get("message", {}).get("conversation", "")
    remetente = mensagem.get("key", {}).get("remoteJid", "")
    de_mim = mensagem.get("key", {}).get("fromMe", False)

    # Ignora mensagens enviadas por você mesmo
    if de_mim:
        return {"status": "ignorado"}

    print(f"Mensagem de {remetente}: {texto}")

    resposta = processar_comando(texto)

    return {"numero": remetente, "resposta": resposta}


def processar_comando(texto: str) -> str:
    texto = texto.strip().lower()

    if texto == "!oi":
        return "Olá! Bot funcionando!"
    elif texto == "!ajuda":
        return "Comandos disponíveis:\n!oi — cumprimento\n!ajuda — lista de comandos"
    else:
        return f'Comando desconhecido: "{texto}". Digite !ajuda para ver os comandos.'
