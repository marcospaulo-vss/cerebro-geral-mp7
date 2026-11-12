"""REPLAY (12/11; cópia do envia-cpl3.py, artes v6 aprovadas pelo Marcos Paulo) pelo 2976, uma peça por vez, para toda a base de inscritos menos quem pediu para sair (igual ao Falta 1: lista refeita no minuto do envio,
blocos de 100, sem reenviar bloco aceito). VIP e GERAL vão no mesmo bulkId da peça, que é o da aba API (métricas pelo PAINEL).
Uso: python3 -I envia-cpl1.py <peça> --contar | --teste | --envio <pasta fora do git>     peça: hoje | 1hora | aovivo | tempo"""
import json, os, re, subprocess, sys, time, urllib.request, urllib.error
IB, IK = os.environ['INFOBIP_BASE_URL'], os.environ['INFOBIP_API_KEY']
IB = IB if IB.startswith('http') else 'https://' + IB
NK = open(os.path.expanduser('~/.config/n8n/api_key')).read().strip()
FROM = open(os.path.expanduser('~/.config/infobip/remetente_2976')).read().strip()
TESTE = open(os.path.expanduser('~/.config/infobip/teste_1203')).read().strip()
G = 'https://gist.githubusercontent.com/marcospaulo-vss/e09793edc0d59dcf45f504d949a8b8b7/raw/'
PECAS = {'hoje': ('pb_2026_11_rep_hoje', 'pb_rep6_hoje.jpg', 'pb-2026-11-rep-hoje', 'pb-2026-11-rep-hoje'),
         '1hora': ('pb_2026_11_rep_1hora', 'pb_rep6_1hora.jpg', 'pb-2026-11-rep-1hora', 'pb-2026-11-rep-1hora'),
         'aovivo': ('pb_2026_11_rep_aovivo', 'pb_rep6_aovivo.jpg', 'pb-2026-11-rep-aovivo', 'pb-2026-11-rep-aovivo'),
         'tempo': ('pb_2026_11_rep_tempo', 'pb_rep6_tempo.jpg', 'pb-2026-11-rep-tempo', 'pb-2026-11-rep-tempo'),
         'tempo2': ('pb_2026_11_rep_tempo2', 'pb_rep6_tempo.jpg', 'pb-2026-11-rep-tempo2', 'pb-2026-11-rep-tempo2'),
         # 12/11 16h50: pitch da Sessão R$ 1.497 na arte, SÓ COM ORDEM do Marcos Paulo; antes do envio, o link ainda-da-tempo-2-hoje-ap passa a levar para a página da Sessão
         'pitch': ('pb_2026_11_rep_tempo2', 'pb_rep6_pitch.jpg', 'pb-2026-11-rep-pitch', 'pb-2026-11-rep-pitch')}
PECA = sys.argv[1]; NOME, ARTE, BVIP, BGERAL = PECAS[PECA]; BULK = {'vip': BVIP, 'geral': BGERAL}
IMG = ARTE if ARTE.startswith('http') else G + ARTE
LEADS = '1UZQgSd1rd--uaaE_kyqvCoysKi5nAqfJOIpAq2uNRK0'
COMPRAS = '1JI4CrxNT4T1Ui9Lvl5gTwZH5ndftIZ2aBXB_nfS_C3Q'  # PRÉ-CHECKOUT SESSÃO, aba Vendas Aprovadas
PONTE = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../../../../automacao/planilha-local/planilha.py'))
H = {'Authorization': 'App ' + IK, 'Accept': 'application/json', 'Content-Type': 'application/json'}
TPL = {'vip': NOME, 'geral': NOME}
def norm(t):
    t = re.sub(r'\D', '', str(t or '')).lstrip('0')
    if len(t) in (10, 11): t = '55' + t
    if len(t) == 12 and t.startswith('55') and t[4] in '6789': t = t[:4] + '9' + t[4:]
    return t if (len(t) == 13 and t.startswith('55') and t[4] == '9') else None
def primeiro(nome):
    p = (nome or '').strip().split(' ')[0].capitalize()
    return p if p.isalpha() and len(p) > 1 else 'Participante'
