"""HT33 meteórico M1, sexta 13/11: API do vídeo (/eo5/) pelo 7946 para a base toda, listas 02 a 12 (a 01 recebeu o voucher e fica fora).
Listas: os xlsx do Victor no ~/Downloads (aba "Telefone válido"), lidos na hora; nada de lead é gravado no repositório.
Fora: quem pediu SAIR (tabela n8n sem_atm_27_sairam) e quem comprou o HT33 (aba Vendas Aprovadas da [HT 33] VENDAS, sem cancelados).
Blocos de 100; quem a Infobip aceitou fica marcado na pasta de envio (fora do git) e nunca recebe de novo.
Uso: <venv com openpyxl>/python -I envia-d3-video.py <template> --contar | --teste | --envio <pasta>"""
import glob, json, os, re, subprocess, sys, time, urllib.request, urllib.error
import openpyxl
IB, IK = os.environ['INFOBIP_BASE_URL'], os.environ['INFOBIP_API_KEY']
IB = 'https://' + IB.replace('https://', '')
NK = open(os.path.expanduser('~/.config/n8n/api_key')).read().strip()
FROM = open(os.path.expanduser('~/.config/infobip/remetente_7946')).read().strip()
TESTE = open(os.path.expanduser('~/.config/infobip/teste_1203')).read().strip()
IMG = 'https://gist.githubusercontent.com/marcospaulo-vss/aa50813bc4a2fa1e52bae49a6da26a44/raw/ht33_gif_aberta_v1.jpg'
VENDAS = '1nYpo_1PhYRgKQgdE5eAXD02sgixjq8wIt39cSg5TKbM'
PONTE = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../../../../automacao/planilha-local/planilha.py'))
H = {'Authorization': 'App ' + IK, 'Accept': 'application/json', 'Content-Type': 'application/json'}
TPL = sys.argv[1]; BULK = 'ht33-m1-d3-video-' + TPL.rsplit('_', 1)[-1]
def norm(t):
    t = re.sub(r'\D', '', str(t or '')).lstrip('0')
    if len(t) in (10, 11): t = '55' + t
    if len(t) == 12 and t.startswith('55') and t[4] in '6789': t = t[:4] + '9' + t[4:]
    return t if (len(t) == 13 and t.startswith('55') and t[4] == '9') else None
def primeiro(nome):
    p = (nome or '').strip().split(' ')[0].capitalize()
    return p if p.isalpha() and len(p) > 1 else 'tudo bem'
def lista():
    base = {}
    arqs = sorted(f for f in glob.glob(os.path.expanduser('~/Downloads/[01][0-9] - *.xlsx')) if not os.path.basename(f).startswith('01 '))
    if len(arqs) != 11: raise RuntimeError(f'esperava 11 listas (02 a 12), achei {len(arqs)}')
    for f in arqs:
        ws = openpyxl.load_workbook(f, read_only=True, data_only=True)['Telefone válido']
        for r in list(ws.iter_rows(values_only=True))[1:]:
            t = norm(r[1])
            if t: base.setdefault(t, primeiro(r[0]))
    sair, cur = set(), ''
    while True:
        d = json.load(urllib.request.urlopen(urllib.request.Request('https://n8n.grupoparticipa.app.br/api/v1/data-tables/WBKD4nFRvMeFJ1dC/rows?limit=250' + (f'&cursor={cur}' if cur else ''), headers={'X-N8N-API-KEY': NK}), timeout=60))
        sair |= {norm(r.get('telefone')) for r in d['data']}; cur = d.get('nextCursor')
        if not cur: break
    cv = subprocess.run(['python3', '-I', PONTE, 'ler', VENDAS, "'Vendas Aprovadas'!A1:AE1000"], capture_output=True, text=True)
    cv = json.loads(cv.stdout)['r']; ci = {n: i for i, n in enumerate(cv[0])}
    comp, comp8 = set(), set()
    for x in cv[1:]:
        x = x + [''] * (len(cv[0]) - len(x))
        if not any(x) or str(x[ci['Cancelou?']]).strip().upper() == 'SIM': continue
        tt = norm(str(x[ci['DDD']]) + str(x[ci['Telefone']])) or norm(x[ci['Telefone']])
        if tt: comp.add(tt)
        d8 = re.sub(r'\D', '', str(x[ci['Telefone']]))[-8:]
        if len(d8) == 8: comp8.add(d8)
    out = {t: n for t, n in base.items() if t not in sair and t not in comp and t[-8:] not in comp8}
    return out, {'base_unicos': len(base), 'pediram_sair': len(set(base) & sair), 'compradores_venda': len(comp), 'compradores_fora': sum(1 for t in base if t in comp or t[-8:] in comp8), 'enviar': len(out)}
