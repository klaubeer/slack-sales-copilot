import pytest

from backend.roteamento import extrair_intencao, deve_ignorar_evento


@pytest.mark.parametrize("saida,esperado", [
    ('{"intent": "reply"}', "reply"),
    ('{"intent": "call"}', "call"),
    ('```json\n{"intent": "battlecard"}\n```', "battlecard"),
    ('```\n{"intent": "call"}\n```', "call"),
    ('{"intent": "inexistente"}', "analyze"),
    ('{}', "analyze"),
    ('[1, 2]', "analyze"),
    ('texto solto', "analyze"),
    ('', "analyze"),
    (None, "analyze"),
])
def test_extrair_intencao(saida, esperado):
    assert extrair_intencao(saida) == esperado


def test_ignora_bot_message():
    assert deve_ignorar_evento({"subtype": "bot_message", "text": "oi"})


def test_ignora_mensagem_com_bot_id_sem_subtype():
    assert deve_ignorar_evento({"bot_id": "B123", "text": "oi"})


def test_ignora_sem_texto():
    assert deve_ignorar_evento({"text": "   "})
    assert deve_ignorar_evento({})


def test_aceita_mensagem_de_usuario():
    assert not deve_ignorar_evento({"user": "U1", "text": "oi"})
