"""Textos do bot.

Todo o conteúdo mostrado ao usuário fica neste arquivo, separado da lógica.
Assim, qualquer pessoa pode corrigir ou ampliar as orientações sem mexer no código.
Regras de escrita (público idoso): frases curtas, palavras do dia a dia e
uma ideia por mensagem.
"""

VOLTAR = "0️⃣ Voltar ao menu"

MENU = (
    "Bot Segurança Digital 🤖\n\n"
    "Olá! Seja bem-vindo.\n\n"
    "Escolha uma opção:\n"
    "1️⃣ Golpes mais comuns\n"
    "2️⃣ Mensagens suspeitas\n"
    "3️⃣ Golpes por ligação\n"
    "4️⃣ Dicas de segurança\n"
    "5️⃣ Enviar uma dúvida\n\n"
    "Digite apenas o número."
)

INVALIDA = "Não entendi 😊\nDigite apenas o número de uma das opções."

LISTA_GOLPES = (
    "⚠️ Golpes mais comuns contra idosos:\n\n"
    "1️⃣ Golpe do falso parente\n"
    "2️⃣ Golpe do Pix\n"
    "3️⃣ Golpe do falso banco\n"
    "4️⃣ Golpe do prêmio falso\n\n"
    "Digite o número para saber mais\n"
    "ou 0️⃣ para voltar ao menu."
)

# Chave -> texto. Cada golpe segue o mesmo formato: o que é, o que fazer, e se já caiu.
GOLPES = {
    "1": (
        "🚨 Golpe do falso parente\n\n"
        "Uma mensagem chega de um número novo. A pessoa diz ser seu filho, neto "
        "ou outro parente e pede dinheiro com urgência.\n\n"
        "✅ O que fazer:\n"
        "• Ligue para o número antigo do parente\n"
        "• Ou ligue para outro familiar e confirme\n"
        "• Não envie dinheiro sem confirmar\n\n"
        "Se já enviou dinheiro, veja a opção 4 do menu (dicas de segurança).\n\n"
        + VOLTAR
    ),
    "2": (
        "🚨 Golpe do Pix\n\n"
        "O golpista pede um Pix para \"liberar\" um prêmio, um empréstimo ou um "
        "benefício. Ou diz que fez um Pix por engano e pede para você devolver.\n\n"
        "✅ O que fazer:\n"
        "• Nunca faça Pix para receber algo\n"
        "• Antes de confirmar, leia o nome de quem vai receber\n"
        "• Se receber um Pix por engano, não devolva por conta própria. "
        "Fale com o seu banco\n\n"
        + VOLTAR
    ),
    "3": (
        "🚨 Golpe do falso banco\n\n"
        "Alguém liga ou manda mensagem dizendo ser do banco. Fala de compra "
        "suspeita ou conta bloqueada. Pede senha, código ou que você instale "
        "um aplicativo. Às vezes diz que um motoboy vai buscar seu cartão.\n\n"
        "✅ O que fazer:\n"
        "• O banco NUNCA pede sua senha nem códigos que chegam por mensagem\n"
        "• O banco NUNCA busca cartão na sua casa\n"
        "• Desligue e ligue para o número que está atrás do seu cartão\n\n"
        + VOLTAR
    ),
    "4": (
        "🚨 Golpe do prêmio falso\n\n"
        "Chega uma mensagem dizendo que você ganhou um prêmio ou sorteio. Para "
        "receber, pedem uma taxa ou seus dados.\n\n"
        "✅ O que fazer:\n"
        "• Ninguém ganha prêmio de sorteio em que não participou\n"
        "• Não pague taxa para receber prêmio\n"
        "• Não clique no link e não passe seus dados\n\n"
        + VOLTAR
    ),
}

