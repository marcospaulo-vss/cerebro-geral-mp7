"""Documento único da mensageria de recuperação do PB para revisão (modelo: "MENSAGERIA DE HOJE PARA REVISÃO" do ATM 2).
Resumo, regras, cronograma, públicos, pontos a decidir e cada envio com ficha, prévia de como a pessoa recebe e campo de revisão.
Ordem: dia a dia; em cada dia API, depois e-mail, depois grupo; em cada canal 🟠 fora do grupo, 🟢 no grupo, ⚪ todos.
Sai em HTML (o Drive converte em Google Doc e embute as imagens do gist).
Uso: python3 -I gera-doc-recuperacao.py <manifesto.json> <previas.json> <saida.html>   (os dois JSON vêm do gera-regua-cpl.py e do monta-previas.py)"""
import html, json, os, re, sys
man, prev, saida = sys.argv[1:4]
SO_AQ = '--so-aquecimento' in sys.argv  # só a recuperação (lives e ponte), sem os CPLs: cabe no conector do Drive
GIST = 'https://gist.githubusercontent.com/marcospaulo-vss/e09793edc0d59dcf45f504d949a8b8b7/raw/'
YT = 'https://www.youtube.com/watch?v='
G_VIP, G_GERAL = 'sndflw.com/i/patrimonio-brasil', 'sndflw.com/i/leLpKuo5JJnax63biG07'
P = {x['id']: x for x in json.load(open(prev))}
M = {x['codigo'].lower(): x for x in json.load(open(man))}
N_GRUPO, N_FORA, N_TODOS, PRECO = 6300, 3219, 9500, 0.07
FORA, NOGRUPO, TODOS = '🟠 Fora do grupo', '🟢 No grupo', '⚪ Todos'
ORDEM = {FORA: 0, NOGRUPO: 1, TODOS: 2}
rs = lambda v: 'R$ ' + f'{v:,.2f}'.replace(',', 'X').replace('.', ',').replace('X', '.')
est = lambda n: '~' + rs(n * PRECO)[:-3]

LIVES = {
 1: ('segunda, 26/10', 'ZqeIRZK-GQI', 'Como a reeleição do presidente Lula vai afetar o patrimônio da sua família?'),
 2: ('quarta, 28/10', 'c_mM1GfBEcg', 'Como falar de herança com a família sem virar briga?'),
 3: ('segunda, 02/11', 'TdEQuWMrjvM', 'Testamento, doação ou seguro de vida evitam o inventário?'),
 4: ('quarta, 04/11', 'hp8sm-HKxLs', 'Como a reforma tributária muda o imposto que seus filhos vão pagar?'),
}
V2 = ('Lembrete da sua inscrição: Maria, a transmissão de hoje, {dia} do Seminário Patrimônio Brasil começa às 19h30 (horário de Brasília), ao vivo no YouTube.\n\n'
      'Tema: "{tema}"\n\nO acesso está no botão abaixo.')
AGENDA2 = ('Atualização da sua inscrição: Maria, antes das aulas do Seminário Patrimônio Brasil, em 09, 10 e 11/11, acontecem lives no YouTube, sempre às 19h30 (horário de Brasília).\n\n'
           'A de hoje, {dia}, tem o tema "{tema}".\n\nAs datas e os temas de todas estão no botão abaixo.')
SAIR = 'Para parar de receber, aperte Sair'
pecas = []

def peca(dia, hora, canal, pub, momento, **k): pecas.append(dict(dia=dia, hora=hora, canal=canal, pub=pub, momento=momento, **k))
def arte(n): return GIST + n + '.jpg' if n else None
def img_de(pid): return arte(os.path.splitext(os.path.basename(P[pid].get('img') or ''))[0]) if P[pid].get('img') else None

