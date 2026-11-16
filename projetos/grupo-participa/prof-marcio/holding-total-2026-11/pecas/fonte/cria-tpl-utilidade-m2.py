"""HT33, Meteórico 2 e Fluxo da Isca: versões em Utilidade (formato de aviso) das APIs que faltam, pelo 7946.
Pedido de 16/11 15h: copies aprovadas, tudo tem que sair como Utilidade. Padrão que passou na API-1 (ht33_m2_api1_*_u):
motivo do contato, data, hora e acesso; sem tom de venda. A imagem do cabeçalho vai no envio (o exemplo aqui é só para a Meta).
Uso: python3 -I cria-tpl-utilidade-m2.py [--status] [nome ...]"""
import json, os, sys, urllib.request, urllib.error
IB = 'https://' + os.environ['INFOBIP_BASE_URL'].replace('https://', '')
H = {'Authorization': 'App ' + os.environ['INFOBIP_API_KEY'], 'Accept': 'application/json'}
FROM = open(os.path.expanduser('~/.config/infobip/remetente_7946')).read().strip()
IMG = 'https://gist.githubusercontent.com/marcospaulo-vss/aa50813bc4a2fa1e52bae49a6da26a44/raw/ht33_m2_api1_migalhas.jpg'
PDF = 'https://holdingtotal.com.br/cm3/fluxograma-de-montagem-holding-familiar.pdf'
RODAPE = 'Para não receber mais, responda SAIR'
GRUPO = {'type': 'URL', 'text': 'Quero entrar no grupo', 'url': 'https://o.holdingtotal.com.br/{{1}}', 'example': 'https://o.holdingtotal.com.br/api-03'}
PERFIL = [{'type': 'QUICK_REPLY', 'text': t} for t in ['Já trabalho', 'Quero começar', 'Só curiosidade']]
PERG = 'Para eu te enviar os próximos materiais certos, me conta: você já trabalha com holding familiar, pretende começar ou só tem curiosidade?'
ENC = ('No encontro, o Prof. Marcio explica a decisão do STF de outubro sobre a imunidade do ITBI na integralização de imóveis em holding, '
       'os limites da decisão e {cel}. Quem estiver no grupo recebe o plano de 7 dias do encontro.')
T = {
 'ht33_m2_api2_aluno_u': ('IMAGE', GRUPO, True,
  'Aviso: o encontro no grupo do Prof. Marcio Carvalho de Sá é amanhã, quarta-feira, 18/11, às 9h (horário de Brasília). A entrada no grupo fecha às 8h30.\n\n'
  '{{1}}, você está recebendo este aviso porque faz ou fez parte do Time Holding Brasil.\n\n' + ENC.format(cel='em qual das três células o imóvel entra') +
  '\n\nPara participar, entre no grupo pelo botão abaixo.'),
 'ht33_m2_api2_lead_u': ('IMAGE', GRUPO, True,
  'Aviso: o encontro no grupo do Prof. Marcio Carvalho de Sá é amanhã, quarta-feira, 18/11, às 9h (horário de Brasília). A entrada no grupo fecha às 8h30.\n\n'
  '{{1}}, você está recebendo este aviso porque se cadastrou em um conteúdo sobre holding familiar com o Prof. Marcio Carvalho de Sá.\n\n' + ENC.format(cel='qual célula usar') +
  '\n\nPara participar, entre no grupo pelo botão abaixo.'),
 'ht33_m2_api3_u': ('IMAGE', GRUPO, True,
  'Aviso: o encontro no grupo do Prof. Marcio Carvalho de Sá começa hoje, 18/11, às 9h (horário de Brasília). A entrada no grupo fecha às 8h30.\n\n'
  '{{1}}, você está recebendo este aviso porque recebeu o convite para este encontro.\n\n'
  'No encontro: a decisão do STF sobre o ITBI na holding, o que mudou, os limites e qual célula usar. Quem estiver no grupo às 9h recebe o plano de 7 dias do encontro.\n\n'
  'Para entrar, use o botão abaixo.'),
 'ht33_m2_aband_u': ('NONE', {'type': 'URL', 'text': 'Concluir minha inscrição', 'url': 'https://o.holdingtotal.com.br/{{1}}', 'example': 'https://o.holdingtotal.com.br/api-aband'}, True,
  '{{1}}, a sua inscrição no Holding Total (imersão ao vivo com o Prof. Marcio Carvalho de Sá, de 20 a 22/11) foi iniciada hoje e ainda não foi concluída.\n\n'
  'O link para concluir fica disponível até hoje, 18/11, às 22h (horário de Brasília).\n\n'
  'Se tiver alguma dificuldade, fale com a equipe pelos números oficiais. Nunca pedimos pagamento por outro caminho.'),
 'ht33_isca_v2_01_u': ('DOCUMENT', PERFIL, False,
  'Olá, {{1}}. Aqui está o fluxograma de montagem da holding familiar que você solicitou. É só tocar no arquivo acima para abrir.\n\n' + PERG),
 'ht33_isca_v2_00_retro_u': ('DOCUMENT', PERFIL, False,
  'Olá, {{1}}. Aqui está o fluxograma de montagem da holding familiar que você baixou nos últimos dias, para você consultar por aqui também. É só tocar no arquivo acima para abrir.\n\n' + PERG),
 'ht33_isca_v2_01_r24_u': ('DOCUMENT', PERFIL, False,
  '{{1}}, o fluxograma de montagem da holding familiar que você solicitou continua aqui, com os 18 passos, do primeiro contato até a entrega.\n\n' + PERG),
}
if '--status' in sys.argv:
    d = json.load(urllib.request.urlopen(urllib.request.Request(f'{IB}/whatsapp/2/senders/{FROM}/templates', headers=H), timeout=60))
    for t in sorted(d['templates'], key=lambda t: t['name']):
        if t['name'] in T: print(t['name'], t['status'], t['category'])
    sys.exit()
so = [a for a in sys.argv[1:] if not a.startswith('--')]
for nome, (cab, bot, rod, corpo) in T.items():
    if so and nome not in so: continue
    est = {'body': {'text': corpo, 'examples': ['Maria']}, 'buttons': bot if isinstance(bot, list) else [bot], 'type': 'TEXT' if cab == 'NONE' else 'MEDIA'}
    if cab == 'IMAGE': est['header'] = {'format': 'IMAGE', 'example': IMG}
    if cab == 'DOCUMENT': est['header'] = {'format': 'DOCUMENT', 'example': PDF}
    if rod: est['footer'] = {'text': RODAPE}
    r = urllib.request.Request(f'{IB}/whatsapp/2/senders/{FROM}/templates', data=json.dumps({'name': nome, 'language': 'pt_BR', 'category': 'UTILITY', 'structure': est}).encode(),
                               method='POST', headers={**H, 'Content-Type': 'application/json'})
    try:
        with urllib.request.urlopen(r, timeout=60) as x: d = json.loads(x.read()); print(nome, x.status, d.get('status'), d.get('category'), flush=True)
    except urllib.error.HTTPError as e: print(nome, e.code, e.read().decode()[:300], flush=True)
