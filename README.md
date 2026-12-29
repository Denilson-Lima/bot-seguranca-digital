# Bot – Segurança Digital

Bot informativo para WhatsApp que ensina idosos a **reconhecer e evitar golpes digitais**
(falso parente, Pix, falso banco, prêmio falso, mensagens e ligações suspeitas).

Projeto da disciplina **Atividade Extensionista III – Tecnologia Aplicada à Inclusão Digital (Análise)**,
Bacharelado em Sistemas de Informação – UNINTER.
Aplicação: comunidade de idosos do bairro Centro, Gov. Newton Bello – MA.
ODS: **10** (Redução das desigualdades) e **16** (Paz, justiça e instituições eficazes).

**Autor:** Denilson da Silva de Lima (RU 4755425)

## Como funciona
O idoso envia "oi" e recebe um menu simples, escolhendo apenas por números:

```
1️⃣ Golpes mais comuns     2️⃣ Mensagens suspeitas     3️⃣ Golpes por ligação
4️⃣ Dicas de segurança     5️⃣ Enviar uma dúvida       0️⃣ Voltar ao menu
```

Princípios do Desenho Universal aplicados: menus curtos, linguagem simples, tolerância ao erro
(entrada inválida só reapresenta o menu) e informação fácil de perceber (emojis e frases curtas).

## Estrutura
```
src/bot/content.py      textos do bot (edite aqui para ampliar o conteúdo)
src/bot/engine.py       motor de conversa, independente de plataforma
src/bot/storage.py      registro anônimo de uso (SQLite, sem telefones)
src/bot/cli.py          simulador no terminal
src/bot/stats.py        relatório de uso para o trabalho
src/whatsapp_app.py     adaptador da WhatsApp Cloud API (webhook)
tests/                  testes automatizados (casos T1 a T8)
docs/                   plano de configuração, plano de testes, guia de implantação
```

## Executar
```bash
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements-dev.txt

# Conversar com o bot no terminal (sem WhatsApp)
PYTHONPATH=src python -m bot.cli        # Windows (PowerShell): $env:PYTHONPATH="src"; python -m bot.cli

# Rodar os testes
pytest
```
Para colocar no WhatsApp, siga o [guia de implantação](docs/GUIA_IMPLANTACAO_WHATSAPP.md).

## Gerenciamento do projeto
- Versões e ramos: [`CONTRIBUTING.md`](CONTRIBUTING.md) e [`docs/PLANO_GERENCIAMENTO_CONFIGURACAO.md`](docs/PLANO_GERENCIAMENTO_CONFIGURACAO.md)
- Qualidade: [`docs/TESTES.md`](docs/TESTES.md) (testes automáticos + testes de usabilidade com idosos)
- Histórico: [`CHANGELOG.md`](CHANGELOG.md)

## Privacidade
O bot **não grava o número de telefone**: guarda apenas um código irreversível para contar pessoas diferentes,
e as opções escolhidas e dúvidas enviadas. Segredos ficam no `.env`, que não é enviado ao GitHub.

## Aviso
O bot tem caráter **educativo**. Não substitui o atendimento do banco ou da polícia. Em caso de golpe,
ligue para o seu banco pelo número do cartão e registre um boletim de ocorrência.

## Licença
MIT. Veja [`LICENSE`](LICENSE).
