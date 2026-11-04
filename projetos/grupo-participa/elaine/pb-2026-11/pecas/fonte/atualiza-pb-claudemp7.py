"""Preenche a planilha PB-CLAUDEMP7 (uma aba por tipo de informação). Só lê a planilha de leads. Rodar antes cruza-entradas-disparos.py.
API DISPAROS, E-MAIL AC e INGRESSO ETC vêm por IMPORTDATA do n8n; o resto é foto da hora em que este script roda (a aba LEIA-ME mostra quando).
Uso: python3 -I atualiza-pb-claudemp7.py <pasta do cruzamento>"""
import collections, csv, datetime as dt, json, os, re, sys, time, urllib.request
DEST, LEADS = '136kMts57PH5TlxhNATTUFOWA0FtY6y-uh_YgC5aOikc', '1UZQgSd1rd--uaaE_kyqvCoysKi5nAqfJOIpAq2uNRK0'
url, chave = open(os.path.expanduser('~/.config/planilha/ponte')).read().split()[:2]
PASTA = sys.argv[1]; BR = dt.timezone(dt.timedelta(hours=-3)); agora = dt.datetime.now(BR).strftime('%d/%m/%Y %H:%M')
def ponte(**p):
    r = json.load(urllib.request.urlopen(urllib.request.Request(url, data=json.dumps({'chave': chave, **p}).encode(), headers={'Content-Type': 'application/json'}), timeout=280))
    if not r.get('ok'): raise RuntimeError(r)
    return r['r']
def col(n):
    s = ''
    while n: n, m = divmod(n - 1, 26); s = chr(65 + m) + s
    return s
def grava(aba, linhas):
    w = max(len(l) for l in linhas); linhas = [[('' if c is None else c) for c in l] + [''] * (w - len(l)) for l in linhas]
    ponte(op='limpar', id=DEST, intervalo=f"'{aba}'!A1:{col(w)}{len(linhas) + 500}")
    for i in range(0, len(linhas), 1500):
        b = linhas[i:i + 1500]; ponte(op='gravar', id=DEST, intervalo=f"'{aba}'!A{i + 1}:{col(w)}{i + len(b)}", valores=b)
    print(aba, len(linhas) - 1, flush=True)
def norm(t):
    t = re.sub(r'\D', '', str(t or '')).lstrip('0')
    if len(t) in (10, 11): t = '55' + t
    if len(t) == 12 and t.startswith('55') and t[4] in '6789': t = t[:4] + '9' + t[4:]
    return t if len(t) == 13 and t.startswith('55') and t[4] == '9' else None
def bloco(aba, passo, fim):
    out = []
    for a in range(2, fim, passo):
        try: out += [x for x in ponte(op='ler', id=LEADS, intervalo=f'{aba}!A{a}:AT{a + passo - 1}') if any(x)]
        except RuntimeError: break
    return out
H = ponte(op='ler', id=LEADS, intervalo='Leads!A1:AT1')[0]; ix = {n: i for i, n in reversed(list(enumerate(H)))}
pes, cad = {}, collections.Counter()
for x in bloco('Leads', 5000, 24000):
    g = lambda n: x[ix[n]] if ix[n] < len(x) else ''
    pub = {'MQL': 'VIP', 'GERAL': 'GERAL'}.get(g('Campanha esperada'), 'sem público'); cad['Cadastros', pub] += 1; cad[{'Sim': 'No grupo', 'Nao': 'Nunca entrou', 'Saiu': 'Saíram do grupo'}.get(g('No grupo'), 'Sem informação'), pub] += 1
    t = norm(g('Telefone normalizado') or g('Telefone'))
    if t: pes.setdefault(t, {'nome': g('Nome').strip(), 'email': g('Email').strip().lower(), 'mql': g('MQL'), 'faixa': g('Faixa de patrimonio'), 'pub': pub, 'no': g('No grupo')})
nk = open(os.path.expanduser('~/.config/n8n/api_key')).read().strip(); sair, cur = [], None
while True:
    d = json.load(urllib.request.urlopen(urllib.request.Request('https://n8n.grupoparticipa.app.br/api/v1/data-tables/WBKD4nFRvMeFJ1dC/rows?limit=250' + (f'&cursor={cur}' if cur else ''), headers={'X-N8N-API-KEY': nk}), timeout=60))
    sair += d['data']; cur = d.get('nextCursor')
    if not cur: break
tsair = {norm(r.get('telefone')) for r in sair} - {None}
errados = list(csv.DictReader(open(os.path.expanduser('~/Downloads/pb-sair-e-numero-errado-2026-10-29/pb-numero-errado.csv'), encoding='utf-8-sig')))
terr = {r['telefone_normalizado'] for r in errados if r['telefone_normalizado']}
# INSCRITOS
L = [['', 'TOTAL', 'VIP', 'GERAL', 'SEM PÚBLICO']]
for n in ('Cadastros', 'No grupo', 'Nunca entrou', 'Saíram do grupo', 'Sem informação'):
    L.append([n, sum(cad[n, p] for p in ('VIP', 'GERAL', 'sem público'))] + [cad[n, p] for p in ('VIP', 'GERAL', 'sem público')])