def ler(intervalo):
    for i in range(5):
        r = subprocess.run(['python3', '-I', PONTE, 'ler', LEADS, intervalo], capture_output=True, text=True)
        if r.returncode == 0 and r.stdout.strip(): return json.loads(r.stdout)['r']
        time.sleep(10)
    raise RuntimeError('não li a planilha de leads: ' + intervalo)
def lista():
    sair, cur = set(), ''
    while True:
        d = json.load(urllib.request.urlopen(urllib.request.Request('https://n8n.grupoparticipa.app.br/api/v1/data-tables/WBKD4nFRvMeFJ1dC/rows?limit=250' + (f'&cursor={cur}' if cur else ''), headers={'X-N8N-API-KEY': NK}), timeout=60))
        sair |= {norm(r.get('telefone')) for r in d['data']}; cur = d.get('nextCursor')
        if not cur: break
    comp, comp8 = set(), set()  # 12/11 (Marcos Paulo): quem já comprou a Sessão não recebe; lido na hora, nada gravado
    cv = subprocess.run(['python3', '-I', PONTE, 'ler', COMPRAS, "'Vendas Aprovadas'!A1:AE1000"], capture_output=True, text=True)
    cv = json.loads(cv.stdout)['r']; ci = {n: i for i, n in enumerate(cv[0])}
    for x in cv[1:]:
        x = x + [''] * (len(cv[0]) - len(x))
        if not any(x) or str(x[ci['Cancelou?']]).strip().upper() == 'SIM': continue
        tt = norm(str(x[ci['DDD']]) + str(x[ci['Telefone']])) or norm(x[ci['Telefone']])
        if tt: comp.add(tt)
        d8 = re.sub(r'\D', '', str(x[ci['Telefone']]))[-8:]
        if len(d8) == 8: comp8.add(d8)
    if not comp: raise RuntimeError('lista de compradores vazia: não envio sem ela')
    cab = ler('Leads!A1:AT1')[0]; ix = {n: i for i, n in reversed(list(enumerate(cab)))}
    linhas = []
    for a in range(2, 30000, 5000):
        b = [x for x in ler(f'Leads!A{a}:AT{a + 4999}') if any(x)]
        linhas += b
        if not b: break
    g = lambda x, n: x[ix[n]] if ix[n] < len(x) else ''
    mql, nomes, dentro, sem = {}, {}, set(), 0
    for x in linhas:
        t = norm(g(x, 'Telefone normalizado') or g(x, 'Telefone'))
        if not t: sem += 1; continue
        nomes.setdefault(t, primeiro(g(x, 'Nome')))
        mql[t] = mql.get(t, False) or g(x, 'Campanha esperada') == 'MQL'
        if g(x, 'No grupo') == 'Sim': dentro.add(t)
    out, fora_comp = {'vip': {}, 'geral': {}}, set()
    for t, m in mql.items():
        if t in sair: continue
        if t in comp or t[-8:] in comp8: fora_comp.add(t); continue
        out['vip' if m else 'geral'][t] = nomes[t]
    return out, {'linhas': len(linhas), 'sem_telefone_valido': sem, 'unicos': len(mql), 'no_grupo': len(dentro), 'pediram_sair': len(set(mql) & sair), 'compradores_venda': len(comp), 'compradores_fora': len(fora_comp), 'vip': len(out['vip']), 'geral': len(out['geral'])}
def conferir():
    d = None
    for i in range(6):
        try: d = json.load(urllib.request.urlopen(urllib.request.Request(f'{IB}/whatsapp/2/senders/{FROM}/templates', headers=H), timeout=120)); break
        except Exception: time.sleep(10)
    st = {t['name']: (t['status'], t['category']) for t in d['templates']} if d else {}
    return {p: st.get(n) == ('APPROVED', 'UTILITY') for p, n in TPL.items()}, {n: st.get(n) for n in TPL.values()}
