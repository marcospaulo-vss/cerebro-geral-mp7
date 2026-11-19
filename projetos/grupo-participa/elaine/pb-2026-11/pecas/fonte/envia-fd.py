"""Fechamento oficial 18/11 (cópia do envia-cpl3.py): só MQL (vip). ARTE_PB=<url> troca a arte. Uso igual ao envia-cpl3.py."""
"""CPL 3 (11/11; cópia do envia-cpl2.py, artes v2 aprovadas pelo Marcos Paulo) pelo 2976, uma peça por vez, para toda a base de inscritos menos quem pediu para sair (igual ao Falta 1: lista refeita no minuto do envio,
blocos de 100, sem reenviar bloco aceito). VIP e GERAL vão no mesmo bulkId da peça, que é o da aba API (métricas pelo PAINEL).
Uso: python3 -I envia-cpl1.py <peça> --contar | --teste | --envio <pasta fora do git>     peça: hoje | 1hora | aovivo | tempo"""
import json, os, re, subprocess, sys, time, urllib.request, urllib.error
IB, IK = os.environ['INFOBIP_BASE_URL'], os.environ['INFOBIP_API_KEY']
IB = IB if IB.startswith('http') else 'https://' + IB
NK = open(os.path.expanduser('~/.config/n8n/api_key')).read().strip()
FROM = open(os.path.expanduser('~/.config/infobip/remetente_2976')).read().strip()
TESTE = open(os.path.expanduser('~/.config/infobip/teste_1203')).read().strip()
G = 'https://gist.githubusercontent.com/marcospaulo-vss/e09793edc0d59dcf45f504d949a8b8b7/raw/'
PECAS = {  # 18/11 fechamento oficial: só MQL (vip). Arte de cada peça definida depois (ARTE_<peça>), o pedido de comentário vai na imagem
 'hoje': ('pb_2026_11_live_hoje', 'https://storage.sendflow.pro/temp/sendapi-uploads/Aio89bRO1kRK04YffONkJaYGWe73/cd15a473-0ac2-4147-9bc3-e347908e8589/pb-fd-api-hoje.jpg', 'pb-2026-11-fd-hoje', 'pb-2026-11-fd-hoje'),
 'tarde': ('pb_2026_11_aq_live_v2', 'https://storage.sendflow.pro/temp/sendapi-uploads/Aio89bRO1kRK04YffONkJaYGWe73/1adf5a3f-b6bf-430b-ac1c-2c4322c2f709/pb-fd-api-tarde.jpg', 'pb-2026-11-fd-tarde', 'pb-2026-11-fd-tarde'),
 '1hora': ('pb_2026_11_fd_1hora_video', 'https://storage.sendflow.pro/temp/sendapi-uploads/Aio89bRO1kRK04YffONkJaYGWe73/2cf16bbd-da32-408b-b1db-05f83767a877/pb-fd-video-marcio.mp4',  # 15h40: trocada pelo vídeo do Prof. Marcio (antes pb_2026_11_fd_1hora + pb-fd-api-1hora.jpg)
 'pb-2026-11-fd-1hora', 'pb-2026-11-fd-1hora'),
 'aovivo': ('pb_2026_11_fd_aovivo', 'https://storage.sendflow.pro/temp/sendapi-uploads/Aio89bRO1kRK04YffONkJaYGWe73/2b7113b4-d550-4557-88ae-2f89b9f5cc1a/pb-fd-api-aovivo.jpg', 'pb-2026-11-fd-aovivo', 'pb-2026-11-fd-aovivo'),
 'tempo': ('pb_2026_11_fd_tempo', 'https://storage.sendflow.pro/temp/sendapi-uploads/Aio89bRO1kRK04YffONkJaYGWe73/494d8e7d-8615-4004-add8-cebeb0ae0e2a/pb-fd-api-tempo.jpg', 'pb-2026-11-fd-tempo', 'pb-2026-11-fd-tempo'),
 'tempo2': ('pb_2026_11_fd_tempo2', 'https://storage.sendflow.pro/temp/sendapi-uploads/Aio89bRO1kRK04YffONkJaYGWe73/494d8e7d-8615-4004-add8-cebeb0ae0e2a/pb-fd-api-tempo.jpg', 'pb-2026-11-fd-tempo2', 'pb-2026-11-fd-tempo2'),
 'pitch': ('pb_2026_11_fd_pitch_v3', '', 'pb-2026-11-fd-pitch', 'pb-2026-11-fd-pitch'),  # 21h40: pitch R$ 1.997 por ordem do Marcos Paulo (Marketing, sem cabeçalho, botão URL fixo)
 'sessao': ('pb_2026_11_fd_sessao_encerra_u1', '', 'pb-2026-11-fd-sessao', 'pb-2026-11-fd-sessao'),  # 23h38: encerramento em Utilidade (ordem do Marcos Paulo)
 'tempo3': ('pb_2026_11_fd_tempo3', 'https://storage.sendflow.pro/temp/sendapi-uploads/Aio89bRO1kRK04YffONkJaYGWe73/494d8e7d-8615-4004-add8-cebeb0ae0e2a/pb-fd-api-tempo.jpg', 'pb-2026-11-fd-tempo3', 'pb-2026-11-fd-tempo3')}
