import glob, io, os, re
D = r"D:\Repositórios GitHub\SegundoCerebro\vault\09-Estudos-de-posts"

def achar(n):
    r = glob.glob(os.path.join(D, n + " *.md"))
    assert len(r) == 1, (n, r)
    return r[0]

def ler(p):
    return open(p, "rb").read().decode("utf-8")

def gravar(p, s):
    s = s.replace("\r\n", "\n").replace("\n", "\r\n")
    open(p, "wb").write(s.encode("utf-8"))

def troca_linha(txt, chave, novo):
    padrao = re.compile(r"^" + chave + r":.*$", re.M)
    assert padrao.search(txt), chave
    return padrao.sub(lambda m: novo, txt, count=1)

# 1) notas novas: CRLF e um link que não existe
for n in range(670, 680):
    p = achar(str(n))
    s = ler(p).replace("[[Versão própria]], estudar e reescrever do zero", "regra 'versão própria': estudar e reescrever do zero")
    gravar(p, s)

SEC_641 = """
## Vídeos do carrossel (18/12/2026)
Os 8 vídeos dos slides 1 a 8 foram baixados e lidos (fala e quadros). **Nenhum tem fala** (só música ou nada). Cada um é um recorte de @claudeai, com o selo "Simulated and shortened" (simulado e encurtado) no pé do quadro: **são simulações do recurso, não gravação de um uso real**. O que as folhas mostram a mais que o texto dos slides, com os pedidos em inglês exatamente como aparecem na tela:
- Capa: três widgets na tela inicial do iPhone (reunião "Budget review" com botão Join; placar retrô 4 x 2; cadastros "4,092", 9% à frente da semana passada) e o widget roxo "4 messages".
- Widget 1: pedido "Make a widget with my next meeting, what I need to know, and a join button" (Faça um widget com minha próxima reunião, o que preciso saber e um botão de entrar). Vídeo segue o fluxo: digitar o pedido, o Claude gera, "Add it to your Home Screen" (adicionar à tela inicial).
- Widget 2: "Make me a widget with the orders in my store's spreadsheet where I can ask questions about them". Tela Android com 12 pedidos hoje; toca em "Ask", digita a pergunta num campo "Store Orders" e a resposta aparece dentro do próprio widget (lista de produtos mais vendidos, ilegível em detalhe).
- Widget 3: "I want a widget that shows this week's signups from our database compared to last week" (aparece ao lado de "Make me a retro scoreboard widget to track my pickleball wins and losses", exemplo de uso não profissional).
- Widget 4: "Make me a white airmail widget with my unread email where I can tap to draft a reply".
- Widget 5: "Can you make a widget of the team chat messages I still need to reply to?" (4 mensagens, a mais antiga há 21 h).
- Widget 6: "Make me a widget that counts down to our January 14 launch and lists what's left: QA, the pricing page, and the press kit" (31 dias, calendário de pontos, 3 tarefas).
- Como criar: passos do iPhone (segurar a tela inicial, Editar, Adicionar widget, Claude); texto confirma atualização a cada 15 a 60 minutos e beta nos planos Pro, Max e Ultra (iOS 26.4+, Android 12+).
**Consequência para a nota:** os 6 pedidos "prontos" da isca WIDGET estão todos legíveis acima (em inglês) e nos slides (em português); a DM não traz nada de que o dono precise. Os vídeos não provam que o recurso funciona no plano Ultra do dono: o teste do 1º passo continua valendo. Estudo do carrossel agora **completo** (slides e vídeos).
"""

SEC_643 = """
## Vídeo do carrossel (18/12/2026)
Um vídeo (o do slide 2, sem fala) foi lido em 18/12/2026. É uma animação do painel "Grok Bot" (rótulos "Solana memes", "strict RM", "paper → live", "8% max size") cujo patrimônio sobe quadro a quadro: US$ 280,00 (+0%), 283,51, 306,33, 364,41 (1,36x), 769,38 (2,75x), 1.466,80 (5,24x), 2.079,81 (7,43x), 3.169,47 (11,37x, +1.032%) e **3.420,43 (12,22x, +1.122%, 26 vitórias e 11 derrotas)**, com um alerta de "$DOOD stopped, -6%, hard stop, no averaging down, -$37".
**Correção ao texto acima:** o print "com 0%" era só o primeiro quadro da animação; o final do vídeo mostra o patrimônio em US$ 3.420,43, perto da manchete de US$ 3.412. A conclusão não muda: continua **sem prova independente** (tela feita pelo próprio autor, sem extrato, sem corretora, com o rótulo ambíguo "paper → live", em memecoins) e o post é isca de trading (KG28). Veredito mantido: DESCARTAR.
"""

