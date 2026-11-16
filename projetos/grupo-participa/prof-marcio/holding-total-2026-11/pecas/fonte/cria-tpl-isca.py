"""HT33, Fluxo da Isca (painel "Envios do Meteórico 1 e 2", aba Fluxo da Isca): templates da entrada, da RETRO e das retentativas.
Remetente: final 7946 (Holding Total), lido de ~/.config/infobip/remetente_7946.
Os botões são de resposta rápida; o código de cada botão (ISCA_...) vai no envio, não no template, e é ele que diz o ramo ao n8n.
Os convites R24 e R48 dos ramos Já trabalho e Quero começar ficam fora até ter data, preço e encerramento do HT34.
Uso: python3 -I cria-tpl-isca.py [--status] [nome ...]"""
import json, os, sys, time, urllib.request, urllib.error
IB, IK = os.environ['INFOBIP_BASE_URL'], os.environ['INFOBIP_API_KEY']
FROM = open(os.path.expanduser('~/.config/infobip/remetente_7946')).read().strip()
IB = 'https://' + IB.replace('https://', '')
H = {'Authorization': 'App ' + IK, 'Accept': 'application/json'}
PRE = 'ht33_isca_'
PDF = 'https://holdingtotal.com.br/cm3/fluxograma-de-montagem-holding-familiar.pdf'
RODAPE = 'Para parar de receber mensagens, digite SAIR.'
PERFIL = ['Já trabalho', 'Quero começar', 'Só curiosidade']
RAMO = ['Me explica', 'Tenho uma dúvida']
CURIO = ['Como profissional', 'Para minha família', 'Só curiosidade mesmo']
FAMILIA = ['Quero conversar', 'Agora não']
PERG = 'você já trabalha com holding familiar, pretende começar ou só tem curiosidade?'
# nome: (categoria, cabeçalho em PDF?, botões, corpo)
T = {
 '01': ('UTILITY', True, PERFIL,
  'Olá, {{1}}, tudo bem? Aqui é o Prof. Marcio.\n\nO seu fluxograma está pronto. Eu te enviei por e-mail, mas, se quiser pegar por aqui, é só tocar no arquivo acima para abrir.\n\nAntes, deixa eu te perguntar: ' + PERG),
 '00_retro': ('UTILITY', True, PERFIL,
  'Olá, {{1}}, tudo bem? Aqui é o Prof. Marcio.\n\nNos últimos dias você baixou o meu fluxograma de montagem da holding familiar. Deixei ele aqui também: é só tocar no arquivo acima para abrir.\n\nAgora deixa eu te perguntar: ' + PERG),
 # texto neutro ("continua de pé", sem "de ontem") para servir também à RETRO-R24 de quinta, como o painel sugere
 '01_r24': ('UTILITY', True, PERFIL,
  '{{1}}, o seu fluxograma ficou aqui, com os 18 passos da holding familiar, do primeiro contato até a entrega.\n\nE a minha pergunta continua de pé: ' + PERG),
 # 01_r24b: texto exato do painel (com "de ontem"); a 01_r24 tinha tirado "de ontem" sem ordem e fica fora de uso
 '01_r24b': ('UTILITY', True, PERFIL,
  '{{1}}, o seu fluxograma ficou aqui, com os 18 passos da holding familiar, do primeiro contato até a entrega.\n\nE a minha pergunta de ontem continua de pé: ' + PERG),
 '01_r48': ('MARKETING', False, PERFIL,
  '{{1}}, esta é a minha última mensagem sobre o fluxograma.\n\nEm outubro o STF decidiu uma coisa sobre holding familiar que quase ninguém entendeu, e ela muda a conversa com as famílias em 2027.\n\nSe quiser que eu te conte, toque na opção que mais combina com você.'),
 'jt01_r24': ('MARKETING', False, RAMO,
  '{{1}}, ontem eu comecei a te contar o que o STF decidiu sobre o ITBI na holding.\n\nFicou faltando a parte mais importante para quem já atua: onde a imunidade ainda cai. Quer que eu continue?'),
 'jt01_r48': ('MARKETING', False, RAMO,
  '{{1}}, o seu cliente com imóvel vai perguntar sobre a decisão do STF. Se quiser chegar a 2027 com a resposta pronta, toque abaixo e eu te mostro.'),
 'qc01_r24': ('MARKETING', False, RAMO,
  '{{1}}, ontem eu te contei por que 2027 é o ano de começar com holding familiar.\n\nFicou faltando o caminho até a primeira holding entregue. Quer que eu continue?'),
 'qc01_r48': ('MARKETING', False, RAMO,
  '{{1}}, a regra mudou em outubro e é nova para todo mundo. Se quiser começar 2027 sabendo o caminho, toque abaixo e eu te mostro.'),
 'cu01_r24': ('MARKETING', False, CURIO,
  '{{1}}, ontem eu te perguntei se você está olhando a holding familiar como profissional ou para o patrimônio da sua família. Toque abaixo que eu sigo daqui.'),
 'cu01_r48': ('MARKETING', False, CURIO,
  '{{1}}, esta é a minha última mensagem. Se a holding familiar ainda te interessa, como profissional ou para a sua família, toque abaixo.'),
 'cufam_r24': ('MARKETING', False, FAMILIA,
  '{{1}}, ontem eu te falei do diagnóstico do patrimônio da família. Quer que alguém da equipe converse com você?'),
 'cufam_r48': ('MARKETING', False, FAMILIA,
  '{{1}}, esta é a minha última mensagem sobre o patrimônio da sua família. Se quiser conversar, é só tocar abaixo.'),
}
if '--status' in sys.argv:
    d = json.load(urllib.request.urlopen(urllib.request.Request(f'{IB}/whatsapp/2/senders/{FROM}/templates', headers=H), timeout=60))
    for t in sorted(d['templates'], key=lambda t: t['name']):
        if t['name'].startswith(PRE): print(t['name'], t['status'], t['category'])
    sys.exit()
so = [a for a in sys.argv[1:] if not a.startswith('--')]
for k, (cat, pdf, bots, corpo) in T.items():
    if so and k not in so: continue
    est = {'body': {'text': corpo, 'examples': ['Maria']}, 'footer': {'text': RODAPE},
           'buttons': [{'type': 'QUICK_REPLY', 'text': b} for b in bots], 'type': 'MEDIA' if pdf else 'TEXT'}
    if pdf: est['header'] = {'format': 'DOCUMENT', 'example': PDF}
    nome = PRE + k
    r = urllib.request.Request(f'{IB}/whatsapp/2/senders/{FROM}/templates', data=json.dumps({'name': nome, 'language': 'pt_BR', 'category': cat, 'structure': est}).encode(),
                               method='POST', headers={**H, 'Content-Type': 'application/json'})
    try:
        with urllib.request.urlopen(r, timeout=60) as x: d = json.loads(x.read()); print(nome, x.status, d.get('status'), d.get('category'), flush=True)
    except urllib.error.HTTPError as e: print(nome, e.code, e.read().decode()[:300], flush=True)
    time.sleep(1)
