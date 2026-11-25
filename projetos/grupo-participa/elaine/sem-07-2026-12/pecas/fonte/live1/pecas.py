"""Live 1 de aquecimento (25/11): 3 e-mails e 3 APIs, só inscritos. Fonte das falas: ../../../roteiros/live-1-25-11.md.
Uso: python3 -I pecas.py [--hora 19h30] [--link https://...]   Sem hora e link, as marcas [HORÁRIO] e [LINK] ficam no texto e nada pode sair."""
import os, sys, html
sys.dont_write_bytecode = True
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(D, '..')); import visual as V
arg = lambda n, d: sys.argv[sys.argv.index(n) + 1] if n in sys.argv else d
H, U = arg('--hora', '19h30'), arg('--link', '')
BASE_URL = 'https://o.guardioesdolegado.com.br/'  # domínio da Elaine no Switchy
SLUG = {'api-15': 'para-quem-vai-ap', 'api-16': 'falta-pouco-ap', 'api-17': 'ja-comecou-ap', 'email-17': 'para-quem-vai-e', 'email-18': 'falta-pouco-e', 'email-19': 'ja-comecou-e'}
TEMA = 'Para quem vai o que você construiu? O que a lei decide quando você não decide'
OI = 'Olá! Aqui é a Dra. Elaine Montenegro.\n\n'
# código: (quando, texto u1, texto u2 reserva). Botões: URL "Abrir a live" e resposta rápida "Sair" (payload SEM07_SAIR)
API = {
 'api-15': ('agora', OI + f'Aviso: a primeira live de aquecimento do Seminário em que você se inscreveu é hoje, 25/11, às {H} (horário de Brasília), no YouTube. Tema: para quem vai o que você construiu.\n\nSe você faltasse hoje à noite, para quem iria a sua casa? Quem decide isso não é você, é a lei, se nada estiver organizado. Abra a live pelo botão e comente EU VOU.',
   OI + f'Aviso: a primeira live de aquecimento do Seminário em que você se inscreveu está agendada para hoje, 25/11, às {H} (horário de Brasília), no YouTube.\n\nTema: para quem vai o que você construiu. Confira mais informações abaixo.'),
 'api-16': ('falta 1 hora', OI + f'Lembrete: a live do Seminário em que você se inscreveu começa em 1 hora, às {H} (horário de Brasília), no YouTube.\n\nHoje eu mostro, família por família, o que a lei faz com a casa, o dinheiro e os imóveis de quem não deixou nada organizado. Chame quem decide com você, abra a live e comente AGUARDANDO.',
   OI + f'Lembrete: a live do Seminário em que você se inscreveu começa em 1 hora, às {H} (horário de Brasília), no YouTube.\n\nTema: para quem vai o que você construiu. Confira mais informações abaixo.'),
 'api-17': ('começou', OI + 'Aviso: a live do Seminário em que você se inscreveu começou agora, no YouTube.\n\nA lei tem uma regra pronta e aplica a mesma para todas as famílias. Veja o que ela faz com a sua. Entre pelo botão e comente CHEGUEI.',
   OI + 'Aviso: a live do Seminário em que você se inscreveu começou agora, no YouTube.\n\nTema: para quem vai o que você construiu. O acesso está no botão abaixo.'),
}
# código: (quando, assunto, pré-cabeçalho, botão, parágrafos)
EMAIL = {
 'email-17': ('agora', 'Hoje: para quem vai a sua casa?', 'Não é você quem decide. É a lei, se nada estiver organizado.', 'ABRIR A LIVE E COMENTAR EU VOU', [
  'Se você faltasse hoje à noite, para quem iria a sua casa?', 'Quase todo mundo responde rápido: "para os meus filhos", "para o meu marido", "para a minha esposa". Só que quem decide isso não é você. É a lei. E a lei não sabe nada da sua família.',
  f'Hoje, às {H}, no YouTube, eu mostro o que ela faz, família por família: casado com filhos, sem filhos, segundo casamento, união estável, filho único.', f'<b>{TEMA}</b>',
  'Você vai sair sabendo quem a lei coloca dentro da sua casa. E isso muda a forma como você olha para a sua família.', 'Abra a live agora, ative o lembrete e <b>comente EU VOU</b>:']),
 'email-18': ('falta 1 hora', 'Falta 1 hora. Chame quem decide com você', 'A casa era da Lúcia em todo almoço de domingo. No papel, não.', 'ABRIR A LIVE E COMENTAR AGUARDANDO', [
  'Falta 1 hora para a nossa live.', 'O seu Antônio dizia em todo almoço de domingo: "a casa de Saquarema é da Lúcia". Quando ele faltou, a dona Lúcia descobriu que metade era dela. A outra metade era dos três filhos. E um deles queria vender.',
  'Os nomes são inventados. A situação, eu vejo o tempo todo no escritório. O que ele disse a vida inteira não valeu, porque ele nunca organizou.', f'Hoje, às {H}, você descobre o que valeria na sua casa. Não assista sozinho: chame quem decide com você.', 'Abra a live e <b>comente AGUARDANDO</b>:']),
 'email-19': ('começou', 'Começou: a lei decide ou você decide?', 'A live está no ar. Entre agora e fique até o fim.', 'ENTRAR NA LIVE E COMENTAR CHEGUEI', [
  'A live começou.', 'A lei não conversa. A lei aplica. E aplica a mesma regra para a sua família e para a família do vizinho.', 'Entre agora para ver o que ela faz com a casa, o dinheiro e os imóveis de quem não deixou nada organizado. E fique até o fim.', 'Entre e <b>comente CHEGUEI</b>:']),
}
q = lambda t: html.escape(t, quote=False).replace('&lt;b&gt;', '<b>').replace('&lt;/b&gt;', '</b>')
pronto = '[' not in H
def corpo(c):
    _, a, pre, b, ps = EMAIL[c]; link = BASE_URL + SLUG[c]
    return V.pagina(q(a), q(pre), V.p('Olá, %FIRSTNAME%,') + ''.join(V.p(q(t)) for t in ps) + V.botao(link, b, {'email-17': 0, 'email-19': 1}.get(c, int(c[-2:]))), True, None if c == 'email-17' else c)