def enviar(pub, tels, bulk):
    msgs = [{'from': FROM, 'to': t, 'callbackData': bulk, 'content': {'templateName': TPL[pub], 'language': 'pt_BR', 'templateData': {'body': {'placeholders': [n]}, 'header': {'type': 'VIDEO' if IMG.endswith('.mp4') else 'IMAGE', 'mediaUrl': IMG}}}} for t, n in tels.items()]
    ok, rej, aceitos = 0, {}, []
    for i in range(0, len(msgs), 100):
        req = urllib.request.Request(IB + '/whatsapp/1/message/template', data=json.dumps({'bulkId': bulk, 'messages': msgs[i:i + 100]}).encode(), method='POST', headers=H)
        try: resp = urllib.request.urlopen(req, timeout=120)
        except urllib.error.HTTPError as e:
            if e.code == 400:  # bloco recusado inteiro (nada saiu): pula e segue; os números ficam no log para conferir
                print('bloco', i // 100 + 1, 'recusado (400), pulado:', e.read()[:200], flush=True); time.sleep(1); continue
            print('PAROU no bloco', i // 100 + 1, 'de', len(msgs), 'mensagens (não aceito):', e, flush=True); break
        except Exception as e:  # 12/11 19h10: conexão caiu no bloco 14 e o laço parou (VIP só 1.300). Agora segue para o próximo bloco; o bloco incerto conta como enviado para não repetir contato
            print('bloco', i // 100 + 1, 'sem resposta (conta como enviado, não reenvia):', e, flush=True); aceitos += [m['to'] for m in msgs[i:i + 100]]; time.sleep(3); continue
        try: d = json.loads(resp.read())
        except Exception as e:  # 08/11: a Infobip aceitou o bloco mas a resposta chegou cortada; não reenviar para não duplicar
            print('bloco', i // 100 + 1, 'aceito sem confirmação (resposta cortada):', e, flush=True); ok += len(msgs[i:i + 100]); aceitos += [m['to'] for m in msgs[i:i + 100]]; time.sleep(1); continue
        aceitos += [m['to'] for m in msgs[i:i + 100]]
        for m in d.get('messages', []):
            if m['status']['groupName'] == 'PENDING': ok += 1
            else: rej[m['status']['name']] = rej.get(m['status']['name'], 0) + 1
        time.sleep(1)
    print(time.strftime('%H:%M:%S'), f'{bulk}: {ok} aceitos, rejeitados {rej}', flush=True)
    return ok, rej, aceitos
modo = sys.argv[2]
if modo == '--contar':
    tels, cont = lista(); print(json.dumps(cont, ensure_ascii=False)); print(conferir())
elif modo == '--teste':
    ok, st = conferir(); print(st)
    for pub in ['vip']:
        if ok[pub]: enviar(pub, {TESTE: 'Marcos'}, f'teste-{BULK[pub]}')
elif modo == '--envio':
    pasta, pubs = sys.argv[3], sys.argv[4:] or list(TPL); os.makedirs(pasta, exist_ok=True)
    if os.path.exists(f'{pasta}/PARAR'): print('PARADO pelo arquivo PARAR', flush=True); sys.exit()
    ok, st = conferir()
    tels, cont = lista(); print(json.dumps(cont, ensure_ascii=False), flush=True)
    for pub in pubs:
        if not ok[pub]: print('NÃO ENVIADO', pub, 'template fora de Utilidade aprovada:', st, flush=True); continue
        ja = set()
        for f in os.listdir(pasta):
            if f.startswith(f'lista_{pub}') and f.endswith('.json'): ja |= set(json.load(open(f'{pasta}/{f}')))
        sel = {t: x for t, x in tels[pub].items() if t not in ja}
        if TESTE not in ja: sel[TESTE] = 'Marcos'
        k = 1
        while os.path.exists(f'{pasta}/lista_{pub}{"" if k == 1 else "_" + str(k)}.json'): k += 1
        json.dump(sel, open(f'{pasta}/lista_{pub}{"" if k == 1 else "_" + str(k)}.json', 'w'), ensure_ascii=False)
        if not sel: print(pub, 'nada novo para enviar', flush=True); continue
        print(pub, len(sel), flush=True)
        _, _, aceitos = enviar(pub, sel, BULK[pub])
        f = f'{pasta}/lista_{pub}{"" if k == 1 else "_" + str(k)}.json'; a = set(aceitos)  # só fica marcado quem a Infobip aceitou; o resto sai na próxima rodada
        json.dump({t: x for t, x in sel.items() if t in a}, open(f, 'w'), ensure_ascii=False)
