#!/usr/bin/env python3
"""Monta os 8 carrosséis (Instagram 4:5) do vídeo 11:
"Você trabalha muito e não cresce? O problema pode não ser esforço" (YouTube VH8haAtUToA).

Cada carrossel = uma ideia do vídeo. Uso:
  python3 carrosseis/2026-12_video11/montar.py
  for d in carrosseis/2026-12_video11/c*/; do node carrosseis/gerar.js "$d"; done
"""
from pathlib import Path

BASE = Path(__file__).parent
CSS = "../../modelo/dmais.css"
LOGO = "../../modelo/marca/circulo.png"
ARRASTE = ('<span class="arraste">Arraste <svg width="60" height="16" viewBox="0 0 60 16">'
           '<path d="M0 8h57M50 1l7 7-7 7" fill="none" stroke="#151515" stroke-width="2"/></svg></span>')
SETA = ('<div class="seta"><svg width="30" height="30" viewBox="0 0 30 30"><path d="M11 5l10 10-10 10" '
        'fill="none" stroke="#151515" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg></div>')
VIDEO = '<span>Vídeo completo no YouTube · link na bio</span>'
SEGUIR = ('<div class="cta mt-s"><div><div class="t">Segue a Desenvolve Mais</div>'
          '<div class="s">Uma ideia por semana para trabalhar com direção, não no automático</div></div>' + SETA + '</div>')

VIDEO_LI = '<span>Vídeo completo no YouTube · link no primeiro comentário</span>'
SEGUIR_LI = ('<div class="cta mt-s"><div><div class="t">Me segue aqui no LinkedIn</div>'
             '<div class="s">Uma ideia por semana para trabalhar com direção, não no automático</div></div>' + SETA + '</div>')


def lista(itens, cls="lista"):
    return f'<div class="{cls}">' + "".join(
        f'<div class="card"><span class="n">{i:02d}</span><p>{t}</p></div>' for i, t in enumerate(itens, 1)) + '</div>'


def exercicio(n, texto, linhas=2):
    return ('<div class="lista exercicio"><div class="card"><div style="display:flex;gap:28px">'
            f'<span class="n">{n:02d}</span><p>{texto}</p></div>' + '<div class="linha"></div>' * linhas + '</div></div>')


def eco(frases):
    return '<div class="eco cresce mt-m">' + "".join(f"<p>{f}</p>" for f in frases) + '</div>'


def contraste(a_rot, a_txt, b_rot, b_txt, tam=50):
    return ('<div class="cards c2 cresce mt-l" style="align-items:stretch">'
            f'<div class="card card-gigante"><div class="leg" style="margin:0 0 auto">{a_rot}</div>'
            f'<div class="tit" style="font-size:{tam}px">{a_txt}</div></div>'
            '<div class="card card-gigante" style="background:var(--tinta);color:#fff">'
            f'<div class="leg" style="margin:0 0 auto;color:#BDBDBD">{b_rot}</div>'
            f'<div class="tit" style="font-size:{tam}px">{b_txt}</div></div></div>')


def montar(pasta, titulo, tema, slides):
    n = len(slides)
    html = [f'<!doctype html>\n<html lang="pt-BR">\n<head>\n<meta charset="utf-8">\n<title>D+ · {titulo}</title>\n'
            f'<link rel="stylesheet" href="{CSS}">\n</head>\n<body>\n'
            f'<!-- Carrossel D+ (Instagram 4:5) a partir do vídeo 11: "Você trabalha muito e não cresce?" -->\n'
            '<main class="carrossel">\n']
    for i, (corpo, rodape) in enumerate(slides, 1):
        html.append(
            f'<section class="slide r45">\n<div class="topo"><div class="esq"><span class="assina">'
            f'<img src="{LOGO}" alt="">Desenvolve Mais</span><span class="div"></span><span>{tema}</span></div>'
            f'<span class="pag">{i:02d}/{n:02d}</span></div>\n{corpo}\n<div class="rodape">{rodape}</div>\n</section>\n')
    html.append('</main>\n</body>\n</html>\n')
    d = BASE / pasta
    d.mkdir(exist_ok=True)
    (d / "carrossel.html").write_text("".join(html), encoding="utf-8")
    # Versão LinkedIn: sem "link na bio" (o link do YouTube vai no 1º comentário) e CTA para seguir o perfil pessoal
    li = "".join(html).replace(VIDEO, VIDEO_LI).replace(SEGUIR, SEGUIR_LI)
    (d / "carrossel-linkedin.html").write_text(li, encoding="utf-8")
    print("ok", pasta, n, "slides")


