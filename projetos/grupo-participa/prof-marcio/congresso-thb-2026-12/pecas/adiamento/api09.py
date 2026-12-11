"""tipo: script
atualizado: 2026-12-11
Congresso THB · comunicado do adiamento por API (congresso-api-09, número 7946). Uma mensagem só, para inscritos e não inscritos.
Uso: api09.py tpl <img|txt|img2|txt2> | status | lista | teste <img|txt> | real <img|txt>. Marca quem recebeu e nunca reenvia. Listas fora do git."""
import collections, json, os, re, sys, time, urllib.request, urllib.error
W = os.path.expanduser('~/.local/share/congresso-adiamento'); ANT = os.path.expanduser('~/.local/share/congresso-semana')
C = os.path.expanduser('~/.config/')
IB, IK = os.environ['INFOBIP_BASE_URL'], os.environ['INFOBIP_API_KEY']
le = lambda p: open(C + p).read().strip()
FROM = le('infobip/remetente_7946')
DOM, SLUG = 'https://o.timeholdingbrasil.com.br/', 'comunicado-do-congresso-ap'
T = ('Olá, {{1}}. Comunicado sobre o 1º Congresso Online de Estruturação Patrimonial e de Negócios: o evento, que seria nos dias 11, 12 e 13 de dezembro, '
     'foi adiado para os dias 15, 16 e 17 de janeiro de 2027.\n\nSe você já se inscreveu, a sua inscrição continua valendo. '
     'Se ainda não se inscreveu, o prazo da sua isenção agora vai até 14/01.\n\nPara ver as novas datas ou fazer a sua inscrição, use o botão abaixo.\n\nProf. Marcio Carvalho de Sá')
# 11/12: txt_u1 (texto completo) voltou MARKETING às 14h4x; pela regra, refeito como aviso curto (T2), no molde da semana_isencao_img_u2 que passou
T2 = ('Olá, {{1}}. Aviso de mudança de data do 1º Congresso Online de Estruturação Patrimonial e de Negócios: os dias 11, 12 e 13 de dezembro '
      'passaram para 15, 16 e 17 de janeiro de 2027.\n\nSe você já se inscreveu, a sua inscrição continua valendo. Se ainda não se inscreveu, '
      'o prazo da sua isenção agora é 14/01. Para ver as novas datas, use o botão abaixo.\n\nProf. Marcio Carvalho de Sá')
NOME = {'img': 'congresso_thb_2026_12_adiamento_img_u1', 'txt': 'congresso_thb_2026_12_adiamento_txt_u1',
        'img2': 'congresso_thb_2026_12_adiamento_img_u2', 'txt2': 'congresso_thb_2026_12_adiamento_txt_u2'}
IMG = lambda: open(f'{W}/img_url').read().strip()
def http(m, url, body=None, h=None):
    r = urllib.request.Request(url, data=json.dumps(body).encode() if body else None, method=m,
        headers=h or {'Authorization': 'App ' + IK, 'Content-Type': 'application/json', 'Accept': 'application/json'})
    try:
        with urllib.request.urlopen(r, timeout=120) as x: return x.status, json.loads(x.read() or b'{}')
    except urllib.error.HTTPError as e: return e.code, e.read().decode()[:600]
def tpl(k):
    e = {'body': {'text': T2 if '2' in k else T, 'examples': ['Marcos']}, 'type': 'TEXT', 'buttons': [{'type': 'URL', 'text': 'Ver novas datas' if '2' in k else 'Ver datas e inscrição', 'url': DOM + '{{1}}', 'example': DOM + SLUG}]}
    if 'img' in k: e |= {'type': 'MEDIA', 'header': {'format': 'IMAGE', 'example': IMG()}}
    return {'name': NOME[k], 'language': 'pt_BR', 'category': 'UTILITY', 'structure': e}
def tel(t):
    d = re.sub(r'\D', '', t or '').lstrip('0')
    if len(d) in (10, 11): d = '55' + d
    if len(d) == 12 and d.startswith('55') and d[4] in '6789': d = d[:4] + '9' + d[4:]
    return d if len(d) == 13 and d.startswith('55') and d[4] == '9' else None