# ---------- Aquecimento · Live 1 (já enviado)
d, v, t = LIVES[1]
peca('seg 26/10', '12:13', 'API', NOGRUPO, 'É hoje → live', objetivo='Lembrar da Live 1 e levar direto à transmissão', template='pb_2026_11_aq_live (Utility, aprovado)',
     link=YT + v, custo='R$ 445,34', pessoas='6.362', enviado='✅ ENVIADO às 12h13 (6.362 aceitos, 74 falhas)', tipo='api', texto=P['aq-live1-a-live']['texto'], img=arte('pb_aq_live1_hoje'), botoes=['Assistir à live', 'Sair'])
peca('seg 26/10', '12:13', 'API', FORA, 'Agenda das lives → grupo', objetivo='Mostrar a agenda das 4 lives; o botão leva ao grupo do público (VIP ou GERAL), sem falar em grupo', template='pb_2026_11_aq_agenda (Utility, aprovado)',
     link=f'{G_VIP} (MQL) · {G_GERAL} (GERAL)', custo='R$ 237,86', pessoas='3.398 (998 MQL + 2.400 GERAL)', enviado='✅ ENVIADO às 12h13 (3.398 aceitos, 368 falhas)', tipo='api', texto=P['aq-live1-a1']['texto'], img=arte('pb_aq_agenda_escura_live1'), botoes=['Quero assistir', 'Sair'])
peca('seg 26/10', '18:30', 'API', TODOS, 'Falta 1 hora → live', objetivo='Puxar todo mundo para a live, dentro e fora do grupo', template='pb_2026_11_aq_live_v2 (Utility, aprovado; a mesma copy em parágrafos)',
     link=YT + v, custo='R$ 671,58', pessoas='9.594', enviado='✅ ENVIADO às 18h30 (9.594 aceitos, 443 falhas)', tipo='api', texto=V2.format(dia=d, tema=t), img=arte('pb_aq_live1_1hora'), botoes=['Assistir à live', 'Sair'])
peca('seg 26/10', '19:30', 'API', TODOS, 'Estamos ao vivo → live', objetivo='Entrar agora', template='pb_2026_11_aq_live_v2 (Utility, aprovado)',
     link=YT + v, custo='R$ 666,96', pessoas='9.528', enviado='✅ ENVIADO às 19h30 (9.528 aceitos, 441 falhas)', tipo='api', texto=V2.format(dia=d, tema=t), img=arte('pb_aq_live1_aovivo'), botoes=['Assistir à live', 'Sair'])
for pid, hora, mom, n, ab, enviado in (('aq-live1-e1', '12:14', 'E1 · agenda das lives', '10.147 (3 versões)', '7,9% / 5,8% / 8,0%', '✅ ENVIADO às 12h14 (3688 fora MQL 1.258 · 3689 fora GERAL 2.892 · 3690 no grupo 5.997)'),
                                      ('aq-live1-e2', '18:30', 'E2 · falta 1 hora', '10.143', '6,4%', '✅ ENVIADO às 18h30 (campanha 3693, 6,4% de abertura, 37 cliques)'),
                                      ('aq-live1-e3', '19:30', 'E3 · ao vivo', '10.142', '6,6%', '✅ ENVIADO às 19h30 (campanha 3694, 6,6% de abertura, 63 cliques)')):
    x = P[pid]
    peca('seg 26/10', hora, 'E-mail', TODOS, mom, objetivo='E1: no grupo → live; fora MQL → grupo MQL; fora GERAL → grupo GERAL' if pid.endswith('e1') else 'Levar à live',
         link=YT + v if not pid.endswith('e1') else f'{YT + v} · {G_VIP} · {G_GERAL}', pessoas=n, custo='R$ 0', enviado=enviado, tipo='email', texto=x['texto'], assunto=x.get('assunto'), pre=x.get('pre'), img=img_de(pid))
