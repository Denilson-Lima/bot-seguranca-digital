import hashlib
import hmac
import json

import pytest

import whatsapp_app as app_mod


@pytest.fixture
def client(monkeypatch):
    monkeypatch.setenv("WHATSAPP_VERIFY_TOKEN", "segredo")
    monkeypatch.setenv("WHATSAPP_APP_SECRET", "chave")
    enviados = []
    monkeypatch.setattr(app_mod, "enviar", lambda dest, txt: enviados.append((dest, txt)))
    app_mod.app.config["TESTING"] = True
    c = app_mod.app.test_client()
    c.enviados = enviados
    return c


def payload(texto="oi"):
    return {"entry": [{"changes": [{"value": {"messages": [
        {"from": "5598999990000", "type": "text", "text": {"body": texto}}]}}]}]}


def assinar(corpo):
    return "sha256=" + hmac.new(b"chave", corpo, hashlib.sha256).hexdigest()


def test_verificacao_do_webhook_correta(client):
    r = client.get("/webhook?hub.mode=subscribe&hub.verify_token=segredo&hub.challenge=123")
    assert r.status_code == 200 and r.get_data(as_text=True) == "123"


def test_verificacao_com_token_errado_e_recusada(client):
    r = client.get("/webhook?hub.mode=subscribe&hub.verify_token=errado&hub.challenge=123")
    assert r.status_code == 403


def test_mensagem_assinada_gera_resposta(client):
    corpo = json.dumps(payload("oi")).encode()
    r = client.post("/webhook", data=corpo, headers={"X-Hub-Signature-256": assinar(corpo), "Content-Type": "application/json"})
    assert r.status_code == 200
    assert client.enviados and client.enviados[0][0] == "5598999990000"
    assert "Bot Segurança Digital" in client.enviados[0][1]


def test_mensagem_sem_assinatura_valida_e_recusada(client):
    corpo = json.dumps(payload()).encode()
    r = client.post("/webhook", data=corpo, headers={"X-Hub-Signature-256": "sha256=falsa", "Content-Type": "application/json"})
    assert r.status_code == 403 and not client.enviados
