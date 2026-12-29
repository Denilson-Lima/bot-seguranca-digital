# Guia de implantação no WhatsApp

O bot usa a **WhatsApp Cloud API**, a API oficial da Meta. A tela do painel da Meta muda com frequência:
se algum nome de menu estiver diferente, siga a documentação oficial em
<https://developers.facebook.com/docs/whatsapp/cloud-api>.

## Visão geral
Idoso envia mensagem no WhatsApp → Meta chama o seu servidor (`/webhook`) → o bot responde pela API.
Por isso o servidor precisa ter um endereço público com HTTPS.

## Passo a passo
1. **Conta e app na Meta:** crie uma conta em *Meta for Developers*, crie um app do tipo "Business" e
   adicione o produto **WhatsApp**.
2. **Número de teste:** o painel oferece um número de teste gratuito. Nele, só é possível enviar mensagens para
   um número pequeno de destinatários cadastrados previamente (use para testar com você e familiares).
   Para atender a comunidade toda, registre e verifique um número próprio (chip dedicado ao projeto).
3. **Anote os dados:** *Phone Number ID*, *token de acesso* e *App Secret* (Configurações do app → Básico).
   Para uso contínuo, gere um token permanente (usuário do sistema), pois o token temporário expira em poucas horas.
4. **Hospede o servidor:** em qualquer hospedagem que rode Python (por exemplo Render, Railway ou PythonAnywhere):
   ```bash
   pip install -r requirements.txt
   gunicorn --chdir src whatsapp_app:app
   ```
   Configure as variáveis de ambiente do arquivo `.env.example` no painel da hospedagem.
   Em hospedagens com disco temporário, o arquivo `data/bot.db` pode ser apagado a cada reinício:
   use um disco persistente ou baixe os registros periodicamente.
5. **Configure o webhook** no painel da Meta (WhatsApp → Configuração):
   - URL de retorno: `https://SEU-ENDERECO/webhook`
   - Token de verificação: o mesmo valor de `WHATSAPP_VERIFY_TOKEN`
   - Assine o campo **messages**.
6. **Teste:** envie "oi" ao número do bot. O menu deve aparecer.
7. **Para testar localmente antes** (sem WhatsApp): `PYTHONPATH=src python -m bot.cli`.

## Divulgação para os idosos
- Imprima um cartaz ou cartão com o **nome do bot, o número de telefone e um QR Code** (link `https://wa.me/55DDDNUMERO`).
- Faça um encontro presencial curto: mostre como salvar o contato e como digitar "oi".
- Avise que o bot **nunca** pedirá senha, dinheiro ou dados pessoais.

## Alternativa
Se o cadastro na Meta for um impedimento, o motor (`src/bot/engine.py`) é independente de plataforma e pode ser
ligado a outro canal, como o Telegram, escrevendo apenas um novo adaptador.

## Problemas comuns
| Sintoma | Causa provável |
|---|---|
| Meta não valida o webhook | `WHATSAPP_VERIFY_TOKEN` diferente do digitado no painel, ou servidor sem HTTPS |
| Bot não responde | Token expirado, Phone Number ID errado ou campo *messages* não assinado |
| Erro 403 no webhook | `WHATSAPP_APP_SECRET` incorreto |
| Destinatário não recebe (número de teste) | Número não cadastrado como destinatário de teste |