for pid, mom in (('aq-g-semana', 'Mensagem da semana (agenda das lives)'), ('aq-g-descricao', 'Descrição nova dos grupos')):
    x = P[pid]
    peca('seg 26/10', '—', 'Grupo', NOGRUPO, mom, objetivo='Agenda das lives no grupo; a descrição repete a agenda para quem entra pelo botão', link='—', custo='R$ 0', pessoas='grupos MQL e GERAL',
         status='Postado pelo Marcos Paulo no SendFlow: confirmar data e hora', tipo='descricao' if x['tipo'] == 'descricao' else 'grupo', texto=x['texto'], img=img_de(pid), grupo=x.get('grupo'))

# ---------- Aquecimento · Lives 2 a 4 (régua do ATM: fora → grupo, no grupo → live, ao vivo para todos)
EM = {2: ('aq-live2-e3', 'aq-live2-e4'), 3: ('aq-live3-e5', 'aq-live3-e6'), 4: ('aq-live4-e7', 'aq-live4-e8')}
OBS = {2: '', 3: ' · decidir se este dia tem API', 4: ' · data a confirmar pelo Arthur (colide com o replay da Black)'}
VESPERA = {2: 'ter 27/10', 3: 'dom 01/11', 4: 'ter 03/11'}
for n in (2, 3, 4):
    d, v, t = LIVES[n]; dia = d.split(',')[0][:3] + ' ' + d.split(', ')[1]
    peca(VESPERA[n], '17:00', 'Grupo', NOGRUPO, f'Amanhã tem a Live {n}', objetivo='Véspera no grupo, com tema e link', link=YT + v, custo='R$ 0', pessoas='grupos MQL e GERAL', pendente='copy a escrever')
    peca(dia, '09:30', 'API', FORA, 'Recuperação: agenda das lives → grupo', objetivo='Quem ainda está fora entra no grupo do seu público (VIP ou GERAL)' + OBS[n],
         template='pb_2026_11_aq_agenda_v2 (A CRIAR: o aq_agenda tem a data da Live 1 fixa no texto)', link=f'{G_VIP} (MQL) · {G_GERAL} (GERAL)', custo=est(N_FORA), pessoas=f'~{N_FORA:,}'.replace(',', '.'),
         tipo='api', texto=AGENDA2.format(dia=d, tema=t), img=arte(f'pb_aq_agenda_escura_live{n}'), botoes=['Quero assistir', 'Sair'])
    peca(dia, '09:30', 'API', NOGRUPO, 'É hoje → live', objetivo='Lembrar da live do dia e levar à transmissão' + OBS[n], template='pb_2026_11_aq_live_v2 (Utility, aprovado)',
         link=YT + v, custo=est(N_GRUPO), pessoas=f'~{N_GRUPO:,}'.replace(',', '.'), tipo='api', texto=V2.format(dia=d, tema=t), img=arte(f'pb_aq_live{n}_hoje'), botoes=['Assistir à live', 'Sair'])
    peca(dia, '18:30', 'API', TODOS, 'Falta 1 hora → live', objetivo='Puxar todo mundo para a live (a decidir: todos ou só o grupo)', template='pb_2026_11_aq_live_v2 (Utility, aprovado)',
         link=YT + v, custo=est(N_TODOS), pessoas=f'~{N_TODOS:,}'.replace(',', '.'), tipo='api', texto=V2.format(dia=d, tema=t), img=arte(f'pb_aq_live{n}_1hora'), botoes=['Assistir à live', 'Sair'])
    peca(dia, '19:30', 'API', TODOS, 'Estamos ao vivo → live', objetivo='Entrar agora (a decidir: todos ou só o grupo)', template='pb_2026_11_aq_live_v2 (Utility, aprovado)',
         link=YT + v, custo=est(N_TODOS), pessoas=f'~{N_TODOS:,}'.replace(',', '.'), tipo='api', texto=V2.format(dia=d, tema=t), img=None, nota_arte=f'arte pb_aq_live{n}_aovivo a gerar', botoes=['Assistir à live', 'Sair'])
    for pid, hora, mom in ((EM[n][0], '09:00', 'É hoje'), (EM[n][1], '18:30', 'Falta 1 hora')):
        x = P[pid]
        peca(dia, hora, 'E-mail', TODOS, mom, objetivo='Levar à live (listas 667 no grupo, 668 fora MQL, 669 fora GERAL, refeitas com a base do dia)', link=YT + v, custo='R$ 0', pessoas='~10.100',
             tipo='email', texto=x['texto'], assunto=x.get('assunto'), pre=x.get('pre'), img=img_de(pid))
