"""Simulador de terminal: converse com o bot sem WhatsApp.

Uso (a partir da raiz do projeto):  python -m bot.cli
"""
from .engine import Bot
from .storage import Store


def main():
    bot = Bot(Store(path=":memory:"))
    print("Simulador do Bot Segurança Digital. Digite 'sair' para encerrar.\n")
    print(bot.responder("terminal", "oi")[0], "\n")
    while True:
        try:
            texto = input("você> ")
        except (EOFError, KeyboardInterrupt):
            break
        if texto.strip().lower() == "sair":
            break
        for msg in bot.responder("terminal", texto):
            print("\nbot>", msg, "\n")


if __name__ == "__main__":
    main()