# ---------------------------------------------------------------- C1
montar("c1_ocupado-nao-e-crescer", "Ocupado não é crescer", "Carreira", [
    ('<div class="kicker mt-l">Pensa no seu dia de ontem</div>'
     '<h1 class="titulo titulo-capa">Você trabalhou o dia inteiro. O que isso construiu?</h1>'
     '<div class="destaque cresce mt-m"><div class="rotulo">Fim de expediente</div>'
     '<div class="frase" style="font-size:76px">“Hoje eu trabalhei pra caramba.”</div>'
     '<div class="apoio" style="font-size:36px">Tá. E o que ficou?</div></div>',
     '<span>Faça o teste no slide 4</span>' + ARRASTE),
    ('<div class="kicker mt-l">Presta atenção</div>'
     '<h2 class="titulo">Tem três coisas que parecem iguais. Não são.</h2>'
     '<div class="cards c3 cresce mt-l" style="grid-template-rows:1fr">'
     '<div class="card card-gigante"><div class="num">1</div><div class="tit" style="font-size:40px;margin-top:18px">Estar ocupado</div></div>'
     '<div class="card card-gigante"><div class="num">2</div><div class="tit" style="font-size:40px;margin-top:18px">Entregar resultado</div></div>'
     '<div class="card card-gigante" style="background:var(--tinta);color:#fff"><div class="num" style="color:var(--acento)">3</div>'
     '<div class="tit" style="font-size:40px;margin-top:18px">Esse resultado fazer você crescer</div></div></div>',
     '<span class="regancho">Muita gente vive só na primeira</span>'),
    ('<div class="kicker mt-l">A número 1</div>'
     '<h2 class="titulo">O dia inteiro resolvendo bucha.</h2>' +
     eco(["resolve isso aqui rapidinho", "apaga esse incêndio", "é urgente", "só mais essa", "e o que ficou?"]),
     '<span>Cansaço não é prova de avanço</span>'),
    ('<div class="kicker mt-l">O teste do fim do dia</div>'
     '<h2 class="titulo">Hoje eu…</h2>' +
     '<div class="mt-m">' + lista(["Desenvolvi uma competência nova?", "Assumi uma responsabilidade nova?",
                                    "Aumentei a minha capacidade profissional?", "Criei alguma oportunidade?"]) + '</div>',
     '<span class="regancho">Se a resposta foi não para todas</span>'),
    ('<div class="destaque cresce mt-l"><div class="rotulo">Então…</div>'
     '<div class="frase" style="font-size:96px">Você passou mais um dia <em>apagando incêndio.</em></div>'
     '<div class="apoio">E amanhã tem outro.</div></div>',
     '<span>Mas calma: nem sempre a culpa é sua</span>' + ARRASTE),
    ('<div class="kicker mt-l">Antes que alguém entenda errado</div>'
     '<h2 class="titulo">Eu sei que nem sempre você escolheu estar aí.</h2>'
     '<p class="corpo">Tem empresa com estrutura ruim, excesso de trabalho, pouca oportunidade e <strong>nenhum reconhecimento</strong>. Eu sei disso, tá?</p>'
     '<div class="destaque claro cresce mt-l"><div class="rotulo">Mesmo assim</div>'
     '<div class="frase" style="font-size:60px">Dentro da realidade que você tem, vale a pena fazer essa análise.</div></div>',
     '<span class="regancho">O que eu quero que você leve daqui</span>'),
    ('<div class="kicker mt-l">Grava isso</div>'
     '<div class="citacao mt-s"><p style="font-size:64px">“Estar muito ocupado não significa estar avançando.”</p></div>'
     '<div class="escada cresce mt-l">'
     '<div style="height:40%"><div class="tit">Ocupado</div><div class="leg">cansa</div></div>'
     '<div style="height:65%"><div class="tit">Resultado</div><div class="leg">paga a conta</div></div>'
     '<div style="height:100%"><div class="tit">Crescimento</div><div class="leg">muda o seu próximo passo</div></div></div>',
     '<span>Salve para fazer o teste hoje à noite</span>'),
    ('<div class="kicker mt-l">Hoje, no fim do dia</div>'
     '<h2 class="titulo">Responda as 4 perguntas do slide 4.</h2>'
     '<p class="corpo">E manda para aquela pessoa que vive dizendo <strong>“não parei um minuto hoje”</strong>.</p>'
     '<div class="destaque cresce mt-m"><div class="rotulo">A pergunta</div>'
     '<div class="frase" style="font-size:62px">O que o seu esforço de hoje <em>construiu</em> para a sua vida?</div></div>' + SEGUIR,
     VIDEO),
])