peca('dom 08/11', '10:00', 'API', TODOS, 'Amanhã começa o Seminário', objetivo='Ponte para o CPL 1', template='a criar', link='[LINK_CPL1]', custo=est(N_TODOS), pessoas=f'~{N_TODOS:,}'.replace(',', '.'), pendente='template e copy a criar')
peca('dom 08/11', '10:00', 'E-mail', TODOS, 'Amanhã começa o Seminário', objetivo='Ponte para o CPL 1', link='[LINK_CPL1]', custo='R$ 0', pessoas='~10.100', pendente='copy a escrever')
peca('dom 08/11', '10:00', 'Grupo', NOGRUPO, 'Amanhã começa o Seminário', objetivo='Ponte para o CPL 1', link='—', custo='R$ 0', pessoas='grupos MQL e GERAL', pendente='copy a escrever')

# ---------- CPLs 1 a 3 (régua do cpl/README)
DIAS = {'1': 'seg 09/11', '2': 'ter 10/11', '3': 'qua 11/11'}
def pub_de(s):
    s = s.lower()
    if 'fora' in s: return FORA
    if 'no grupo' in s or 'grupo' in s and 'todos os grupos' not in s and 'base' not in s: return NOGRUPO
    return TODOS
for cod, m in M.items():
    if not cod.startswith('cpl'): continue
    x = P[cod]; k = cod[3]; canal = m['canal']
    pub = NOGRUPO if canal == 'Grupo' else pub_de(m['publico'])
    n = {FORA: N_FORA, NOGRUPO: N_GRUPO, TODOS: N_TODOS}[pub]
    hora = m['hora'].replace('h', ':').ljust(5, '0') if 'h' in m['hora'] else m['hora']
    peca(DIAS[k], hora, canal, pub, m['peca'], objetivo=f"CPL {k} · {m['publico']}", template=(m['template'] + ' (a criar)') if canal == 'API' and m['template'] else None,
         link=m['botao'] or '—', custo=est(n) if canal == 'API' else 'R$ 0', pessoas=(f'~{n:,}'.replace(',', '.') if canal == 'API' else m['publico']),
         tipo=x['tipo'], texto=x['texto'], assunto=x.get('assunto'), pre=x.get('pre'), img=img_de(cod), botoes=[b['t'] for b in x.get('botoes', [])], grupo=x.get('grupo'))

if SO_AQ: pecas = [p for p in pecas if p['dia'] not in DIAS.values()]

# ---------- HTML
def esc(s): return html.escape(s or '', quote=False)
def md(s):  # negrito do e-mail (**x**) e do WhatsApp (*x*), quebras de linha
    s = esc(s)
    s = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', s); s = re.sub(r'(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])', r'<b>\1</b>', s)
    return s.replace('\n', '<br>')
T = '<table border="1">'
def ficha(linhas): return T + ''.join(f'<tr><td><b>{esc(a)}</b></td><td>{b}</td></tr>' for a, b in linhas) + '</table>'
def barra(t, cor='#1F5C4E'): return T + f'<tr><td bgcolor="{cor}"><font color="#ffffff"><b>{esc(t)}</b></font></td></tr></table>'
def balao(miolo, fundo='#DCF8C6'):
    return T + f'<tr><td bgcolor="{fundo}">{miolo}</td></tr></table>'
def imagem(u, w=260): return f'<img src="{u}" width="{w}"><br>' if u else ''
REV = (f'<p></p>{T}<tr><td>Revisão da Ana: ☐ Aprovado ☐ Aprovado com ajuste ☐ Não enviar<br>'
       'Ajuste / comentário: ______________________________________________</td></tr></table>')