SEC_644 = """
## Vídeos do carrossel (18/12/2026)
Quatro vídeos dos slides (1, 5, 7 e 9) foram lidos com fala e quadros. Os três primeiros são recortes dos vídeos originais de Adam Mosseri, com legenda em português posta pelo autor do carrossel; o quarto é a arte do curso.
- **Slide 1, pergunta:** a mensagem do direct, em inglês, diz "Hi Adam. I have a question! Do you get penalized for using apps like capcut ai, templify, or the captions app?". Fala de Mosseri em inglês (6 s): se você usa um app que não é o Instagram ou o Edits para fazer um vídeo e posta, será penalizado por isso? (**Edits** é o aplicativo de edição do próprio Instagram.) Este recorte termina na pergunta: **a resposta sobre a marca d'água não está nele**, então essa parte continua só pelo texto do carrossel (a conferir).
- **Slide 5, intervalo entre posts:** Mosseri diz que as pessoas se preocupam demais com o horário do post, que isso não afeta tanto o alcance; se quiser otimizar, esperar só se tiverem passado **poucas horas**; se passou **meio dia ou um dia**, pode postar o segundo, porque para o sistema de ranqueamento são **dois eventos independentes**, e um não interfere no outro; só cuidar para quem segue não se sentir bombardeado, o que às vezes dá menos engajamento e, portanto, menos alcance. **Ajuste ao texto acima:** a fala é "meio dia ou um dia", mais cautelosa que o "depois de meio dia já dá" do carrossel.
- **Slide 7, dois Reels iguais:** Mosseri diz que há vários motivos; um é "um grau de sorte", o sistema tem acaso, "a gente não gosta disso e tenta reduzir, mas é uma coisa que às vezes acontece". O vídeo termina aí; a parte do "dia em que você posta" não está nele.
- **Slide 9, venda:** arte natalina "Oferta vitalícia de Natal" com cinco capas de curso (legíveis: "Códigos Virais", "Edição Viral com Claude", "Edição Viral", "Carrossel Viral", "chat viral I.A."), texto "Aprenda no Código Viral: 3 horas com a Bíblia do Instagram", 12x de R$ 19,97 e "O link tá na bio". Sem fala.
**Consequência:** as regras 2 e 3 do carrossel têm base em fala original de Mosseri (fonte primária parcial: os vídeos estão no Instagram dele, o link original não foi aberto). A regra 1 (marca d'água) segue sem a fala original. O 1º passo (intervalo mínimo de 12 h entre Reels) pode ser mantido, com a leitura "pelo menos meio dia, de preferência mais".
"""

SEC_651 = """
## Vídeo (18/12/2026)
Vídeo de 56 s baixado e lido: fala em português e duas folhas de quadros (um homem de camiseta preta, fone no pescoço, num escritório com parede de post-its amarelos e rosa; legendas em amarelo). Resumo fiel:
- "Quem é profissional de tecnologia na Europa viu que o mercado é muito mais sofisticado, mas também paga muito bem." Afirma que há **mais de 300 mil vagas** abertas na Europa agora, que "provavelmente não vão fechar até o fim do ano" e que "essa é a temporada de contratação" (sem fonte; a conferir).
- Convida a clicar e **agendar uma sessão estratégica de carreira em tecnologia, totalmente gratuita**, para mostrar como já ajudaram profissionais a vir do Brasil ou a escalar a carreira na Europa, "aumentando 30%, 40%, 50% o salário" (promessa sem prova).
- Se não está recebendo vagas no LinkedIn, o inbox está parado ou não passa em processos seletivos, o problema estaria no posicionamento, no currículo, no LinkedIn ou na entrevista; a sessão identifica e ajusta.
- Urgência: "vagas limitadas até o final do mês"; a sessão "é gratuita e vai voltar a ser paga".
Nenhuma ferramenta, link, empresa, preço ou dado sobre a Holanda aparece na fala nem nos quadros; o link da sessão estaria na bio (não aberto).
**Consequência:** a transcrição não trouxe nada concreto sobre vistos nem sobre o mercado holandês, como a nota previa; a revisão de 30/12/2026 fica dispensada. Alertas acrescentados: urgência artificial ("vai voltar a ser paga"), número de vagas sem fonte e promessa de aumento de salário sem prova. Para vagas reais da Holanda, a fonte é a própria busca de vagas da Carreira, não este perfil.
"""

def apendar(n, sec, edits):
    p = achar(n)
    s = ler(p).replace("\r\n", "\n")
    for chave, novo in edits:
        s = troca_linha(s, chave, novo)
    s = s.rstrip("\n") + "\n" + sec
    gravar(p, s)

apendar("641", SEC_641, [("estudo", 'estudo: completo (legenda, os 9 slides e os 8 vídeos dos slides lidos em 18/12/2026; vídeos sem fala, são simulações de @claudeai)')])
apendar("643", SEC_643, [("estudo", 'estudo: completo (legenda, os 4 slides e o vídeo do slide 2 lidos em 18/12/2026; vídeo sem fala)')])
apendar("644", SEC_644, [("estudo", 'estudo: completo (legenda, os 9 slides e 4 vídeos lidos em 18/12/2026, com a fala original de Mosseri em inglês; resposta da marca d\'água não está nos recortes)')])
apendar("651", SEC_651, [
    ("formato", 'formato: "vídeo (Reel/post de vídeo único); legenda e capa na página pública de incorporação; em 18/12/2026 também fala transcrita e 2 folhas de quadros"'),
    ("veredito", 'veredito: "DESCARTAR (captação de sessão gratuita sem conteúdo verificável; a fala confirma: 300 mil vagas e aumento de 30 a 50% sem fonte, urgência artificial)"'),
    ("estudo", 'estudo: completo (legenda, capa, fala e 2 folhas de quadros lidos em 18/12/2026)'),
])
print("ok")