# ---------------------------------------------------------------- C2
montar("c2_chama-ele", "O cara que todo mundo chama", "Carreira", [
    ('<div class="kicker mt-l">Carreira</div>'
     '<h1 class="titulo titulo-capa">Ser insubstituível pode ser o que te impede de crescer.</h1>'
     '<div class="destaque cresce mt-m"><div class="rotulo">Na sua empresa tem um</div>'
     '<div class="gigante" style="font-size:150px">“Chama <em style="font-style:normal;color:var(--acento)">ele.</em>”</div></div>',
     '<span>Talvez seja você</span>' + ARRASTE),
    ('<div class="kicker mt-l">A cena</div>'
     '<h2 class="titulo">Todo mundo conhece esse cara.</h2>' +
     eco(["O equipamento parou? Chama ele.", "O cliente reclamou? Chama ele.", "Ninguém resolve? Chama ele.",
          "Deu ruim de novo? Chama ele.", "Promover ele? E quem fica?"]),
     '<span class="regancho">Agora presta atenção no que acontece</span>'),
    ('<div class="kicker mt-l">O que acontece</div>'
     '<h2 class="titulo">Ele fica cada vez mais importante.</h2>'
     '<p class="corpo">Tão importante na operação que ninguém nem pensa em tirar ele dali, ou em <strong>preparar outra pessoa</strong> para ele um dia crescer e fazer outra coisa.</p>'
     '<div class="destaque cresce mt-l"><div class="rotulo">O paradoxo</div>'
     '<div class="frase" style="font-size:72px">Quanto mais ele resolve, <em>mais preso fica.</em></div></div>',
     '<span class="regancho">Mas não é o que parece</span>'),
    ('<div class="kicker mt-l">Antes que alguém entenda errado</div>'
     '<div class="destaque claro cresce mt-s"><div class="rotulo">Duas coisas</div>'
     '<div class="frase" style="font-size:66px">Não é a empresa fazendo isso de propósito.</div>'
     '<div class="frase mt-m" style="font-size:66px">E ser o melhor no que você faz <em>não é o problema.</em></div></div>',
     '<span class="regancho">O problema é outro</span>'),
    ('<div class="kicker mt-l">Grava isso</div>'
     '<h2 class="titulo">Tem uma diferença enorme entre…</h2>' +
     contraste("Ser importante porque", "resolve tudo pessoalmente.",
               "Ser reconhecido porque", 'cria resultados que <span style="color:var(--acento)">continuam sem você.</span>'),
     '<span>Isso vale muito para quem quer liderar</span>'),
    ('<div class="kicker mt-l">Para liderar</div>'
     '<h2 class="titulo">Um bom técnico resolve o problema. Para liderar, precisa de outras coisas.</h2>'
     '<div class="chips mt-l" style="gap:16px">'
     '<span>orientar pessoas</span><span>organizar processos</span><span>desenvolver a equipe</span>'
     '<span>organizar prioridades</span><span class="escuro">são competências diferentes</span></div>',
     '<span class="regancho">E aqui está a virada</span>'),
    ('<div class="destaque cresce mt-l"><div class="rotulo">A virada</div>'
     '<div class="frase" style="font-size:70px">O seu próximo passo pode não depender de saber <em>mais</em> da sua função.</div>'
     '<div class="apoio">Pode depender de comunicação, relacionamento, liderança, tomada de decisão e de encarar conflito.</div></div>',
     '<span>Isso não se resolve só “tendo mais atitude”</span>' + ARRASTE),
    ('<div class="kicker mt-l">Pensa comigo</div>'
     '<h2 class="titulo">Se você tirasse 30 dias de férias amanhã, o que ia parar?</h2>'
     '<p class="corpo">Se a resposta for “tudo”, você não está só sendo importante. Talvez esteja <strong>preso</strong>.</p>'
     '<div class="mt-m"><span class="comenta">Manda para o <b>“chama ele”</b> da sua empresa</span></div>'
     '<div style="flex:1"></div>' + SEGUIR,
     VIDEO),
])

