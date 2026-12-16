import json
import re

INTENTS_VALIDOS = ["reply", "battlecard", "analyze", "call"]
INTENT_PADRAO = "analyze"


def extrair_intencao(conteudo):
    """Extrai a intenção da saída do classificador.

    Aceita JSON puro ou JSON dentro de bloco markdown (```json ... ```),
    formato que os modelos costumam devolver. Qualquer coisa inválida
    cai no intent padrão.
    """
    texto = (conteudo or "").strip()

    bloco = re.search(r"```(?:json)?\s*(.*?)```", texto, re.DOTALL)
    if bloco:
        texto = bloco.group(1).strip()

    try:
        dados = json.loads(texto)
    except (ValueError, TypeError):
        return INTENT_PADRAO

    if not isinstance(dados, dict):
        return INTENT_PADRAO

    intent = dados.get("intent", INTENT_PADRAO)
    return intent if intent in INTENTS_VALIDOS else INTENT_PADRAO


def deve_ignorar_evento(evento):
    """True para mensagens de bots (inclusive as do próprio app) ou sem texto.

    Checar só subtype == "bot_message" não basta: respostas enviadas pelo
    próprio bot podem chegar com bot_id e sem esse subtype, o que gera
    um loop de respostas.
    """
    if evento.get("subtype") == "bot_message" or evento.get("bot_id"):
        return True
    return not (evento.get("text") or "").strip()