if __name__ == '__main__':
    proibidas = ('holding', 'blindagem', ' aula', 'replay', 'professor', 'ao vivo')
    o = os.path.join(D, '../../../copy/live-1'); md = ['---', 'tipo: copy', 'projeto: sem-07-2026-12', 'status: em aprovação', 'atualizado: 2026-11-25', '---', '', '# Live 1 · 25/11 · 3 APIs e 3 e-mails (só inscritos)', '', f'Tema: {TEMA}. Gerado por `pecas/fonte/live1/pecas.py`. Nada submetido nem agendado.', '']
    for c, (q_, u1, u2) in API.items():
        for t in (u1, u2): assert not any(p in t.lower() for p in proibidas), (c, t); assert len(t) <= 1024
        md += [f'## {c} · {q_}', '', 'Botões: Abrir a live (link) e Sair. Rodapé: "Para parar de receber mensagens, aperte Sair."', '', '**u1**', '', *['> ' + l for l in u1.split('\n')], '', '**u2 (reserva, mais neutra)**', '', *['> ' + l for l in u2.split('\n')], '']
    for c, (q_, a, pre, b, ps) in EMAIL.items():
        assert len(a) <= 50 and len(pre) <= 90 and not any(p in (a + pre + ' '.join(ps)).lower() for p in proibidas), c
        open(f'{o}/html/{c}.html', 'w').write(corpo(c))
        md += [f'## {c} · {q_}', '', f'**Assunto:** {a}', f'**Pré-cabeçalho:** {pre}', f'**Botão:** {b} → {BASE_URL + SLUG[c]}', '', *sum(([f'> {t.replace("<b>", "**").replace("</b>", "**")}', '>'] for t in ps), [])[:-1], '']
    open(o + '/copies.md', 'w').write('\n'.join(md)); print('6 peças', 'PRONTO' if pronto else 'FALTA HORA/LINK')