MENSAGENS_SUSPEITAS = (
    "📱 Mensagens suspeitas geralmente:\n\n"
    "❌ Pedem dinheiro com urgência\n"
    "❌ Contêm links estranhos\n"
    "❌ Têm erros de português\n"
    "❌ Pedem códigos ou senhas\n"
    "❌ Vêm de um número que você não conhece\n\n"
    "✅ Nunca clique em links desconhecidos.\n"
    "✅ Na dúvida, mostre a mensagem para alguém de confiança.\n\n"
    + VOLTAR
)

LIGACOES = (
    "📞 Golpes por ligação\n\n"
    "Desconfie quando a pessoa:\n"
    "❌ Diz que é do banco, da polícia ou do INSS\n"
    "❌ Pede senha, códigos ou cartão\n"
    "❌ Fala com pressa e pede segredo\n"
    "❌ Pede para você ficar na linha\n\n"
    "✅ Pode desligar. Não é falta de educação.\n"
    "✅ Ligue você mesmo para o número oficial.\n"
    "✅ Órgãos públicos não pedem dinheiro por ligação para liberar benefício.\n\n"
    + VOLTAR
)

DICAS = (
    "🔒 Dicas de segurança digital:\n\n"
    "✅ Não compartilhe senhas\n"
    "✅ Ative a confirmação em duas etapas\n"
    "✅ Desconfie de urgência\n"
    "✅ Peça ajuda se tiver dúvida\n\n"
    "Segurança vem em primeiro lugar!\n\n"
    "Se você já caiu em um golpe:\n"
    "1. Ligue agora para o seu banco, pelo número do cartão\n"
    "2. Conte o que aconteceu e peça ajuda para bloquear\n"
    "3. Procure a delegacia e registre um boletim de ocorrência\n"
    "4. Avise sua família. Isso acontece com muita gente e a culpa não é sua\n\n"
    + VOLTAR
)

LISTA_DUVIDAS = (
    "❓ Qual é a sua maior dúvida?\n\n"
    "1️⃣ Tenho medo de usar Pix\n"
    "2️⃣ Recebo mensagens estranhas\n"
    "3️⃣ Recebo muitas ligações\n"
    "4️⃣ Não sei identificar golpes\n"
    "5️⃣ Outra dúvida\n\n"
    "0️⃣ Voltar ao menu"
)

# Resposta curta para cada dúvida pré-definida (a dúvida também é registrada).
DUVIDAS = {
    "1": (
        "Ter cuidado com o Pix é bom. Ele é seguro quando você confere os dados.\n\n"
        "✅ Leia o nome de quem vai receber antes de confirmar\n"
        "✅ Nunca faça Pix para receber dinheiro ou prêmio\n"
        "✅ Se não tiver certeza, peça a alguém de confiança para olhar com você"
    ),
    "2": (
        "Se chegou uma mensagem estranha:\n\n"
        "✅ Não clique em links\n"
        "✅ Não responda\n"
        "✅ Use a opção Bloquear e denunciar do próprio WhatsApp\n"
        "✅ Mostre para alguém de confiança"
    ),
    "3": (
        "Para muitas ligações:\n\n"
        "✅ Não atenda números que você não conhece\n"
        "✅ Nunca passe senha ou códigos por telefone\n"
        "✅ Peça a um familiar para ajudar a bloquear os números"
    ),
    "4": (
        "Três sinais de golpe:\n\n"
        "1️⃣ Pressa: \"faça agora!\"\n"
        "2️⃣ Pedido de dinheiro, senha ou código\n"
        "3️⃣ Contato de alguém que você não conhece\n\n"
        "Se houver um desses sinais, pare e confirme com alguém de confiança."
    ),
}

PEDE_TEXTO = (
    "✍️ Escreva sua dúvida em uma mensagem.\n\n"
    "Importante: não escreva senhas, números de cartão nem CPF.\n\n"
    "Para cancelar, digite 0️⃣."
)

AGRADECE = (
    "Obrigado pela sua resposta 😊\n\n"
    "Sua dúvida foi registrada para ajudar a melhorar as orientações do bot.\n\n"
    + VOLTAR
)
