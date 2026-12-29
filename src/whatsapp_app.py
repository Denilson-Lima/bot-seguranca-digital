"""Adaptador do WhatsApp (API oficial WhatsApp Cloud API, da Meta).

Recebe as mensagens pelo webhook, repassa ao motor (bot.engine) e envia as respostas.
Configuração por variáveis de ambiente (veja .env.example). Execução:

    gunicorn --chdir src whatsapp_app:app
"""
import hashlib
import hmac
import logging
import os

import requests
from flask import Flask, abort, request

from bot import Bot

app = Flask(__name__)
bot = Bot()
log = logging.getLogger("whatsapp")
logging.basicConfig(level=logging.INFO)

GRAPH_VERSION = os.getenv("WHATSAPP_API_VERSION", "v21.0")


def _cfg(nome):
    return os.getenv(nome, "")


def enviar(destino, texto):
    url = f"https://graph.facebook.com/{GRAPH_VERSION}/{_cfg('WHATSAPP_PHONE_NUMBER_ID')}/messages"
    corpo = {"messaging_product": "whatsapp", "to": destino, "type": "text", "text": {"body": texto}}
    r = requests.post(url, json=corpo, headers={"Authorization": f"Bearer {_cfg('WHATSAPP_TOKEN')}"}, timeout=15)
    if r.status_code >= 300:
        log.error("Falha ao enviar mensagem: %s %s", r.status_code, r.text[:200])


def assinatura_valida(dados, cabecalho):
    """Confere se a requisição veio mesmo da Meta (HMAC-SHA256 com o App Secret)."""
    segredo = _cfg("WHATSAPP_APP_SECRET")
    if not segredo:
        return True  # permitido apenas em testes locais
    esperado = "sha256=" + hmac.new(segredo.encode(), dados, hashlib.sha256).hexdigest()
    return hmac.compare_digest(esperado, cabecalho or "")


@app.get("/webhook")
def verificar():
    if request.args.get("hub.mode") == "subscribe" and request.args.get("hub.verify_token") == _cfg("WHATSAPP_VERIFY_TOKEN"):
        return request.args.get("hub.challenge", ""), 200
    abort(403)


@app.post("/webhook")
def receber():
    if not assinatura_valida(request.get_data(), request.headers.get("X-Hub-Signature-256")):
        abort(403)
    dados = request.get_json(silent=True) or {}
    for entrada in dados.get("entry", []):
        for mudanca in entrada.get("changes", []):
            for msg in mudanca.get("value", {}).get("messages", []):
                origem = msg.get("from")
                if msg.get("type") == "text":
                    texto = msg["text"].get("body", "")
                else:
                    texto = ""  # áudio, imagem etc.: o bot pede para digitar o número
                for resposta in bot.responder(origem, texto):
                    enviar(origem, resposta)
    return "ok", 200


@app.get("/saude")
def saude():
    return {"status": "ok"}
