"""HT33, Meteórico 2: M2-API-1-BASE (17/11), a M2-API-1 de ontem para o resto da base (listas 02 a 12).
Mesma marcação da M2-API-1 (~/ht-agenda/ht33-m2-api1): quem recebeu ontem não recebe de novo; quem está em duas listas recebe uma vez.
Base original: M2-API-1 (16/11), versões de aviso em Utilidade, pelo 7946.
Alunos (listas 03 e 04): ht33_m2_api1_aluno_u. Leads (listas 02, 06, 08 e 10): ht33_m2_api1_lead_u.
Cada lista leva o próprio link da planilha de links trackeados (o.holdingtotal.com.br/api-NN, grupo do meteórico), no botão de URL dinâmica.
Fora: quem pediu SAIR e quem comprou o HT33 (mesma regra do envia-d3-video.py, de onde vêm norm, lista de SAIR e compradores).
Marcação dos aceitos em <pasta>/lista_NN.json, fora do git: quem já recebeu nunca recebe de novo.
Uso: <venv com openpyxl>/python -I envia-m2-api1.py --contar | --envio <pasta>"""
import glob, json, os, sys, time, urllib.request, urllib.error
import openpyxl
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.argv, args = [sys.argv[0], 'ht33_m2_api1_lead_u', '--nada'], sys.argv[1:]
d3 = {'__file__': os.path.join(AQUI, 'envia-d3-video.py')}
exec(compile(open(os.path.join(AQUI, 'envia-d3-video.py')).read().split('modo = sys.argv[2]')[0], 'envia-d3-video.py', 'exec'), d3)
IB, H, FROM, TESTE = d3['IB'], d3['H'], d3['FROM'], d3['TESTE']
IMG = 'https://gist.githubusercontent.com/marcospaulo-vss/aa50813bc4a2fa1e52bae49a6da26a44/raw/ht33_m2_api1_migalhas.jpg'
LISTAS = {'09': 'ht33_m2_api1_aluno_u', '03': 'ht33_m2_api1_aluno_u', '04': 'ht33_m2_api1_aluno_u', '02': 'ht33_m2_api1_lead_u', '06': 'ht33_m2_api1_lead_u', '08': 'ht33_m2_api1_lead_u', '10': 'ht33_m2_api1_lead_u', '05': 'ht33_m2_api1_lead_u', '07': 'ht33_m2_api1_lead_u', '11': 'ht33_m2_api1_lead_u', '12': 'ht33_m2_api1_lead_u'}

def por_lista(nn, validos):
    f = glob.glob(os.path.expanduser(f'~/Downloads/{nn} - *.xlsx'))[0]
    ws = openpyxl.load_workbook(f, read_only=True, data_only=True)['Telefone válido']
    out = {}
    for r in list(ws.iter_rows(values_only=True))[1:]:
        t = d3['norm'](r[1])
        if t and t in validos: out.setdefault(t, d3['primeiro'](r[0]))
    return out

def status():
    d = json.load(urllib.request.urlopen(urllib.request.Request(f'{IB}/whatsapp/2/senders/{FROM}/templates', headers=H), timeout=120))
    return {t['name']: (t['status'], t['category']) for t in d['templates'] if t['name'] in set(LISTAS.values())}

def enviar(tels, tpl, slug, bulk):
    msgs = [{'from': FROM, 'to': t, 'callbackData': bulk, 'content': {'templateName': tpl, 'language': 'pt_BR', 'templateData': {
        'body': {'placeholders': [n]}, 'header': {'type': 'IMAGE', 'mediaUrl': IMG}, 'buttons': [{'type': 'URL', 'parameter': slug}]}}} for t, n in tels.items()]
    aceitos, rej = [], {}
    for i in range(0, len(msgs), 100):
        req = urllib.request.Request(IB + '/whatsapp/1/message/template', data=json.dumps({'bulkId': bulk, 'messages': msgs[i:i + 100]}).encode(), method='POST', headers=H)
        try: resp = json.loads(urllib.request.urlopen(req, timeout=120).read())
        except urllib.error.HTTPError as e: print('bloco', i // 100 + 1, 'recusado:', e.code, e.read()[:200], flush=True); continue
        except Exception as e: print('bloco', i // 100 + 1, 'sem resposta (conta como enviado):', e, flush=True); aceitos += [m['to'] for m in msgs[i:i + 100]]; continue
        for m in resp.get('messages', []):
            if m['status']['groupName'] == 'PENDING': aceitos.append(m['to'])
            else: rej[m['status']['name']] = rej.get(m['status']['name'], 0) + 1
        time.sleep(1)
    print(time.strftime('%H:%M:%S'), f'{bulk}: {len(aceitos)} aceitos, rejeitados {rej}', flush=True)
    return aceitos

validos, cont = d3['lista']()
print(json.dumps(cont, ensure_ascii=False), flush=True)
st = status(); print(st, flush=True)
pasta = args[1] if len(args) > 1 else os.path.expanduser('~/ht-agenda/ht33-m2-api1')
ja = set()
for f in glob.glob(f'{pasta}/lista_*.json'): ja |= set(json.load(open(f)))
print('já receberam a M2-API-1:', len(ja), flush=True)
total = 0
if args[0] == '--envio':
    os.makedirs(pasta, exist_ok=True); os.makedirs(pasta, exist_ok=True)
    if any(v != ('APPROVED', 'UTILITY') for v in st.values()) or len(st) < 2: print('NÃO ENVIADO: template fora de Utilidade aprovada'); sys.exit(1)
for nn, tpl in LISTAS.items():
    tels = {t: n for t, n in por_lista(nn, validos).items()}
    if args[0] == '--contar':
        sel = [t for t in tels if t not in ja]; ja |= set(sel); total += len(sel); print(nn, tpl, 'na lista', len(tels), 'a enviar', len(sel), flush=True); continue
    if os.path.exists(f'{pasta}/PARAR'): print('PARADO pelo arquivo PARAR'); break
    sel = {t: n for t, n in tels.items() if t not in ja}
    if nn == '09': sel[TESTE] = 'Marcos'  # o 1203 recebe junto com a base
    print('lista', nn, tpl, 'api-' + nn, 'enviar', len(sel), flush=True)
    a = enviar(sel, tpl, 'api-' + nn, f'ht33-m2-api1-l{nn}')
    ja |= set(a); old = set(json.load(open(f'{pasta}/lista_{nn}.json'))) if os.path.exists(f'{pasta}/lista_{nn}.json') else set(); json.dump(sorted(old | set(a)), open(f'{pasta}/lista_{nn}.json', 'w'))
if args[0] == '--contar': print('TOTAL a enviar', total, '· custo máx R$', round(total * 0.08, 2))