L += [[], ['Pessoas únicas com telefone válido', len(pes)], ['Pediram para sair da API', len(tsair & set(pes))], ['Número errado (sem WhatsApp, 29/10)', len(terr & set(pes))], ['Podem receber API', len(set(pes) - tsair - terr)], [], ['Foto de', agora]]
grava('INSCRITOS', L)
# RESUMO
r = json.load(open(f'{PASTA}/resumo.json'))
L = [['DISPARO', 'LISTA VIP', 'LISTA GERAL', 'ENTROU VIP', 'ENTROU GERAL', 'ENTROU EM 2 H', 'TOTAL', '% DA LISTA', 'CUSTO (R$)', 'CUSTO POR ENTRADA (R$)', 'LISTA USADA']]
for x in r: L.append([x['disparo'], x['lista_vip'], x['lista_geral'], x['entrou_vip'], x['entrou_geral'], x['entrou_2h'], x['total'], f"{100 * x['total'] / (x['lista_vip'] + x['lista_geral']):.1f}%".replace('.', ','), str(x['custo']).replace('.', ','), str(x['custo_por_entrada']).replace('.', ','), x['lista']])
L += [[], ['Critério: a entrada vai para o último disparo com botão do grupo que a pessoa recebeu, até 48 h depois. Indica que entrou depois da mensagem, não prova a causa.'], ['Sem lista salva: recuperação de 22/10 e vídeo de 30 e 31/10. O custo usa R$ 0,07 por pessoa da lista.'], ['Foto de ' + agora]]
grava('RESUMO RECUPERAÇÃO', L)
# ENTRADAS
E = list(csv.DictReader(open(f'{PASTA}/pb-entradas-por-disparo.csv', encoding='utf-8-sig')))
K = ['nome', 'telefone', 'email', 'publico_do_disparo', 'disparo', 'entrou_em', 'horas_depois', 'grupo', 'disparos_recebidos', 'saiu_depois', 'mql', 'faixa', 'pagina']
grava('ENTRADAS POR DISPARO', [['NOME', 'TELEFONE', 'E-MAIL', 'PÚBLICO', 'DISPARO', 'ENTROU EM', 'HORAS DEPOIS', 'GRUPO', 'DISPAROS RECEBIDOS', 'SAIU DEPOIS', 'MQL', 'FAIXA', 'PÁGINA']] + [[l[k].replace('.', ',') if k == 'horas_depois' else l[k] for k in K] for l in E])
# RECEBEU E NÃO ENTROU (disparo de 03/11)
ent = {l['telefone'] for l in E if l['disparo'].startswith('03/11')}; L = [['NOME', 'TELEFONE', 'E-MAIL', 'PÚBLICO', 'MQL', 'FAIXA', 'PEDIU PARA SAIR DEPOIS']]
for pub, f in (('VIP', 'lista_vip.json'), ('GERAL', 'lista_geral.json')):
    for t in json.load(open(os.path.expanduser('~/Downloads/pb-rec-f6-2026-11-03/') + f)):
        t2 = norm(t)
        if t2 in ent or pes.get(t2, {}).get('no') == 'Sim': continue
        i = pes.get(t2, {}); L.append([i.get('nome', ''), t2, i.get('email', ''), pub, i.get('mql', ''), i.get('faixa', ''), 'sim' if t2 in tsair else ''])
grava('RECEBEU E NÃO ENTROU', L)
# GRUPO POR DIA
C = collections.Counter(); ult = ''
NOME = {'ghhxTMHVdshxNiFkDs6r': 'VIP', 'leLpKuo5JJnax63biG07': 'GERAL'}
for x in bloco('Ingressos Whatsapp', 4000, 24000):
    if not x[0]: continue
    try: w = dt.datetime.fromisoformat(x[0].replace('Z', '+00:00')).astimezone(BR)
    except ValueError: continue
    p = NOME.get(x[3]);
    if p: C[w.strftime('%Y-%m-%d'), p, x[7].endswith('added')] += 1; ult = max(ult, x[0])
dias = sorted({k[0] for k in C}, reverse=True)
L = [['DIA', 'VIP ENTROU', 'VIP SAIU', 'GERAL ENTROU', 'GERAL SAIU', 'SALDO DO DIA']]
for d in dias:
    a, b, c, e = C[d, 'VIP', True], C[d, 'VIP', False], C[d, 'GERAL', True], C[d, 'GERAL', False]
    L.append([f'{d[8:]}/{d[5:7]}/{d[:4]}', a, b, c, e, a - b + c - e])
