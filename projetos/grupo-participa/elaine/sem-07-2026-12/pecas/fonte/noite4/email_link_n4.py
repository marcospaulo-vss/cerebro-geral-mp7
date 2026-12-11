"""tipo: script · atualizado: 2026-12-10
E054 · 16h27 · inscritos (lista 732): convite com o link da live do Dia 4 (ordem do Marcos 16h: "pode enviar o link ... no da Elaine").
Texto do artefato do replay (e-mail do depoimento 1, aprovado pelo Arthur); corte do cliente veio do Matheus em 10/12."""
import sys, os, json, urllib.request, time
sys.dont_write_bytecode = True; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); sys.path.insert(0, H + '/..')
sys.argv = [sys.argv[0]]
import precheckout_n4 as P, envio as E, visual_logo as V
q = P.q; S = 'assista-hoje-1930-n4-e'
if 'E054' in P.R: sys.exit('já')
WH = {'Api-Authorization': open(os.path.expanduser('~/.config/switchy/api_key')).read().strip(), 'Content-Type': 'application/json', 'User-Agent': 'mensageria'}
urllib.request.urlopen(urllib.request.Request('https://api.switchy.io/v1/links/create', json.dumps({'link': {'domain': E.DOM, 'id': S, 'url': f'https://www.youtube.com/watch?v=KLq6m5bflKA&utm_source=activecampaign&utm_medium=email&utm_campaign=sem-07-2026-12&utm_content={S}', 'title': 'sem-07 · dia 4 · E054', 'tags': ['sem-07-2026-12', 'cpl-4']}}).encode(), WH), timeout=60).read()
ass = '%FIRSTNAME%, você viu o fim do encontro de quarta?'; pre = 'O que um cliente disse sobre o pai depois de organizar tudo.'
ps = ['%FIRSTNAME%, na quarta à noite eu mostrei, no último encontro do Seminário, o caminho para a sua família não passar pelo inventário. Nem todo mundo conseguiu ficar até o fim, e por isso hoje, às 19h30, vou abrir uma nova oportunidade para você assistir.',
      'Antes, quero que você leia o que um cliente nosso disse sobre o pai, que organizou o patrimônio da família em vida: "Eu acho que meu pai hoje dorme mais tranquilo, sabendo que esse processo foi deixado desembaraçado. Eu acho que ele tinha muito medo de deixar a gente pra trás com problemas a serem resolvidos."',
      'É isso que eu quero para a sua família. O que mais dói não é o imposto, é ver os filhos deixarem de se falar, e a reforma tributária é o que colocou data nessa decisão.',
      'Hoje, quinta, às 19h30. O link já está no botão abaixo: assista junto com quem decide isso com você em casa.']
miolo = ''.join(V.p(q(x)) for x in ps) + V.botao(E.L(S), 'QUERO ASSISTIR HOJE ÀS 19H30', 54) + V.p('<i>Resultados individuais. Não são promessa de resultado.</i>') + V.p('Um beijo no coração. Fique com Deus.<br><b>Dra. Elaine Montenegro</b>')
corpo = V.pagina(q('Você viu o fim do encontro de quarta?'), q(pre), miolo, True, 'E054'); assert 'replay' not in corpo.lower() and ' aula' not in corpo.lower()
d = {'format': 'html', 'subject': ass, 'fromemail': 'apoio@advmais.com', 'fromname': 'Elaine Montenegro', 'reply2': 'apoio@advmais.com', 'priority': '3', 'charset': 'utf-8', 'encoding': 'quoted-printable', 'html': corpo, 'p[732]': '732'}
m = P.v1('message_add', d)['id']; P.v3('PUT', f'messages/{m}', {'message': {'preheader_text': pre}})
cp = P.v1('campaign_create', {'type': 'single', 'name': '[sem-07-2026-12] E-MAIL · E054 · DIA 4 · LINK DA LIVE', 'status': '1', 'public': '0', 'tracklinks': 'all', 'trackreads': '1', 'htmlunsub': '1', 'sdate': '2026-12-10 16:27:00', f'm[{m}]': '100', 'p[732]': '732'})
P.R['E054'] = {'hora': '16:27', 'camp': cp.get('id'), 'msg': m}; P.salva()
st = P.v3('GET', f"campaigns/{cp.get('id')}")['campaign']; print('E054', P.R['E054'], st['status'], st['sdate'])
for em in [x.strip() for x in open(os.path.expanduser('~/.config/teste_emails')) if x.strip()]: P.v1('campaign_send', {'email': em, 'campaignid': cp.get('id'), 'messageid': m, 'type': 'mime', 'action': 'test'})