# ---------------------------------------------------------------- C3
montar("c3_laranjas", "A história das laranjas", "Uma história", [
    ('<div class="kicker mt-l">Uma história antiga do meio empresarial</div>'
     '<h1 class="titulo titulo-capa">“Por que ele foi promovido e eu não?”</h1>'
     '<div class="destaque cresce mt-m"><div class="rotulo">A resposta do chefe</div>'
     '<div class="frase" style="font-size:80px">Veio de um <em>vendedor de laranjas.</em></div></div>',
     '<span>Leia até o fim</span>' + ARRASTE),
    ('<div class="kicker mt-l">Começa assim</div>'
     '<h2 class="titulo">Um funcionário reclama da promoção do colega novato.</h2>'
     '<p class="corpo">O chefe, um homem sábio, não responde de bate-pronto. Olha para a rua, vê um vendedor de laranjas e diz:</p>'
     '<div class="destaque cresce mt-m"><div class="rotulo">O pedido</div>'
     '<div class="frase" style="font-size:66px">“Faz um favor: vai lá e descobre quanto está a laranja.”</div></div>',
     '<span class="regancho">Ele foi</span>'),
    ('<div class="kicker mt-l">Minutos depois</div>'
     '<div class="destaque claro mt-s" style="height:330px"><div class="rotulo">O funcionário</div>'
     '<div class="frase" style="font-size:60px">“Chefe, a dúzia custa tanto.”</div></div>'
     '<div class="destaque cresce mt-s"><div class="rotulo">O chefe</div>'
     '<div class="frase" style="font-size:60px">“E se a gente comprar em quantidade, <em>tem desconto?</em>”</div></div>',
     '<span class="regancho">Ele não sabia</span>'),
    ('<div class="kicker mt-l">Lá vai ele de novo</div>'
     '<h2 class="titulo">Atravessa a rua, pergunta, volta com o desconto.</h2>'
     '<p class="corpo">E o chefe: <strong>“E se for uma quantidade ainda maior?”</strong> Lá vai ele de novo.</p>'
     '<div class="destaque cresce mt-m"><div class="rotulo">Resumindo</div>'
     '<div class="frase" style="font-size:66px">Foi reclamar de promoção e virou <em>pesquisador de preço de laranja.</em></div></div>',
     '<span class="regancho">Aí o chefe chamou o promovido</span>'),
    ('<div class="kicker mt-l">O mesmo pedido</div>'
     '<h2 class="titulo">“Vai lá e descobre o preço da laranja para nós.”</h2>'
     '<p class="corpo">Quando ele voltou, não trouxe só o preço.</p>'
     '<div class="mt-m">' + lista(["O preço da dúzia", "O desconto para compras maiores",
                                    "A chance de negociar uma quantidade ainda maior",
                                    "E algumas laranjas para o chefe provar"]) + '</div>',
     '<span class="regancho">Os dois receberam o mesmo pedido</span>'),
    ('<div class="kicker mt-l">A diferença</div>'
     '<h2 class="titulo">Um cumpriu a tarefa. O outro entendeu o problema.</h2>' +
     contraste("O primeiro", "Fez o que o chefe pediu.",
               "O segundo", 'Enxergou o que podia ser <span style="color:var(--acento)">necessário além da tarefa.</span>', 52),
     '<span>É a tal da cabeça de dono</span>'),
    ('<div class="kicker mt-l">Agora presta atenção num detalhe</div>'
     '<h2 class="titulo">O primeiro não é um funcionário ruim.</h2>'
     '<p class="corpo">Ele cumpriu a tarefa. E uma promoção envolve muita coisa, não só ir além. A moral é outra:</p>'
     '<div class="citacao mt-l"><p style="font-size:54px">“Tem profissional que fica na execução da tarefa. E tem profissional que compreende o problema que a tarefa precisa resolver.”</p></div>',
     '<span class="regancho">A pergunta que fica</span>'),
    ('<div class="destaque cresce mt-l"><div class="rotulo">Pensa na sua última tarefa</div>'
     '<div class="frase" style="font-size:84px">Você trouxe o preço ou trouxe <em>as laranjas?</em></div></div>'
     '<div class="mt-m"><span class="comenta">Manda para alguém que precisa ouvir <b>essa história</b></span></div>' + SEGUIR,
     VIDEO),
])

