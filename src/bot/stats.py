"""Relatório de uso para o trabalho: python -m bot.stats

Mostra os indicadores usados no relatório (quantos idosos usaram, opções mais
acessadas, dúvidas registradas). Não expõe telefones: apenas contagens.
"""
import os
import sqlite3
from collections import Counter

NOMES_MENU = {"1": "Golpes mais comuns", "2": "Mensagens suspeitas", "3": "Golpes por ligação",
              "4": "Dicas de segurança", "5": "Enviar uma dúvida"}
NOMES_DUVIDA = {"1": "Tenho medo de usar Pix", "2": "Recebo mensagens estranhas",
                "3": "Recebo muitas ligações", "4": "Não sei identificar golpes", "5": "Outra dúvida"}


def main():
    path = os.getenv("BOT_DB_PATH", "data/bot.db")
    db = sqlite3.connect(path)
    usuarios = db.execute("SELECT COUNT(DISTINCT usuario) FROM eventos").fetchone()[0]
    primeiro, ultimo = db.execute("SELECT MIN(ts), MAX(ts) FROM eventos").fetchone()
    print(f"Pessoas que usaram o bot: {usuarios}")
    if primeiro:
        import datetime as d
        f = lambda s: d.datetime.fromtimestamp(s).strftime("%d/%m/%Y")
        print(f"Período de uso: {f(primeiro)} a {f(ultimo)}")
    menu = Counter(r[0] for r in db.execute("SELECT detalhe FROM eventos WHERE evento='menu'"))
    print("\nOpções do menu mais acessadas:")
    for k, n in menu.most_common():
        print(f"  {NOMES_MENU.get(k, k)}: {n}")
    duv = Counter(r[0] for r in db.execute("SELECT detalhe FROM eventos WHERE evento='duvida_opcao'"))
    print("\nDúvidas escolhidas na opção 5:")
    for k, n in duv.most_common():
        print(f"  {NOMES_DUVIDA.get(k, k)}: {n}")
    print("\nDúvidas escritas pelos usuários:")
    for (txt,) in db.execute("SELECT detalhe FROM eventos WHERE evento='duvida_livre' ORDER BY ts"):
        print("  -", txt)
    invalidas = db.execute("SELECT COUNT(*) FROM eventos WHERE evento='entrada_invalida'").fetchone()[0]
    print(f"\nEntradas não compreendidas pelo bot: {invalidas}")


if __name__ == "__main__":
    main()