L += [[], ['Fonte: aba Ingressos Whatsapp da planilha de leads. Último evento lido: ' + ult]]
grava('GRUPO POR DIA', L)
# CLIQUES
k = open(os.path.expanduser('~/.config/switchy/api_key')).read().strip()
q = {'query': '{ links(where:{domain:{_eq:"o.patrimoniobrasil.com.br"}}, order_by:{createdDate:desc}, limit:300){ id clicks title url createdDate } }'}
ls = json.load(urllib.request.urlopen(urllib.request.Request('https://graphql.switchy.io/v1/graphql', data=json.dumps(q).encode(), headers={'Api-Authorization': k, 'Content-Type': 'application/json'}), timeout=60))['data']['links']
grava('CLIQUES SWITCHY', [['LINK', 'CLIQUES', 'TÍTULO', 'DESTINO', 'CRIADO EM', 'FOTO DE']] + [[l['id'], l['clicks'], l['title'], l['url'], l['createdDate'][:10], agora] for l in ls])
# SAÍRAM
L = [['NOME', 'TELEFONE', 'E-MAIL', 'PÚBLICO', 'QUANDO', 'É LEAD DO PB']]
vistos = set()
for r in sorted(sair, key=lambda z: str(z.get('quando')), reverse=True):
    t = norm(r.get('telefone'))
    if t in vistos: continue
    vistos.add(t); i = pes.get(t, {}); L.append([i.get('nome', ''), t or r.get('telefone'), i.get('email', ''), i.get('pub', ''), r.get('quando'), 'sim' if t in pes else 'não'])
grava('SAÍRAM DA API', L)
# NÚMERO ERRADO
grava('NÚMERO ERRADO', [['NOME', 'E-MAIL', 'TELEFONE CADASTRADO', 'PÚBLICO', 'MQL', 'NO GRUPO', 'TIPO', 'DETALHE']] + [[r['nome'], r['email'], r['telefone_cadastrado'], r['publico'], r['mql'], r['no_grupo'], r['tipo'], r['detalhe']] for r in errados])
# FÓRMULAS
ponte(op='gravar', id=DEST, intervalo="'API DISPAROS'!A1", valores=[['=QUERY(IMPORTDATA("https://n8n.grupoparticipa.app.br/webhook/sem-atm-27-painel-ac666744d5db");"select * where Col1 contains \'pb-\' or Col1 contains \'pb_\' or Col1 = \'disparo\'";1)']])
ponte(op='gravar', id=DEST, intervalo="'E-MAIL AC'!A1", valores=[['=IMPORTDATA("https://n8n.grupoparticipa.app.br/webhook/pb-2026-11-email-72915f5b7cae")']])
grava('LEIA-ME', [['PB-CLAUDEMP7 · tudo o que o Claude coleta do Patrimônio Brasil'], ['Atualizado em ' + agora + '. Abas marcadas como foto só mudam quando o Claude roda a atualização.'], [],
  ['ABA', 'O QUE TEM', 'DE ONDE VEM', 'ATUALIZA'],
  ['INSCRITOS', 'Cadastros, no grupo, fora, saíram, quem pode receber API', 'Planilha de leads + lista de saída', 'foto'],
  ['RESUMO RECUPERAÇÃO', 'Cada disparo: lista, entradas, % e custo por entrada', 'Cruzamento', 'foto'],
  ['ENTRADAS POR DISPARO', 'Nome de quem entrou e depois de qual disparo', 'Ingressos Whatsapp + listas de envio', 'foto'],
  ['RECEBEU E NÃO ENTROU', 'Quem recebeu a mensagem de 03/11 e continua fora (base do próximo toque)', 'Lista de envio + cruzamento', 'foto'],
  ['GRUPO POR DIA', 'Entradas e saídas por dia, VIP e GERAL', 'Ingressos Whatsapp', 'foto'],
  ['INGRESSO ETC', 'Eventos do SendFlow desde 03/11 19h51, por dia', 'Sendhook → n8n', 'sozinha'],
  ['API DISPAROS', 'Cada disparo: enviados, entregues, pendentes, falhas', 'Infobip → n8n', 'sozinha'],
  ['CLIQUES SWITCHY', 'Cliques por link do PB', 'Switchy', 'foto'],
  ['E-MAIL AC', 'Cada campanha: enviados, aberturas, cliques, descadastros', 'ActiveCampaign → n8n', 'sozinha'],
  ['SAÍRAM DA API', 'Quem pediu para sair, com a data', 'Lista de saída do 2976', 'foto'],
  ['NÚMERO ERRADO', 'Número inválido ou sem WhatsApp (relatório de 29/10)', 'Infobip + planilha de leads', 'foto de 29/10']])