def previa(p):
    hora = p['hora'][:5] if p['hora'][:2].isdigit() else ''
    if p.get('pendente'): return f'<p><b>Status</b>: ⚪ PENDENTE: {esc(p["pendente"])}</p>'
    if p['tipo'] == 'api':
        miolo = (imagem(p.get('img')) + (f'<i>[{esc(p["nota_arte"])}]</i><br>' if p.get('nota_arte') else '') + md(p['texto']) +
                 f'<br><br><i>{SAIR}</i> {hora} ✓✓<br><b>{" ".join(p.get("botoes") or [])}</b>')
        return '<p><b>Como a pessoa recebe</b></p>' + barra('Elaine Montenegro (WhatsApp Business · conta oficial)') + balao(miolo)
    if p['tipo'] == 'email':
        cab = (T + f'<tr><td bgcolor="#EEEEEE">De: Elaine Montenegro &lt;apoio@advmais.com&gt;<br>'
               f'Assunto: {esc(p.get("assunto"))}<br>Pré-cabeçalho: <i>{esc(p.get("pre"))}</i></td></tr></table>')
        corpo = T + f'<tr><td bgcolor="#FFFFFF">{imagem(p.get("img"), 300)}{md(p["texto"])}</td></tr></table>'
        return '<p><b>Como a pessoa recebe</b></p>' + cab + corpo
    if p['tipo'] == 'descricao':
        nome = f'Nome do grupo: {esc(p.get("grupo"))}<br>' if p.get('grupo') else ''
        return ('<p><b>Como fica no grupo</b></p>' + barra('Descrição do grupo (ação no grupo)', '#3B8E7E') +
                balao(nome + md(p['texto']), '#F0F0F0'))
    miolo = imagem(p.get('img')) + md(p['texto']) + f' {hora} ✓✓'
    return '<p><b>Como a pessoa recebe</b></p>' + barra(f'{p.get("grupo") or "Grupo de WhatsApp"} · mensagem do administrador', '#3B8E7E') + balao(miolo)

def bloco(p):
    titulo = f'{p["canal"]} · {p["pub"].split(" ", 1)[1]} · {p["dia"]} · {p["hora"]} · {p["momento"]}'
    linhas = [('Para', f'{p["pub"]} ({esc(p.get("pessoas", ""))})'), ('Objetivo', esc(p.get('objetivo')))]
    if p.get('template'): linhas.append(('Template', esc(p['template'])))
    linhas.append(('Link do botão' if p['canal'] != 'Grupo' else 'Link', esc(p.get('link'))))
    linhas.append(('Custo' if p.get('enviado') else 'Custo estimado', esc(p.get('custo')) + ('' if p.get('enviado') or p['canal'] != 'API' or p.get('pendente') else f' · teste no 1203 15 min antes')))
    if p.get('status'): linhas.append(('Status', esc(p['status'])))
    rev = (f'<p></p>{T}<tr><td>Revisão da Ana: {esc(p["enviado"])}</td></tr></table>' if p.get('enviado') else REV)
    return f'<h3>{esc(titulo)}</h3>' + ficha(linhas) + previa(p) + rev

dias = []
for p in pecas:
    if p['dia'] not in dias: dias.append(p['dia'])
api = [p for p in pecas if p['canal'] == 'API']
def soma(lista): return sum(float(re.sub(r'[^\d,]', '', p['custo']).replace(',', '.') or 0) for p in lista if p['custo'].startswith(('R$', '~R$')))
feito = soma([p for p in api if p.get('enviado')]); falta = soma([p for p in api if not p.get('enviado')])

