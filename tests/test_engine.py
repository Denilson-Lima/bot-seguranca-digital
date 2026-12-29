"""Casos de teste de funcionamento (T1 a T8 do relatório) e testes extras."""
import pytest

from bot import Bot, content as c
from bot.engine import normalizar
from bot.storage import Store


@pytest.fixture
def bot():
    return Bot(Store(path=":memory:", salt="teste"))


U = "5598999990000"


def test_t1_mensagem_inicial_mostra_menu_com_cinco_opcoes(bot):
    r = bot.responder(U, "oi")
    assert r == [c.MENU]
    for n in "12345":
        assert f"{n}️⃣" in r[0]


def test_t2_golpes_mais_comuns_lista_e_detalha(bot):
    assert bot.responder(U, "1") == [c.LISTA_GOLPES]
    for k in "1234":
        bot.responder(U, "menu")
        bot.responder(U, "1")
        assert bot.responder(U, k) == [c.GOLPES[k]]


def test_t3_mensagens_suspeitas(bot):
    assert bot.responder(U, "2") == [c.MENSAGENS_SUSPEITAS]


def test_t4_golpes_por_ligacao(bot):
    assert bot.responder(U, "3") == [c.LIGACOES]


def test_t5_dicas_de_seguranca(bot):
    r = bot.responder(U, "4")
    assert r == [c.DICAS]
    assert "banco" in r[0] and "delegacia" in r[0]  # orientação pós-golpe


def test_t6_enviar_duvida_registra_e_agradece(bot):
    assert bot.responder(U, "5") == [c.LISTA_DUVIDAS]
    r = bot.responder(U, "1")
    assert c.DUVIDAS["1"] in r[0]
    n = bot.store.db.execute("SELECT COUNT(*) FROM eventos WHERE evento='duvida_opcao'").fetchone()[0]
    assert n == 1


def test_duvida_escrita_pelo_usuario_e_registrada(bot):
    bot.responder(U, "5")
    assert bot.responder(U, "5") == [c.PEDE_TEXTO]
    assert bot.responder(U, "Como bloqueio um número?") == [c.AGRADECE]
    row = bot.store.db.execute("SELECT detalhe FROM eventos WHERE evento='duvida_livre'").fetchone()
    assert row[0] == "Como bloqueio um número?"


def test_duvida_escrita_pode_ser_cancelada_com_zero(bot):
    bot.responder(U, "5"); bot.responder(U, "5")
    assert bot.responder(U, "0") == [c.MENU]


def test_t7_zero_volta_ao_menu_em_qualquer_tela(bot):
    for caminho in (["1"], ["1", "1"], ["2"], ["3"], ["4"], ["5"], ["5", "1"]):
        for passo in caminho:
            bot.responder(U, passo)
        assert bot.responder(U, "0") == [c.MENU], caminho
        bot.estado.clear()


def test_t8_entrada_invalida_reapresenta_o_menu(bot):
    assert bot.responder(U, "banana") == [c.INVALIDA, c.MENU]
    assert bot.responder(U, "9") == [c.INVALIDA, c.MENU]


def test_entrada_invalida_dentro_da_lista_de_golpes_reapresenta_a_lista(bot):
    bot.responder(U, "1")
    assert bot.responder(U, "7") == [c.INVALIDA, c.LISTA_GOLPES]


def test_mensagem_vazia_ou_audio_nao_quebra(bot):
    assert bot.responder(U, "") == [c.INVALIDA, c.MENU]
    assert bot.responder(U, None) == [c.INVALIDA, c.MENU]


def test_aceita_numero_com_espacos_e_emoji_de_teclado(bot):
    assert bot.responder(U, "  2  ") == [c.MENSAGENS_SUSPEITAS]
    assert bot.responder(U, "4️⃣") == [c.DICAS]


def test_aceita_saudacoes_com_acento_e_maiusculas(bot):
    assert bot.responder(U, "Olá") == [c.MENU]
    assert bot.responder(U, "BOA TARDE") == [c.MENU]


def test_usuarios_diferentes_tem_conversas_independentes(bot):
    bot.responder("a", "1")
    assert bot.responder("b", "2") == [c.MENSAGENS_SUSPEITAS]


def test_telefone_nunca_e_gravado_no_banco(bot):
    bot.responder(U, "1")
    linhas = bot.store.db.execute("SELECT usuario, detalhe FROM eventos").fetchall()
    assert linhas and all(U not in str(l) for l in linhas)


def test_normalizar():
    assert normalizar(" Olá  Mundo ") == "ola mundo"


def test_todas_as_mensagens_cabem_no_limite_do_whatsapp():
    textos = [c.MENU, c.LISTA_GOLPES, c.MENSAGENS_SUSPEITAS, c.LIGACOES, c.DICAS, c.LISTA_DUVIDAS,
              *c.GOLPES.values(), *c.DUVIDAS.values()]
    assert all(len(t) < 4096 for t in textos)