# ---------------------------------------------------------------- C4
montar("c4_proativo-nao-e-sem-limite", "Proativo não é sem limite", "Carreira", [
    ('<div class="kicker mt-l">Antes que alguém entenda errado</div>'
     '<h1 class="titulo titulo-capa">Ser proativo não é fazer o trabalho de três e ganhar por um.</h1>'
     '<div class="destaque cresce mt-m"><div class="rotulo">E ainda agradecer?</div>'
     '<div class="gigante" style="font-size:180px">3 <span style="color:#666">×</span> <em style="font-style:normal;color:var(--acento)">1</em></div></div>',
     '<span>Tem uma linha que separa as duas coisas</span>' + ARRASTE),
    ('<div class="kicker mt-l">Como começa</div>'
     '<h2 class="titulo">A empresa descobre quem resolve tudo.</h2>'
     '<div class="escada cresce mt-l">'
     '<div style="height:28%"><div class="tit" style="font-size:34px">O trabalho dele</div></div>'
     '<div style="height:50%"><div class="tit" style="font-size:34px">O do colega</div></div>'
     '<div style="height:74%"><div class="tit" style="font-size:34px">O problema do supervisor</div></div>'
     '<div style="height:100%"><div class="tit" style="font-size:34px">O problema do dono</div></div></div>',
     '<span class="regancho">E quando chega a hora de reconhecer</span>'),
    ('<div class="destaque cresce mt-l"><div class="rotulo">Na hora de desenvolver, de remunerar</div>'
     '<div class="frase" style="font-size:96px">A história <em>é outra.</em></div>'
     '<div class="apoio">Isso não é exemplo. É a vida real: sobrecarga, acúmulo de função, abuso.</div></div>',
     '<span class="regancho">Por isso</span>'),
    ('<div class="kicker mt-l">Por favor</div>'
     '<div class="citacao mt-s"><p style="font-size:70px">“Não confunda ser proativo com trabalhar desesperadamente sem limites.”</p></div>'
     '<div class="cards c2 cresce mt-l" style="grid-template-rows:1fr">'
     '<div class="card card-gigante"><div class="tit" style="font-size:46px">Proativo</div><div class="leg">tem iniciativa</div></div>'
     '<div class="card card-gigante" style="background:var(--tinta);color:#fff"><div class="tit" style="font-size:46px">Sem limite</div>'
     '<div class="leg" style="color:#BDBDBD">tem sobrecarga</div></div></div>',
     '<span class="regancho">A iniciativa que eu defendo é outra</span>'),
    ('<div class="kicker mt-l">Iniciativa de verdade</div>'
     '<h2 class="titulo">São três perguntas sobre o que você já faz.</h2>'
     '<div class="mt-l">' + lista(["Existe uma maneira melhor de eu resolver isso?",
                                   "Eu entendo o problema ou só estou cumprindo uma ordem?",
                                   "Eu levo uma solução ou levo mais um problema para alguém resolver?"]) + '</div>',
     '<span>Percebe a diferença?</span>'),
    ('<div class="kicker mt-l">Lado a lado</div>'
     '<h2 class="titulo">Parecem iguais de fora.</h2>' +
     contraste("Sobrecarregado", "Faz tudo o que aparece.",
               "Proativo", 'Pensa melhor no <span style="color:var(--acento)">que</span> faz.', 56),
     '<span class="regancho">Resumindo</span>'),
    ('<div class="destaque cresce mt-l"><div class="rotulo">Para levar</div>'
     '<div class="frase" style="font-size:88px">Iniciativa é sobre como você pensa. <em>Não sobre quanto você aguenta.</em></div></div>',
     '<span>Salve para lembrar</span>' + ARRASTE),
    ('<div class="kicker mt-l">Me conta</div>'
     '<h2 class="titulo">Você já foi o que resolve tudo e não é reconhecido?</h2>'
     '<p class="corpo">Não precisa dar detalhe, nem se expor. Só conta se você se identificou.</p>'
     '<div class="mt-m"><span class="comenta">Responde nos <b>comentários</b></span></div>'
     '<div style="flex:1"></div>' + SEGUIR,
     VIDEO),
])

# ---------------------------------------------------------------- C5
montar("c5_dono-cobra-iniciativa", "Você pede iniciativa?", "Para gestores", [
    ('<div class="kicker mt-l">Para você que é dono ou gestor</div>'
     '<h1 class="titulo titulo-capa">Você cobra iniciativa. Mas só aceita ideia igual à sua?</h1>'
     '<div class="destaque cresce mt-m"><div class="rotulo">Seja sincero</div>'
     '<div class="frase" style="font-size:80px">“Pensem fora da caixa…”<br><em>“…mas do meu jeito.”</em></div></div>',
     '<span>Isso trava a sua equipe</span>' + ARRASTE),
    ('<div class="kicker mt-l">O que a equipe escuta</div>'
     '<h2 class="titulo">Todo dia, alguma versão disso.</h2>' +
     eco(["tenha iniciativa", "traga ideias", "pense como dono", "resolva sem me chamar", "mas não mude nada sem mim"]),
     '<span class="regancho">Aí fica difícil</span>'),
    ('<div class="kicker mt-l">Não adianta cobrar iniciativa se você</div>'
     '<h2 class="titulo">Confere aí.</h2>'
     '<div class="mt-m">' + lista(["Não dá autonomia para tentarem resolver",
                                   "Não ouve sugestões",
                                   "Não está aberto a mudanças",
                                   "Pune quem tentou resolver de um jeito diferente"]) + '</div>',
     '<span class="regancho">É meio interessante isso, né?</span>'),
    ('<div class="destaque cresce mt-l"><div class="rotulo">A contradição</div>'
     '<div class="frase" style="font-size:84px">Você pede para as pessoas pensarem. <em>Mas só se pensarem igual a você.</em></div></div>',
     '<span class="regancho">E tem mais</span>'),
    ('<div class="kicker mt-l">Grava isso</div>'
     '<div class="citacao mt-s"><p style="font-size:66px">“Desenvolvimento profissional não é responsabilidade só do funcionário. É também do dono.”</p></div>'
     '<p class="corpo mt-l">A empresa precisa <strong>criar condições</strong> para as pessoas se desenvolverem.</p>'
     '<div class="cresce"></div>',
     '<span class="regancho">Começa pela resposta que você dá</span>'),
    ('<div class="kicker mt-l">Quando alguém diz “quero crescer aqui”</div>'
     '<h2 class="titulo">Qual das duas respostas você dá?</h2>' +
     contraste("Resposta que trava", "“Continua trabalhando que um dia a sua oportunidade chega.”",
               "Resposta que desenvolve", '“Você precisa desenvolver isso. <span style="color:var(--acento)">Vamos acompanhar</span> nos próximos meses.”', 44),
     '<span>A primeira não diz quando, nem para fazer o quê</span>'),
    ('<div class="destaque cresce mt-l"><div class="rotulo">Faça o teste amanhã</div>'
     '<div class="frase" style="font-size:80px">O seu melhor funcionário sabe <em>o que falta</em> para ele crescer aí?</div>'
     '<div class="apoio">Se ele não sabe, ele está trabalhando no escuro. E um dia ele procura luz em outro lugar.</div></div>',
     '<span>Salve para a próxima reunião</span>' + ARRASTE),
    ('<div class="kicker mt-l">Para fechar</div>'
     '<h2 class="titulo">Iniciativa não se cobra. Se cria espaço para ela.</h2>'
     '<div class="mt-m"><span class="comenta">Manda para o seu <b>sócio, gestor ou RH</b></span></div>'
     '<div style="flex:1"></div>' + SEGUIR,
     VIDEO),
])