ESCOPO = 'semana de aquecimento (lives de 26/10 a 04/11) e ponte de 08/11' if SO_AQ else 'aquecimento (lives de 26/10 a 04/11) e aulas de 09, 10 e 11/11'
PERIODO = 'de segunda 26/10 (Live 1) a domingo 08/11 (véspera do Seminário). As aulas de 09 a 11/11 têm documento próprio na pasta da régua' if SO_AQ else 'de segunda 26/10 (Live 1) a quarta 11/11 (CPL 3, abertura do carrinho)'
h = ['<html><head><meta charset="utf-8"><title>MENSAGERIA DE RECUPERAÇÃO PARA REVISÃO · Patrimônio Brasil</title></head><body style="font-family:Arial">',
     f'<p><b>MENSAGERIA DE RECUPERAÇÃO PARA REVISÃO</b><br><b>Seminário Patrimônio Brasil · {ESCOPO} · 19h30</b><br>Dra. Elaine Montenegro</p>',
     f'<table><tr><td>{imagem(arte("pb_aq_agenda_escura_live2"), 220)}</td><td>{imagem(arte("pb_aq_live2_hoje"), 220)}</td></tr></table>',
     '<p><b>Para:</b> Ana Vieira (copy e aprovação da mensageria)<br><b>Preparado por:</b> Claude, a pedido do Marcos Paulo · 27/10/2026<br>'
     f'<b>Período:</b> {PERIODO}<br>'
     f'<b>Status: a Live 1 (26/10) já saiu (marcada ✅). Todo o resto aguarda a aprovação deste documento. Replay, treplay e fechamento entram depois.</b></p>',
     '<h1>1. Resumo em uma página</h1>',
     '<p>O que é: a mensageria de recuperação do Patrimônio Brasil em 3 canais. A lógica é a do ATM: quem está <b>fora do grupo</b> recebe o link do grupo do seu público (VIP ou GERAL), '
     'quem está <b>no grupo</b> recebe o link da live ou da aula, e na hora da transmissão <b>todos</b> recebem o "ao vivo". O objetivo é colocar a base no grupo e ao vivo em cada transmissão.</p>',
     T + f'<tr><td><b>Canal</b></td><td><b>{FORA}</b></td><td><b>{NOGRUPO}</b></td><td><b>{TODOS}</b></td><td><b>Custo</b></td></tr>']
for canal, nome, custo in (('API', 'WhatsApp API (Infobip 2976)', f'{rs(feito)} feito + ~{rs(falta)[:-3]} a fazer'), ('E-mail', 'E-mail (ActiveCampaign)', 'R$ 0'), ('Grupo', 'Grupos de WhatsApp (SendFlow)', 'R$ 0')):
    c = [len([p for p in pecas if p['canal'] == canal and p['pub'] == pub]) for pub in (FORA, NOGRUPO, TODOS)]
    h.append(f'<tr><td>{nome}</td>' + ''.join(f'<td>{x} envios</td>' for x in c) + f'<td>{custo}</td></tr>')
h.append('</table><p><b>Regras que este plano segue</b></p><ul>'
         f'<li>{FORA} recebe sempre o link do grupo do seu público: VIP (MQL) {G_VIP} · GERAL {G_GERAL}. {NOGRUPO} recebe o link da live ou da aula. {TODOS}: falta 1 hora e ao vivo vão com o link da transmissão.</li>'
         '<li>WhatsApp API só com template Utility aprovado pela Meta, pelo número 2976 (Dra. Elaine), R$ 0,07 por envio. No máximo uma campanha por dia por pessoa, fora o falta 1 hora e o ao vivo do dia de transmissão. Em dia de live do ATM no 2976 não sai API do PB.</li>'
         '<li>Teste de 15 a 10 minutos antes de todo envio (API no 1203, e-mail no marcospaulo@advmais.com) e lista puxada de novo da planilha de leads na hora, sem quem pediu Sair.</li>'
         '<li>Sem Black Friday, blindagem, promessa de economia, oferta ou preço por API; primeira pessoa da Dra. Elaine; o nome do presidente Lula está liberado.</li>'
         '<li>O orçamento de API do PB é o que o Arthur aprovar (o teto de R$ 2.500 a R$ 3.000 é só dos ATMs).</li></ul>')