YT = '2nyv5r-9yZ8&utm_source=api&utm_medium=mensageria&utm_campaign=seminario-conjunto-2026-11&utm_term=fechamento-oficial&utm_content='
EXTRA = {  # 11h35: fd_hoje/tarde (v1 e v2) viraram Marketing; uso templates do PB já aprovados como Utilidade, com variáveis
 'hoje': (['quarta, 18/11', 'o Prof. Marcio, Juliano e Bernadette', 'Eleições acabaram. E o seu patrimônio?'], YT + 'live-hoje-ap'),
 'tarde': (['hoje, quarta, 18/11', 'Eleições acabaram. E o seu patrimônio?'], YT + 'aq-live-tarde-ap')}
PECA = sys.argv[1]; NOME, ARTE, BVIP, BGERAL = PECAS[PECA]; ARTE = os.environ.get('ARTE_PB', ARTE); BULK = {'vip': BVIP, 'geral': BGERAL}
IMG = ARTE if (ARTE.startswith('http') or not ARTE) else G + ARTE
LEADS = '1UZQgSd1rd--uaaE_kyqvCoysKi5nAqfJOIpAq2uNRK0'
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
    out = {'vip': {}, 'geral': {}}
    for t, m in mql.items():
        if t not in sair: out['vip' if m else 'geral'][t] = nomes[t]
    return out, {'linhas': len(linhas), 'sem_telefone_valido': sem, 'unicos': len(mql), 'no_grupo': len(dentro), 'pediram_sair': len(set(mql) & sair), 'vip': len(out['vip']), 'geral': len(out['geral'])}
def conferir():
    d = None
    for i in range(6):
        try: d = json.load(urllib.request.urlopen(urllib.request.Request(f'{IB}/whatsapp/2/senders/{FROM}/templates', headers=H), timeout=120)); break
        except Exception: time.sleep(10)
    st = {t['name']: (t['status'], t['category']) for t in d['templates']} if d else {}
    return {p: st.get(n) == ('APPROVED', 'MARKETING' if PECA == 'pitch' else 'UTILITY') for p, n in TPL.items()}, {n: st.get(n) for n in TPL.values()}
def enviar(pub, tels, bulk):
    msgs = [{'from': FROM, 'to': t, 'callbackData': bulk, 'content': {'templateName': TPL[pub], 'language': 'pt_BR', 'templateData': {'body': {'placeholders': [n] + EXTRA.get(PECA, ([], None))[0]}, **({'buttons': [{'type': 'URL', 'parameter': EXTRA[PECA][1]}, {'type': 'QUICK_REPLY', 'parameter': 'sair'}]} if PECA in EXTRA else {}), **({'header': {'type': 'VIDEO' if IMG.endswith('.mp4') else 'IMAGE', 'mediaUrl': IMG}} if IMG else {})}}} for t, n in tels.items()]
    ok, rej, aceitos = 0, {}, []
    for i in range(0, len(msgs), 100):
        req = urllib.request.Request(IB + '/whatsapp/1/message/template', data=json.dumps({'bulkId': bulk, 'messages': msgs[i:i + 100]}).encode(), method='POST', headers=H)
        try: resp = urllib.request.urlopen(req, timeout=120)
        except urllib.error.HTTPError as e:
            if e.code == 400:  # bloco recusado inteiro (nada saiu): pula e segue; os números ficam no log para conferir
                print('bloco', i // 100 + 1, 'recusado (400), pulado:', e.read()[:200], flush=True); time.sleep(1); continue
            print('PAROU no bloco', i // 100 + 1, 'de', len(msgs), 'mensagens (não aceito):', e, flush=True); break
        except Exception as e: print('PAROU no bloco', i // 100 + 1, 'de', len(msgs), 'mensagens (não aceito):', e, flush=True); break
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
    pasta, pubs = sys.argv[3], sys.argv[4:] or ['vip']; os.makedirs(pasta, exist_ok=True)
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