ESC = re.compile(r'advoca|advogad|escrit|socied|contab|ltda|associad|consult|holding|&| s/?s\b|eireli|\bme\b', re.I)
def nome1(n):
    n = (n or '').strip()
    return 'colega' if not n or ESC.search(n) else n.split()[0].capitalize()
def ac(l):
    b, k, o, r = le('activecampaign/base_url').rstrip('/'), le('activecampaign/api_key'), 0, []
    while True:
        s, d = http('GET', f'{b}/api/3/contacts?listid={l}&status=1&limit=100&offset={o}', h={'Api-Token': k})
        assert s == 200, (s, d)
        r += d['contacts']; o += 100
        if len(d['contacts']) < 100: return r
def msg(d, k):
    t = {'body': {'placeholders': [d['nome']]}, 'buttons': [{'type': 'URL', 'parameter': SLUG}]}
    if 'img' in k: t['header'] = {'type': 'IMAGE', 'mediaUrl': IMG()}
    return {'from': FROM, 'to': d['to'], 'callbackData': 'congresso-api-09', 'content': {'templateName': NOME[k], 'language': 'pt_BR', 'templateData': t}}
def lista():
    out, f = {}, collections.Counter()
    def add(t, nome, email, grupo):
        t = tel(str(t or ''))
        if not t: f[grupo + ': sem celular válido'] += 1
        elif t in out: f[grupo + ': repetido'] += 1
        else: out[t] = {'to': t, 'nome': nome1(nome), 'email': (email or '').lower().strip(), 'grupo': grupo}
    for c in ac(738): add(c.get('phone'), c.get('firstName'), c['email'], 'inscrito')
    for c in ac(741): add(c.get('phone'), c.get('firstName'), c['email'], 'lista 741')
    for c in json.load(open(f'{ANT}/api08.json')): add(c['to'], c.get('nome_completo') or c['nome'], c.get('email'), 'base THB')
    json.dump(list(out.values()), open(f'{W}/api09.json', 'w'), ensure_ascii=False)
    print('total', len(out), dict(collections.Counter(x['grupo'] for x in out.values())), '| fora', dict(f), '| custo até R$', round(len(out) * .08, 2))
def envia(modo, k):
    if modo == 'teste': fila = [{'to': re.sub(r'\D', '', le('infobip/' + a)), 'nome': n} for a, n in (('teste_1203', 'Marcos'), ('teste_arthur', 'Arthur'))]
    FA = f'{W}/enviados.json'; feitos = set(json.load(open(FA))) if os.path.exists(FA) else set()
    if modo == 'real': fila = [d for d in json.load(open(f'{W}/api09.json')) if d['to'] not in feitos]
    FB = f'{W}/bulks_{modo}.json'; bulks = json.load(open(FB)) if os.path.exists(FB) else []; st = collections.Counter()
    for i in range(0, len(fila), 100):
        lote = fila[i:i + 100]; s, res = http('POST', IB + '/whatsapp/1/message/template', {'messages': [msg(d, k) for d in lote]})
        if s != 200: print('PAROU no lote', i, s, res); break
        bulks.append(res.get('bulkId') or [m['messageId'] for m in res['messages']])
        for d, m in zip(lote, res['messages']):
            st[m['status']['groupName']] += 1
            if m['status']['groupName'] in ('PENDING', 'DELIVERED'): feitos.add(d['to'])
        json.dump(bulks, open(FB, 'w'))
        if modo == 'real': json.dump(sorted(feitos), open(FA, 'w'))
        time.sleep(.5)
    print(modo, k, dict(st), 'lotes', len(bulks), time.strftime('%H:%M:%S'))
if __name__ == '__main__':
    a = sys.argv[1]
    if a == 'tpl':
        for k in sys.argv[2:]: s, d = http('POST', f'{IB}/whatsapp/2/senders/{FROM}/templates', tpl(k)); print(k, s, (d.get('status'), d.get('category')) if isinstance(d, dict) else d)
    elif a == 'status':
        for t in http('GET', f'{IB}/whatsapp/2/senders/{FROM}/templates')[1]['templates']:
            if t['name'] in NOME.values(): print(t['name'], t['status'], t['category'])
    elif a == 'lista': lista()
    else: assert a in ('teste', 'real'); envia(a, sys.argv[2])