h.append(f'<h1>2. Cronograma</h1>{T}<tr>' + ''.join(f'<td><b>{c}</b></td>' for c in ('Dia', 'Hora', 'Canal', 'Para quem', 'Pessoas', 'Momento', 'Status')) + '</tr>')
for p in sorted(pecas, key=lambda p: (dias.index(p['dia']), p['hora'], ['API', 'E-mail', 'Grupo'].index(p['canal']), ORDEM[p['pub']])):
    st = '✅ Enviado' if p.get('enviado') else ('⚪ Pendente' if p.get('pendente') else 'Aguarda')
    h.append('<tr>' + ''.join(f'<td>{esc(c)}</td>' for c in (p['dia'], p['hora'], p['canal'], p['pub'], p.get('pessoas', ''), p['momento'], st)) + '</tr>')
h.append('</table>')
h.append(f'<h1>3. Públicos</h1>{T}<tr>' + ''.join(f'<td><b>{c}</b></td>' for c in ('Público', 'Pessoas (27/10)', 'De onde vem', 'O que recebe')) + '</tr>' +
         ''.join(f'<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in (
             (f'{FORA} · VIP (MQL)', '1.075 com WhatsApp válido (1.505 no total)', 'Planilha de leads, aba Recuperação Grupo VIP', f'link do grupo VIP ({G_VIP})'),
             (f'{FORA} · GERAL', '2.144 com WhatsApp válido (2.956 no total)', 'Planilha de leads, aba Recuperação Grupo Geral', f'link do grupo GERAL ({G_GERAL})'),
             (NOGRUPO, '~6.300 (6.686 leads no grupo)', 'Planilha de leads, "No grupo" = Sim', 'link da live ou da aula'),
             (TODOS, '~9.500 WhatsApp · ~10.100 e-mails', 'A base inteira, sem quem pediu Sair, blocklist e inválidos', 'falta 1 hora e ao vivo com o link da transmissão'))) + '</table>')
h.append('<h1>4. Pontos para a Ana decidir</h1><ul>'
         '<li>Recuperação de quem está fora do grupo nas Lives 2 a 4: o template <b>pb_2026_11_aq_agenda_v2</b> precisa ser criado (o atual tem a data da Live 1 fixa no texto).</li>'
         '<li>Falta 1 hora e ao vivo por API nas Lives 2 a 4: para todos (~R$ 665 cada) ou só para quem está no grupo (~R$ 440 cada).</li>'
         '<li>Live 3 (02/11): com ou sem API. Live 4: data a confirmar pelo Arthur.</li>'
         + ('' if SO_AQ else '<li>CPLs: faltam os links da transmissão e do checkout, o valor do dia 11, o título exato do CPL 2 e os 6 templates dos CPLs (a submeter depois dos links).</li>') +
         '<li>Grupo: as mensagens de véspera das lives e a ponte de 08/11 ainda não têm copy.</li></ul>')
h.append('<h1>5. Os envios, um a um</h1><p>Organizado por dia. Em cada dia, API, depois e-mail, depois grupo; em cada canal, primeiro 🟠 quem está fora do grupo, depois 🟢 quem está no grupo e por último ⚪ todos, em ordem de horário. Cada envio traz a ficha, a mensagem como chega e o campo de aprovação.</p>')
for i, dia in enumerate(dias, 1):
    h.append(f'<h1>5.{i} · {esc(dia.upper())}</h1>')
    for canal, nome in (('API', 'WHATSAPP API'), ('E-mail', 'E-MAIL'), ('Grupo', 'GRUPOS DE WHATSAPP')):
        ps = sorted([p for p in pecas if p['dia'] == dia and p['canal'] == canal], key=lambda p: (ORDEM[p['pub']], p['hora']))
        if not ps: continue
        h.append(f'<h2>{nome}</h2>')
        for p in ps: h.append(bloco(p))
h.append('</body></html>')
open(saida, 'w').write('\n'.join(h))
print(len(pecas), 'envios ·', len(dias), 'dias · API feito', rs(feito), '· a fazer ~', rs(falta))
