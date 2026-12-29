"""Motor de conversa, independente de plataforma.

Recebe o texto do usuário e devolve a lista de mensagens de resposta. O WhatsApp
(src/whatsapp_app.py) e o simulador de terminal (bot/cli.py) usam este mesmo motor,
o que permite testar toda a conversa sem depender da internet.
"""
import re
import unicodedata

from . import content as c
from .storage import Store

MENU, GOLPES, DUVIDAS, DUVIDA_LIVRE = "menu", "golpes", "duvidas", "duvida_livre"
SAUDACOES = {"oi", "ola", "menu", "inicio", "voltar", "bom dia", "boa tarde", "boa noite", "start", "iniciar"}
MAX_TEXTO = 500


def normalizar(texto):
    """Minúsculas, sem acentos, sem emojis de teclado (1️⃣ vira 1) e sem espaços extras."""
    t = (texto or "").replace("\ufe0f", "").replace("\u20e3", "")
    t = unicodedata.normalize("NFKD", t)
    t = "".join(ch for ch in t if not unicodedata.combining(ch))
    return re.sub(r"\s+", " ", t).strip().lower()


class Bot:
    def __init__(self, store=None):
        self.store = store or Store()
        self.estado = {}

    def responder(self, user_id, texto):
        """Retorna a lista de mensagens (str) para enviar ao usuário."""
        bruto = (texto or "").strip()
        t = normalizar(bruto)
        estado = self.estado.get(user_id, MENU)

        # Dúvida livre: guarda o texto escrito, exceto se for "0" (cancelar).
        if estado == DUVIDA_LIVRE:
            if t == "0":
                return self._menu(user_id)
            if not bruto:  # áudio, figurinha etc.
                return [c.PEDE_TEXTO]
            self.store.registrar(user_id, "duvida_livre", bruto[:MAX_TEXTO])
            self.estado[user_id] = MENU
            return [c.AGRADECE]

        if t in SAUDACOES or t == "0":
            return self._menu(user_id)

        if estado == GOLPES:
            if t in c.GOLPES:
                self.store.registrar(user_id, "golpe", t)
                self.estado[user_id] = MENU
                return [c.GOLPES[t]]
            return [c.INVALIDA, c.LISTA_GOLPES]

        if estado == DUVIDAS:
            if t in c.DUVIDAS:
                self.store.registrar(user_id, "duvida_opcao", t)
                return [c.DUVIDAS[t] + "\n\n" + c.VOLTAR]
            if t == "5":
                self.store.registrar(user_id, "duvida_opcao", "5")
                self.estado[user_id] = DUVIDA_LIVRE
                return [c.PEDE_TEXTO]
            return [c.INVALIDA, c.LISTA_DUVIDAS]

        # Estado MENU
        if t == "1":
            self.store.registrar(user_id, "menu", "1")
            self.estado[user_id] = GOLPES
            return [c.LISTA_GOLPES]
        if t in ("2", "3", "4"):
            self.store.registrar(user_id, "menu", t)
            return [{"2": c.MENSAGENS_SUSPEITAS, "3": c.LIGACOES, "4": c.DICAS}[t]]
        if t == "5":
            self.store.registrar(user_id, "menu", "5")
            self.estado[user_id] = DUVIDAS
            return [c.LISTA_DUVIDAS]
        self.store.registrar(user_id, "entrada_invalida", None)
        return [c.INVALIDA, c.MENU]

    def _menu(self, user_id):
        self.estado[user_id] = MENU
        return [c.MENU]