# ---------------------------------------------------------------- C6
montar("c6_conversa-com-o-gestor", "As 4 perguntas para o gestor", "Carreira", [
    ('<div class="kicker mt-l">Carreira</div>'
     '<h1 class="titulo titulo-capa">Tem gente que espera anos por uma promoção sem fazer 4 perguntas.</h1>'
     '<div class="destaque cresce mt-m"><div class="rotulo">Uma conversa objetiva</div>'
     '<div class="gigante" style="font-size:150px">4 <em style="font-style:normal;color:var(--acento)">perguntas</em></div></div>',
     '<span>Estão no slide 3</span>' + ARRASTE),
    ('<div class="kicker mt-l">O erro mais comum</div>'
     '<h2 class="titulo">Você tenta provar que merece fazendo mais do que já faz.</h2>'
     '<p class="corpo">Só que a empresa pode estar esperando <strong>outras competências</strong>.</p>'
     '<div class="destaque claro cresce mt-l"><div class="rotulo">Um caso clássico</div>'
     '<div class="frase" style="font-size:58px">O vendedor que bate meta todo mês quer ser gerente.</div>'
     '<div class="apoio" style="font-size:32px">Vender mais não faz dele gerente. Faz dele o melhor vendedor do mês. Gerente precisa de outras competências.</div></div>',
     '<span class="regancho">Então pergunta</span>'),
    ('<div class="kicker mt-l">“Olha, eu quero crescer aqui.”</div>'
     '<h2 class="titulo" style="font-size:62px">Depois disso, pergunta:</h2>'
     '<div class="mt-m">' + lista(["O que a empresa espera de quem ocupa essa função?",
                                   "O que vocês acham que eu já faço bem?",
                                   "O que vocês acham que eu preciso desenvolver?",
                                   "Tem chance de verdade de eu avançar aqui?"]) + '</div>',
     '<span>Salve: é o roteiro da conversa</span>'),
    ('<div class="destaque cresce mt-l"><div class="rotulo">Parece simples, né?</div>'
     '<div class="frase" style="font-size:84px">Agora vem a parte que quase ninguém faz: <em>observar a resposta.</em></div></div>',
     '<span class="regancho">Porque existem dois tipos</span>'),
    ('<div class="kicker mt-l">As duas respostas</div>'
     '<h2 class="titulo">Uma te dá rumo. A outra te dá tempo perdido.</h2>' +
     contraste("Gestor que te desenvolve", "“Você precisa desenvolver isso. Vamos acompanhar nos próximos meses.”",
               "Gestor que te enrola", '“Qual é, rapaz. Continua trabalhando que <span style="color:var(--acento)">um dia chega.</span>”', 42),
     '<span class="regancho">Se ouvir a segunda</span>'),
    ('<div class="kicker mt-l">Se ouvir a segunda, pergunte de novo</div>'
     '<div class="cards cresce mt-s" style="grid-template-rows:1fr 1fr 1fr;gap:20px">'
     '<div class="card card-largo"><div class="num">1</div><div class="tit">Chega quando?</div></div>'
     '<div class="card card-largo"><div class="num">2</div><div class="tit">Para fazer o quê?</div></div>'
     '<div class="card card-largo" style="background:var(--tinta);color:#fff"><div class="num" style="color:var(--acento)">3</div>'
     '<div class="tit">Atendendo quais critérios?</div></div></div>',
     '<span>Quem quer crescer precisa de um norte</span>'),
    ('<div class="kicker mt-l">Ponto A → ponto B</div>'
     '<h2 class="titulo">Você precisa saber o que tem no meio.</h2>'
     '<div class="citacao mt-l"><p style="font-size:60px">“Isso é planejamento. E se não tem isso, é falta de planejamento.”</p></div>'
     '<div class="destaque claro cresce mt-l"><div class="rotulo">Sem saber o caminho</div>'
     '<div class="frase" style="font-size:64px">Não é carreira. <em>É espera.</em></div></div>',
     '<span class="regancho">O seu próximo passo</span>'),
    ('<div class="kicker mt-l">Esta semana</div>'
     '<h2 class="titulo">Marque essa conversa. Leve as 4 perguntas.</h2>'
     '<p class="corpo">E manda para quem está esperando uma promoção <strong>há anos</strong>, sem nunca ter perguntado.</p>'
     '<div class="mt-m"><span class="comenta">Salva e leva para a <b>próxima conversa</b></span></div>'
     '<div style="flex:1"></div>' + SEGUIR,
     VIDEO),
])

