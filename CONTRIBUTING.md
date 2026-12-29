# Como contribuir e como o projeto é gerenciado

Estas regras formam o **plano de gerenciamento de configuração** do projeto.
Veja o documento completo em [`docs/PLANO_GERENCIAMENTO_CONFIGURACAO.md`](docs/PLANO_GERENCIAMENTO_CONFIGURACAO.md).

## Resumo
1. O ramo `main` guarda apenas versões testadas e prontas para uso.
2. Cada melhoria ou correção é feita em um ramo próprio (`feature/nome` ou `fix/nome`).
3. Antes de ir para o `main`, rode `pytest`. Todos os testes devem passar.
4. Cada alteração é registrada em um commit com mensagem clara, no formato `tipo: descrição`
   (`feat`, `fix`, `docs`, `test`, `chore`). Exemplo: `feat: adiciona orientação sobre golpe do Pix`.
5. Versões entregues à comunidade recebem uma tag (`v1.0.0`, `v2.0.0`...) e uma linha no `CHANGELOG.md`.

## Como corrigir ou ampliar o conteúdo
Todos os textos estão em `src/bot/content.py`. Mantenha frases curtas e palavras simples.
Depois de editar, rode `pytest` para confirmar que nada quebrou.