def conferir():
    d = json.load(urllib.request.urlopen(urllib.request.Request(f'{IB}/whatsapp/2/senders/{FROM}/templates', headers=H), timeout=120))
    st = {t['name']: (t['status'], t['category']) for t in d['templates']}.get(TPL)
    return st == ('APPROVED', 'UTILITY'), st
def enviar(tels, bulk):
    msgs = [{'from': FROM, 'to': t, 'callbackData': bulk, 'content': {'templateName': TPL, 'language': 'pt_BR', 'templateData': {'body': {'placeholders': [n]}, 'header': {'type': 'IMAGE', 'mediaUrl': IMG}}}} for t, n in tels.items()]
    ok, rej, aceitos = 0, {}, []
    for i in range(0, len(msgs), 100):
        req = urllib.request.Request(IB + '/whatsapp/1/message/template', data=json.dumps({'bulkId': bulk, 'messages': msgs[i:i + 100]}).encode(), method='POST', headers=H)
        try: resp = urllib.request.urlopen(req, timeout=120)
        except urllib.error.HTTPError as e:
            if e.code == 400: print('bloco', i // 100 + 1, 'recusado (400), pulado:', e.read()[:200], flush=True); time.sleep(1); continue
            print('PAROU no bloco', i // 100 + 1, 'de', len(msgs), 'mensagens:', e, flush=True); break
        except Exception as e:
            print('bloco', i // 100 + 1, 'sem resposta (conta como enviado, não reenvia):', e, flush=True); aceitos += [m['to'] for m in msgs[i:i + 100]]; time.sleep(3); continue
        aceitos += [m['to'] for m in msgs[i:i + 100]]
        try:
            for m in json.loads(resp.read()).get('messages', []):
                if m['status']['groupName'] == 'PENDING': ok += 1
                else: rej[m['status']['name']] = rej.get(m['status']['name'], 0) + 1
        except Exception as e: print('bloco', i // 100 + 1, 'aceito sem confirmação:', e, flush=True); ok += len(msgs[i:i + 100])
        time.sleep(1)
    print(time.strftime('%H:%M:%S'), f'{bulk}: {ok} aceitos, rejeitados {rej}', flush=True)
    return aceitos
modo = sys.argv[2]
if modo == '--contar':
    tels, cont = lista(); print(json.dumps(cont, ensure_ascii=False)); print(conferir())
elif modo == '--teste':
    ok, st = conferir(); print(TPL, st)
    if st and st[0] == 'APPROVED': enviar({TESTE: 'Marcos'}, 'teste-' + BULK)  # teste vai em qualquer categoria; envio para a base só em Utilidade
elif modo == '--envio':
    pasta = sys.argv[3]; os.makedirs(pasta, exist_ok=True)
    if os.path.exists(f'{pasta}/PARAR'): print('PARADO pelo arquivo PARAR', flush=True); sys.exit()
    ok, st = conferir()
    if not ok: print('NÃO ENVIADO: template fora de Utilidade aprovada:', st, flush=True); sys.exit(1)
    tels, cont = lista(); print(json.dumps(cont, ensure_ascii=False), flush=True)
    ja = set()
    for f in glob.glob(f'{pasta}/lista*.json'): ja |= set(json.load(open(f)))
    sel = {t: n for t, n in tels.items() if t not in ja}
    if TESTE not in ja: sel[TESTE] = 'Marcos'
    k = len(glob.glob(f'{pasta}/lista*.json')) + 1; f = f'{pasta}/lista_{k}.json'
    print('enviar', len(sel), flush=True)
    a = set(enviar(sel, BULK))
    json.dump({t: n for t, n in sel.items() if t in a}, open(f, 'w'), ensure_ascii=False)