# ---------------------------------------------------------------- C7
montar("c7_competente-e-travado", "Competente e travado", "Espelho", [
    ('<div class="kicker mt-l">Espelho</div>'
     '<h1 class="titulo titulo-capa">3 profissionais muito competentes que não crescem.</h1>'
     '<div class="destaque cresce mt-m"><div class="rotulo">Pergunta honesta</div>'
     '<div class="frase" style="font-size:96px">Você é <em>um deles?</em></div></div>',
     '<span>No fim, me diz qual</span>' + ARRASTE),
    ('<div class="kicker mt-l">Já percebeu isso?</div>'
     '<h2 class="titulo">Tem muita gente competente que simplesmente não cresce.</h2>'
     '<p class="corpo">E tem gente que não é a mais qualificada tecnicamente, mas <strong>evolui</strong>.</p>'
     '<div class="destaque claro cresce mt-l"><div class="rotulo">Por quê?</div>'
     '<div class="frase" style="font-size:62px">Quase sempre, a trava não está na técnica.</div></div>',
     '<span class="regancho">Olha os três</span>'),
    ('<div class="kicker mt-l">Perfil 1</div>'
     '<div class="destaque cresce mt-s"><div class="rotulo">O que manja muito</div>'
     '<div class="gigante" style="font-size:240px;color:var(--acento)">1</div>'
     '<div class="frase mt-m" style="font-size:68px">Conhece demais o assunto. Mas não consegue explicar.</div></div>',
     '<span class="regancho">Perfil 2</span>'),
    ('<div class="kicker mt-l">Perfil 2</div>'
     '<div class="destaque cresce mt-s"><div class="rotulo">O que não aceita correção</div>'
     '<div class="gigante" style="font-size:240px;color:var(--acento)">2</div>'
     '<div class="frase mt-m" style="font-size:68px">Muito competente. Mas recebe uma crítica e fica 100% na defensiva.</div></div>',
     '<span class="regancho">Perfil 3</span>'),
    ('<div class="kicker mt-l">Perfil 3</div>'
     '<div class="destaque cresce mt-s"><div class="rotulo">O que acha que só ele faz direito</div>'
     '<div class="gigante" style="font-size:240px;color:var(--acento)">3</div>'
     '<div class="frase mt-m" style="font-size:60px">Quer liderar, mas não delega. Vira supervisor e continua fazendo tudo sozinho.</div></div>',
     '<span class="regancho">O que os três têm em comum</span>'),
    ('<div class="kicker mt-l">A revelação</div>'
     '<h2 class="titulo">Nenhum dos três tem problema técnico.</h2>'
     '<div class="destaque cresce mt-l"><div class="rotulo">Passa por</div>'
     '<div class="frase" style="font-size:90px">Comportamento.<br><em>Coração e cérebro.</em></div>'
     '<div class="apoio">Não basta saber fazer a atividade. Precisa de algo que está além da técnica.</div></div>',
     '<span class="regancho">Mas cuidado</span>'),
    ('<div class="kicker mt-l">Um cuidado</div>'
     '<h2 class="titulo">Não existe perfil perfeito. Nem teste que diga se você vai crescer.</h2>' +
     contraste("Não é para", "Colar uma etiqueta: “esse serve para gestor, esse não”.",
               "É para", 'Enxergar o que sozinho você <span style="color:var(--acento)">tem dificuldade de perceber.</span>', 44),
     '<span>É assim que eu uso a análise comportamental</span>'),
    ('<div class="kicker mt-l">Me conta</div>'
     '<h2 class="titulo">Qual você já foi: 1, 2 ou 3?</h2>'
     '<p class="corpo">Ou qual você conhece bem? <strong>Marca ele aqui</strong>, com carinho.</p>'
     '<div class="mt-m"><span class="comenta">Comenta <b>1</b>, <b>2</b> ou <b>3</b></span></div>'
     '<div style="flex:1"></div>' + SEGUIR,
     VIDEO),
])

