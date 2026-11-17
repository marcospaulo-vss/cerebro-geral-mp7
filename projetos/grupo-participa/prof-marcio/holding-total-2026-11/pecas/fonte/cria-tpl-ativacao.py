"""HT33, Ativação dos compradores (ATIV-API-01 a 05, Utilidade) e convite aos aptos a renovar o THB (CONVITE-API-01, Marketing), pelo 7946.
Texto palavra por palavra da aba "Ativação HT33" do painel (copy/ativacao-ht33/painel-ativacao-ht33.md). Em revisão do Arthur: cadastrar não é enviar.
Em 16/11 17h45: senha do Óbvio (12345678) na api05 → api05b; convite em Utilidade por ordem do Marcos Paulo (ht33_ativ_convite_thb_m fica fora de uso).
16/11 18h: a Meta passou a convite_thb_u para Marketing; versão em formato de aviso (convite_thb_aviso_u) por ordem dele, só para quem não recebeu a M2-API-1.
17/11 10h35: api05c com o passo a passo do check-in (1 a 4), sem "no grupo" (pedido dele).
17/11 11h30: api03b e api04b em formato de aviso (a Meta passou api03_u e api04_u para Marketing), ordem dele.
Uso: python3 -I cria-tpl-ativacao.py [--status] [chave ...]"""
import json, os, sys, urllib.request, urllib.error
IB = 'https://' + os.environ['INFOBIP_BASE_URL'].replace('https://', '')
H = {'Authorization': 'App ' + os.environ['INFOBIP_API_KEY'], 'Accept': 'application/json'}
FROM = open(os.path.expanduser('~/.config/infobip/remetente_7946')).read().strip()
PRE = 'ht33_ativ_'
G = ('Entrar no grupo', 'https://o.holdingtotal.com.br/entre-no-grupo-da-imersao-ap')
C = ('Fazer o check-in', 'https://o.holdingtotal.com.br/faca-seu-checkin-ap')
V = ('Quero ver os detalhes', 'https://o.holdingtotal.com.br/volte-para-o-holding-total-ap')
T = {
 'api01': ('UTILITY', G, None, 'Olá, {{1}}. Sua inscrição na Imersão Holding Total está confirmada. Parabéns pela decisão.\n\nSão três dias ao vivo comigo, de 20 a 22/11, das 10h às 18h (horário de Brasília), pelo Zoom.\n\nAgora, o primeiro passo: entre no grupo de WhatsApp dos participantes. É por lá que chegam os avisos e os links de cada dia. Toque no botão abaixo.\n\nDepois do grupo, vem o segundo passo: o check-in no Óbvio, a plataforma onde você confirma a sua presença e por onde vai acessar a imersão. O link está na descrição do grupo.\n\nProf. Marcio'),
 'api02': ('UTILITY', G, None, 'Olá, {{1}}. Passando para lembrar do primeiro passo da sua inscrição na Imersão Holding Total: entrar no grupo de WhatsApp dos participantes.\n\nÉ lá que chegam os avisos e os links dos três dias, de 20 a 22/11. Leva menos de um minuto: toque no botão abaixo e, no WhatsApp, em "Entrar no grupo".\n\nProf. Marcio'),
 'api03': ('UTILITY', G, None, 'Olá, {{1}}. Ainda não vi você no grupo dos participantes da Imersão Holding Total.\n\nÉ por lá que eu falo com a turma antes e durante os três dias, de 20 a 22/11. Os avisos e os links chegam primeiro no grupo.\n\nToque no botão abaixo para entrar. Depois, o link do check-in no Óbvio está na descrição do grupo.\n\nProf. Marcio'),
 'api04': ('UTILITY', G, None, 'Olá, {{1}}. Este é o meu último lembrete por aqui, e eu mando com carinho: você ainda não entrou no grupo dos participantes da Imersão Holding Total.\n\nEu quero você com a gente de 20 a 22/11, sem perder nenhum aviso. Toque no botão abaixo para entrar e, em seguida, faça o check-in no Óbvio pelo link da descrição do grupo.\n\nSe tiver qualquer dificuldade, responda esta mensagem que a equipe te ajuda.\n\nProf. Marcio'),
 'api05b': ('UTILITY', C, None, 'Olá, {{1}}. Que bom ter você no grupo dos participantes da Imersão Holding Total.\n\nAgora só falta o check-in no Óbvio. É por ele que você confirma a sua presença e acessa a imersão, de 20 a 22/11.\n\nToque no botão abaixo, entre com o mesmo e-mail da compra e confirme. Na primeira vez, a senha é 12345678. Leva poucos minutos.\n\nProf. Marcio'),
 'api05c': ('UTILITY', C, None, 'Olá, {{1}}. Que bom ter você na Imersão Holding Total.\n\nAgora só falta o check-in no Óbvio. É por ele que você confirma a sua presença e acessa a imersão, de 20 a 22/11.\n\nComo fazer:\n1. Toque em Fazer o check-in, abaixo.\n2. Entre com o mesmo e-mail que você usou na compra.\n3. Na primeira vez, a senha é 12345678.\n4. Confirme a sua presença.\n\nProf. Marcio'),
 'api03b': ('UTILITY', G, None, 'Aviso: a Imersão Holding Total começa sexta-feira, 20/11, às 10h (horário de Brasília), ao vivo pelo Zoom.\n\n{{1}}, você está recebendo este aviso porque a sua inscrição está confirmada e a sua entrada no grupo dos participantes ainda está pendente.\n\nOs avisos e os links de acesso de cada dia são enviados no grupo. Para entrar, use o botão abaixo. Depois, faça o check-in no Óbvio pelo link da descrição do grupo (na primeira vez, a senha é 12345678).'),
 'api04b': ('UTILITY', G, None, 'Aviso: último lembrete sobre o grupo dos participantes da Imersão Holding Total, de 20 a 22/11, das 10h às 18h (horário de Brasília), pelo Zoom.\n\n{{1}}, a sua inscrição está confirmada, mas a sua entrada no grupo ainda está pendente. É no grupo que chegam os links de acesso de cada dia.\n\nPara entrar, use o botão abaixo. Em caso de dificuldade, responda esta mensagem.'),
 'convite_thb': ('UTILITY', V, 'Para não receber mais, responda SAIR', 'Olá, {{1}}. Aqui é o Prof. Marcio. Você já caminhou com a gente no Time Holding Brasil, então eu quis te escrever pessoalmente.\n\nEm 19/10, o STF julgou o Tema 1.348 e confirmou que a imunidade do ITBI, na hora de levar o imóvel para a holding, vale qualquer que seja a atividade da empresa. Inclusive para a holding que aluga imóvel.\n\nPor isso 2027 vai ser o ano da holding familiar. E o seu cliente vai ligar perguntando.\n\nDe 20 a 22/11, eu faço a Imersão Holding Total: três dias ao vivo, pelo Zoom, para colocar essa decisão dentro do método que você já conhece. Eu gostaria muito de ter você de volta.'),
 'convite_thb_aviso': ('UTILITY', ('Ver os detalhes', 'https://o.holdingtotal.com.br/volte-para-o-holding-total-ap'), 'Para não receber mais, responda SAIR', 'Aviso: a Imersão Holding Total, com o Prof. Marcio Carvalho de Sá, acontece de 20 a 22/11, das 10h às 18h (horário de Brasília), ao vivo pelo Zoom.\n\n{{1}}, você está recebendo este aviso porque fez parte do Time Holding Brasil.\n\nA imersão inclui a decisão do STF de 19/10 (Tema 1.348) sobre a imunidade do ITBI na integralização de imóveis na holding.\n\nOs detalhes da inscrição estão no botão abaixo.'),
}
if '--status' in sys.argv:
    d = json.load(urllib.request.urlopen(urllib.request.Request(f'{IB}/whatsapp/2/senders/{FROM}/templates', headers=H), timeout=60))
    for t in sorted(d['templates'], key=lambda t: t['name']):
        if t['name'].startswith(PRE): print(t['name'], t['status'], t['category'])
    sys.exit()
so = [a for a in sys.argv[1:] if not a.startswith('--')]
for k, (cat, (bt, url), rod, corpo) in T.items():
    if so and k not in so: continue
    est = {'body': {'text': corpo, 'examples': ['Maria']}, 'buttons': [{'type': 'URL', 'text': bt, 'url': url}], 'type': 'TEXT'}
    if rod: est['footer'] = {'text': rod}
    nome = PRE + k + ('_u' if cat == 'UTILITY' else '_m')
    r = urllib.request.Request(f'{IB}/whatsapp/2/senders/{FROM}/templates', data=json.dumps({'name': nome, 'language': 'pt_BR', 'category': cat, 'structure': est}).encode(), method='POST', headers={**H, 'Content-Type': 'application/json'})
    try:
        with urllib.request.urlopen(r, timeout=60) as x: d = json.loads(x.read()); print(nome, x.status, d.get('status'), d.get('category'), flush=True)
    except urllib.error.HTTPError as e: print('ERRO', nome, e.code, e.read()[:300], flush=True)
