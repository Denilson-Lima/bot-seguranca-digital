# Plano de Testes (Qualidade)

## 1. Testes de funcionamento
Automáticos: `pytest` (arquivo `tests/test_engine.py`). Equivalem ao Quadro 2 do relatório.

| Caso | Entrada | Resultado esperado | Teste automático |
|---|---|---|---|
| T1 | Mensagem inicial | Menu com as cinco opções | `test_t1_...` |
| T2 | Opção 1 – Golpes mais comuns | Lista de golpes e detalhe do escolhido | `test_t2_...` |
| T3 | Opção 2 – Mensagens suspeitas | Sinais de mensagens fraudulentas | `test_t3_...` |
| T4 | Opção 3 – Golpes por ligação | Orientações sobre ligações | `test_t4_...` |
| T5 | Opção 4 – Dicas de segurança | Dicas e orientação pós-golpe | `test_t5_...` |
| T6 | Opção 5 – Enviar uma dúvida | Dúvida registrada e agradecimento | `test_t6_...` |
| T7 | Opção 0 em qualquer tela | Volta ao menu | `test_t7_...` |
| T8 | Entrada inválida | Aviso e menu novamente | `test_t8_...` |

Teste manual no celular (marque após executar com o WhatsApp real): percorrer T1 a T8 e anotar o resultado.

| Caso | Passou? (sim/não) | Observação |
|---|---|---|
| T1 | | |
| T2 | | |
| T3 | | |
| T4 | | |
| T5 | | |
| T6 | | |
| T7 | | |
| T8 | | |

## 2. Testes de usabilidade com idosos
**Como fazer:** entregar o contato do bot a cada idoso, explicar em uma frase para que serve e **observar sem ajudar**
por alguns minutos. Anotar onde a pessoa hesita. Depois, fazer as perguntas abaixo, de forma oral.

**Perguntas (respostas: sim / mais ou menos / não):**
1. Você entendeu as mensagens do bot?
2. Conseguiu escolher uma opção digitando o número?
3. Conseguiu voltar ao menu?
4. As letras e os textos estão fáceis de ler?
5. Depois de usar, você se sente mais seguro para reconhecer um golpe?
6. O que você mudaria ou gostaria que o bot explicasse?

**Ficha de registro (uma por pessoa, sem nome):**

| Nº | Idade aproximada | Já usava WhatsApp? | P1 | P2 | P3 | P4 | P5 | Comentário (P6) |
|---|---|---|---|---|---|---|---|---|
| 1 | | | | | | | | |
| 2 | | | | | | | | |

Guarde apenas respostas sem identificar a pessoa. Peça autorização verbal para usar os resultados no trabalho
acadêmico, explicando que não serão divulgados nomes.

## 3. Como obter os números do relatório
Depois do período de uso, na raiz do projeto: `PYTHONPATH=src python -m bot.stats`
(com a variável `BOT_DB_PATH` apontando para o banco do servidor). A saída informa quantas pessoas usaram,
as opções mais acessadas e as dúvidas registradas, que alimentam o Quadro 4 do trabalho.
