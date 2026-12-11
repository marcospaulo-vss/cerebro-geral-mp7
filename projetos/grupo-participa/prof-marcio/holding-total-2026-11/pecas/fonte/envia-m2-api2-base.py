"""HT33, Meteórico 2: M2-API-2 (ter 17/11 19h30) para a base toda, pelo 7946, em Utilidade (ordem dele, 17/11 ~16h20).
O texto colado por ele (ht33_m2_api2_base) virou Marketing; vão os avisos aprovados em Utilidade:
ht33_m2_api2_aluno_u (listas 03, 04, 09) e ht33_m2_api2_lead_u (02, 05, 06, 07, 08, 10, 11, 12). Arte da escritura.
Botão: o.holdingtotal.com.br/api-NN (grupo do meteórico). Fora SAIR e compradores do HT33 (refeito na hora do envio).
Uso: ~/ht-agenda/.venv/bin/python -I envia-m2-api2-base.py --contar | --teste | --envio"""
import glob, json, os, sys, time, urllib.request, urllib.error
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.argv, args = [sys.argv[0], 'ht33_m2_api2_lead_u', '--nada'], sys.argv[1:]
d3 = {'__file__': os.path.join(AQUI, 'envia-d3-video.py')}
exec(compile(open(os.path.join(AQUI, 'envia-d3-video.py')).read().split('modo = sys.argv[2]')[0], 'envia-d3-video.py', 'exec'), d3)
IB, H, FROM, TESTE = d3['IB'], d3['H'], d3['FROM'], d3['TESTE']
IMG = 'https://gist.githubusercontent.com/marcospaulo-vss/aa50813bc4a2fa1e52bae49a6da26a44/raw/6090e704e79430e5e30eb16ca8dc70d90115f505/ht33_m2_ga4_escritura.jpg'
A, L = 'ht33_m2_api2_aluno_u', 'ht33_m2_api2_lead_u'
LISTAS = {'09': A, '03': A, '04': A, '02': L, '06': L, '08': L, '10': L, '05': L, '07': L, '11': L, '12': L}
PASTA = os.path.expanduser('~/ht-agenda/ht33-m2-api2')

def por_lista(nn, validos):
    import openpyxl
    f = glob.glob(os.path.expanduser(f'~/Downloads/{nn} - *.xlsx'))[0]
    ws = openpyxl.load_workbook(f, read_only=True, data_only=True)['Telefone válido']
    out = {}
    for r in list(ws.iter_rows(values_only=True))[1:]:
        t = d3['norm'](r[1])
        if t and t in validos: out.setdefault(t, d3['primeiro'](r[0]))
    return out

def status():
    d = json.load(urllib.request.urlopen(urllib.request.Request(f'{IB}/whatsapp/2/senders/{FROM}/templates', headers=H), timeout=120))
    return {t['name']: (t['status'], t['category']) for t in d['templates'] if t['name'] in (A, L)}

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

modo = args[0]
st = status(); print(st, flush=True)
if any(v != ('APPROVED', 'UTILITY') for v in st.values()) or len(st) < 2:
    print('NÃO ENVIADO: template fora de Utilidade aprovada', flush=True); sys.exit(1)
if modo == '--teste':
    enviar({TESTE: 'Marcos'}, A, 'api-09', 'teste-ht33-m2-api2-aluno'); enviar({TESTE: 'Marcos'}, L, 'api-02', 'teste-ht33-m2-api2-lead'); sys.exit(0)
validos, cont = d3['lista']()
print(json.dumps(cont, ensure_ascii=False), flush=True)
os.makedirs(PASTA, exist_ok=True)
ja = set()
for f in glob.glob(f'{PASTA}/lista_*.json'): ja |= set(json.load(open(f)))  # nunca repetir contato (retomada segura)
total = 0
for nn, tpl in LISTAS.items():
    tels = por_lista(nn, validos)
    sel = {t: n for t, n in tels.items() if t not in ja}
    if modo == '--contar': ja |= set(sel); total += len(sel); print(nn, tpl, 'na lista', len(tels), 'a enviar', len(sel), flush=True); continue
    if os.path.exists(f'{PASTA}/PARAR'): print('PARADO pelo arquivo PARAR', flush=True); break
    if nn == '09' and TESTE not in ja: sel[TESTE] = 'Marcos'  # o 1203 recebe junto com a base
    print('lista', nn, tpl, 'api-' + nn, 'enviar', len(sel), flush=True)
    a = enviar(sel, tpl, 'api-' + nn, f'ht33-m2-api2-l{nn}')
    ja |= set(a); json.dump(sorted(a), open(f'{PASTA}/lista_{nn}.json', 'w'))
if modo == '--contar': print('TOTAL a enviar', total, '· custo máx R$', round(total * 0.08, 2), flush=True)
