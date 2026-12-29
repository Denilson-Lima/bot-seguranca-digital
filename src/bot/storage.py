"""Registro anônimo de uso (SQLite).

Cumpre a finalidade do projeto de mapear as dúvidas dos idosos sem guardar dados
pessoais: o telefone nunca é gravado, apenas um código irreversível (hash).
"""
import hashlib
import os
import sqlite3
import time


class Store:
    def __init__(self, path=None, salt=None):
        self.path = path or os.getenv("BOT_DB_PATH", "data/bot.db")
        self.salt = salt or os.getenv("BOT_HASH_SALT", "troque-este-valor")
        if self.path != ":memory:":
            os.makedirs(os.path.dirname(self.path) or ".", exist_ok=True)
        self.db = sqlite3.connect(self.path, check_same_thread=False)
        self.db.execute(
            "CREATE TABLE IF NOT EXISTS eventos ("
            "id INTEGER PRIMARY KEY AUTOINCREMENT, ts INTEGER NOT NULL, "
            "usuario TEXT NOT NULL, evento TEXT NOT NULL, detalhe TEXT)"
        )
        self.db.commit()

    def anonimizar(self, user_id):
        return hashlib.sha256((self.salt + str(user_id)).encode()).hexdigest()[:16]

    def registrar(self, user_id, evento, detalhe=None):
        self.db.execute(
            "INSERT INTO eventos (ts, usuario, evento, detalhe) VALUES (?,?,?,?)",
            (int(time.time()), self.anonimizar(user_id), evento, detalhe),
        )
        self.db.commit()