# ---------------------------------------------------------------- C8
montar("c8_crescer-pra-onde", "Crescer pra onde?", "Exercício", [
    ('<div class="kicker mt-l">Antes de perguntar por que você não cresce</div>'
     '<h1 class="titulo titulo-capa">Responde uma coisa antes:</h1>'
     '<div class="destaque cresce mt-m"><div class="rotulo">A pergunta anterior</div>'
     '<div class="gigante" style="font-size:170px">Crescer pra <em style="font-style:normal;color:var(--acento)">onde?</em></div></div>',
     '<span>Exercício de papel e caneta</span>' + ARRASTE),
    ('<div class="kicker mt-l">“Eu quero crescer” é vago demais</div>'
     '<h2 class="titulo">Você quer o quê, exatamente?</h2>'
     '<div class="chips mt-l" style="gap:16px">'
     '<span>ganhar mais</span><span>assumir liderança</span><span>trabalhar por conta própria</span>'
     '<span>mudar de empresa</span><span>mudar de profissão</span><span>ter mais tempo para a família</span></div>'
     '<div class="destaque claro cresce mt-l"><div class="rotulo">Veja</div>'
     '<div class="frase" style="font-size:60px">São objetivos diferentes. Cada um exige <em>decisões diferentes.</em></div></div>',
     '<span class="regancho">Pega papel e caneta</span>'),
    ('<div class="kicker mt-l">Escreva · 1 de 3</div>'
     '<h2 class="titulo">Seja específico.</h2>'
     '<div class="mt-m">' + exercicio(1, "Onde eu quero chegar profissionalmente?", 3) + '</div>'
     '<div class="destaque claro cresce mt-m"><div class="rotulo">Não vale</div>'
     '<div class="frase" style="font-size:58px">“Eu quero crescer.”</div>'
     '<div class="apoio" style="font-size:30px">Escreve o quê, onde e até quando. Exemplo: assumir a supervisão da minha área em 12 meses.</div></div>',
     '<span class="regancho">Segunda pergunta</span>'),
    ('<div class="kicker mt-l">Escreva · 2 de 3</div>'
     '<h2 class="titulo">Aqui entra a história das laranjas.</h2>'
     '<div class="mt-m">' + exercicio(2, "O que eu faço hoje que realmente contribui para esse objetivo?", 3) + '</div>'
     '<p class="corpo">Você está só <strong>cumprindo tarefa</strong>, ou aprendendo a entender problemas e propor soluções?</p>',
     '<span class="regancho">Terceira pergunta</span>'),
    ('<div class="kicker mt-l">Escreva · 3 de 3</div>'
     '<div class="mt-s">' + exercicio(3, "O que está faltando?", 2) + '</div>'
     '<div class="chips mt-m" style="gap:14px">'
     '<span>conhecimento técnico</span><span>comunicação</span><span>aquela conversa que você está evitando</span>'
     '<span>organização</span><span>liderança</span><span>posicionamento</span>'
     '<span class="escuro">uma empresa que não oferece o caminho que você quer</span></div>',
     '<span class="regancho">Agora a parte mais importante</span>'),
    ('<div class="destaque cresce mt-l"><div class="rotulo">A parte mais importante</div>'
     '<div class="frase" style="font-size:110px">Escolha <em>uma</em> ação.</div>'
     '<div class="apoio">Não uma lista de 20 coisas para segunda-feira. Você se empolga, faz duas, três, e larga todas as outras.</div></div>',
     '<span class="regancho">Exemplos de uma ação</span>'),
    ('<div class="kicker mt-l">Uma ação que você consegue começar</div>'
     '<h2 class="titulo">Pode ser uma destas.</h2>'
     '<div class="mt-m">' + lista(["Marcar aquela conversa com o seu gestor",
                                   "Buscar um treinamento para uma competência específica",
                                   "Registrar os resultados que você entrega, antes da conversa",
                                   "Procurar orientação para entender melhor as suas competências"]) + '</div>',
     '<span>O importante é sair daqui com um passo</span>'),
    ('<div class="destaque cresce mt-l"><div class="rotulo">Porque senão</div>'
     '<div class="frase" style="font-size:58px">Você corre o risco de passar a vida inteira trabalhando muito, fazendo tudo o que aparece, e <em>chamando isso de crescimento.</em></div>'
     '<div class="apoio">Existe uma vida só.</div></div>' + SEGUIR,
     '<span>Salve e faça hoje à noite</span>'),
])
