# Plano de Gerenciamento de Configuração

Projeto: **Bot – Segurança Digital** (Atividade Extensionista III – Tecnologia Aplicada à Inclusão Digital)
Responsável: Denilson da Silva de Lima

## 1. Itens de configuração
| Item | Local | Observação |
|---|---|---|
| Motor de conversa | `src/bot/engine.py` | Lógica do menu, independente de plataforma |
| Conteúdo educativo | `src/bot/content.py` | Textos mostrados aos idosos |
| Registro anônimo | `src/bot/storage.py` | Sem telefones (apenas código irreversível) |
| Adaptador WhatsApp | `src/whatsapp_app.py` | Webhook da API oficial |
| Testes | `tests/` | Casos T1 a T8 e extras |
| Documentação | `README.md`, `docs/`, `CHANGELOG.md` | |
| Segredos | `.env` | **Nunca** versionado (listado no `.gitignore`) |

## 2. Controle de versões (Git/GitHub)
- **Ramos:** `main` (versões estáveis), `develop` (integração) e ramos curtos `feature/*` e `fix/*`.
- **Fluxo:** criar ramo → alterar → rodar `pytest` → commit → integrar em `develop` → testar → integrar em `main` e criar tag.
- **Commits:** formato `tipo: descrição` (feat, fix, docs, test, chore), um assunto por commit.
- **Versionamento:** numeração `MAIOR.MENOR.CORREÇÃO`.
  - `v1.0.0`: bot modelado e simulado (Atividade II).
  - `v2.0.0`: bot evoluído e implantado (Atividade III).
  - Ajustes pequenos após os testes com idosos: `v2.0.1`, `v2.1.0`.
- **Integração contínua:** o GitHub Actions roda `pytest` a cada envio (`.github/workflows/tests.yml`).

## 3. Controle de mudanças
1. Toda mudança nasce de uma necessidade (erro encontrado, dúvida de idoso, sugestão nos testes de usabilidade).
2. A mudança é registrada em uma *issue* do GitHub (ou anotada no `CHANGELOG.md`).
3. É implementada em ramo próprio e testada.
4. Só entra no `main` com todos os testes passando.
5. Se uma versão causar problema, volta-se à tag anterior.

## 4. Gestão de segredos e privacidade
- Tokens e chaves ficam apenas no `.env` ou nas variáveis de ambiente da hospedagem.
- O telefone do usuário **não é gravado**: usa-se um código (hash SHA-256 com sal) apenas para contar pessoas diferentes.
- Orienta-se o usuário a não digitar senhas, cartão ou CPF ao escrever uma dúvida.
- Os registros ficam em `data/bot.db`, que não é enviado ao GitHub.

## 5. Papéis
| Papel | Pessoa |
|---|---|
| Desenvolvimento, testes, implantação e documentação | Denilson da Silva de Lima |
| Usuários testadores | Idosos da comunidade do bairro Centro, Gov. Newton Bello - MA |
