"""tipo: script · atualizado: 2026-12-15
Relógio das APIs de 15/12 à noite (ordem do Marcos 13h1x "agende o restante"): seminário (1864, MQL inscritos com PODE API) e webinário (7946,
inscritos da planilha SHF | Webinário 15/12/2026 | Inscrições). Lista lida na hora do envio; teste 1203 + Arthur 5 min antes; grava a planilha.
Parar: criar ~/.local/share/segredos/PAUSADO_1512. Registro: ~/.local/share/segredos/roda_1512.json (não repete bulk)."""
import datetime as dt, json, os, re, subprocess, time, urllib.request, urllib.error
R = '/Users/admcsm/orca/cerebro-geral-mp7'; PL = R + '/automacao/planilha-local/planilha.py'
D = os.path.expanduser('~/.config/infobip/'); IB = 'https://8k6q23.api-us.infobip.com'
H = {'Authorization': 'App ' + open(D + 'api_key').read().strip(), 'Content-Type': 'application/json', 'Accept': 'application/json'}
U = json.load(open(os.path.expanduser('~/.local/share/segredos/api_imgs.json')))
rd = lambda f: [x.strip() for x in open(D + f) if x.strip()]
TESTE = [(rd('teste_1203')[0], 'Marcos')] + [(x, 'Arthur') for x in rd('teste_arthur')]
SEM, HT = '1iUl1EgFvVJnixnumHY-LAuVMpIw14AAPuywtOnFkVYE', '1jtElVFHOIDKNQd61W5gfWPo4u71CXdzlLI0F_pJfwho'
NOT_SEM = 'https://n8n.grupoparticipa.app.br/webhook/sem-07-entregas-7d04e6b9f218'
REG = os.path.expanduser('~/.local/share/segredos/roda_1512.json'); RG = json.load(open(REG)) if os.path.exists(REG) else {}
def pl(op, sid, rng, v=None): return json.loads(subprocess.run(['python3', '-I', PL, op, sid, rng] + ([json.dumps(v)] if v is not None else []), capture_output=True, text=True).stdout or '{}')
def norm(t):
    t = re.sub(r'\D', '', str(t))
    if len(t) in (10, 11): t = '55' + t
    return t if t.startswith('55') and len(t) in (12, 13) else ''
def mql():
    r = pl('ler', '1KV_yHcwpNgvRlCgPFVcIy6TDxj0YBCSOX0_Isq-nDAQ', "'LEADS 360'!A5:V3000")['r']; o = {}
    for x in r:
        x = x + [''] * 22; t = norm(x[2])
        if x[6].upper() == 'MQL' and x[21].upper() == 'SIM' and t and not x[1].lower().startswith('teste'): o.setdefault(t, (x[1].strip().split() or [''])[0].title())
    return list(o.items())
def webins():
    r = pl('ler', '1HKPhfRqOc9OY-J8qLVIImPA5SQLcbqt8okgymhx_HlA', "'Leads'!A2:M5000")['r']; o = {}
    for x in r:
        x = x + [''] * 13; t = norm(x[2])
        if t and not x[1].lower().startswith('teste'): o.setdefault(t, (x[1].strip().split() or [''])[0].title())
    return list(o.items())
def webtodos():  # 15/12 14h3x ordem do Marcos: inscritos + quem está nos grupos do webinário (CSV dele, 1.103), sem repetir
    o = dict(webins()); k = {t[-8:] for t in o}
    for x in open(os.path.expanduser('~/.local/share/segredos/web2027_lista_grupo.csv')).read().split()[1:]:
        t = re.sub(r'\D', '', x)
        if len(t) >= 10 and t[-8:] not in k: o[t] = ''; k.add(t[-8:])
    return list(o.items())
def sogrupo():  # quem está no grupo e não se inscreveu (os inscritos já recebem a versão "sua inscrição")
    k = {t[-8:] for t, _ in webins()}; return [x for x in webtodos() if x[0][-8:] not in k]
JOBS = [  # hora, bulk, remetente, template, imagem, lista, notify, (planilha, linha)
 ('18:27', 'sem-07-2026-12-api-85', 'remetente_1864', 'sem_07_2026_12_enc_1hora_u1i', 'enc_1hora', mql, NOT_SEM, (SEM, 114, 'A055 · Falta 1 hora')),
 ('18:27', 'webinario-segredos-2026-12-api-web-02', 'remetente_7946', 'webinario_2026_12_pouco_u1i', 'web_pouco', webins, None, (HT, 48, 'api-web-02 · Falta 1 hora')),
 ('18:27', 'webinario-segredos-2026-12-api-web-04', 'remetente_7946', 'webinario_2026_12_pouco_g1i', 'web_pouco', sogrupo, None, (HT, 50, 'api-web-04 · Falta 1 hora (grupo)')),
 ('19:27', 'sem-07-2026-12-api-86', 'remetente_1864', 'sem_07_2026_12_enc_comecou_u2i', 'enc_comecou', mql, NOT_SEM, (SEM, 115, 'A056 · Começou agora')),
 ('19:27', 'webinario-segredos-2026-12-api-web-03', 'remetente_7946', 'webinario_2026_12_comecou_u1i', 'web_comecou', webins, None, (HT, 49, 'api-web-03 · Começou agora')),
 ('19:27', 'webinario-segredos-2026-12-api-web-05', 'remetente_7946', 'webinario_2026_12_comecou_g1i', 'web_comecou', sogrupo, None, (HT, 51, 'api-web-05 · Começou agora (grupo)'))]
def envia(bulk, fr, tpl, img, lista, notify):
    ms = []
    for t, n in lista:
        m = {'from': rd(fr)[0], 'to': t, 'callbackData': bulk, 'content': {'templateName': tpl, 'language': 'pt_BR', 'templateData': {'header': {'type': 'IMAGE', 'mediaUrl': U[img]}, 'body': {'placeholders': [n or 'tudo bem']}}}}
        if notify: m.update({'notifyUrl': notify, 'notifyContentType': 'application/json'})
        ms.append(m)
    q = urllib.request.Request(IB + '/whatsapp/1/message/template', data=json.dumps({'bulkId': bulk, 'messages': ms}).encode(), headers=H, method='POST')
    d = json.loads(urllib.request.urlopen(q, timeout=300).read()); g = {}
    for x in d['messages']: g[x['status']['groupName']] = g.get(x['status']['groupName'], 0) + 1
    return g
def nota(sid, txt):
    col = pl('ler', sid, "'NOTAS'!A1:A1000").get('r', []); n = max([i for i, x in enumerate(col, 1) if any(x)] or [0]) + 1
    pl('gravar', sid, f"'NOTAS'!A{n}:B{n}", [[time.strftime('%d/%m/%Y %H:%M'), txt]])
def tpl_ok(fr, tpl):
    q = urllib.request.Request(f"{IB}/whatsapp/2/senders/{rd(fr)[0]}/templates", headers=H)
    t = {x['name']: x for x in json.loads(urllib.request.urlopen(q, timeout=60).read())['templates']}.get(tpl)
    return (t and t['status'] == 'APPROVED' and t['category'] == 'UTILITY'), (t or {}).get('status', 'não existe') + ' ' + (t or {}).get('category', '')
PAUSA = os.path.expanduser('~/.local/share/segredos/PAUSADO_1512')
for hora in sorted({j[0] for j in JOBS}):
    js = [j for j in JOBS if j[0] == hora and not RG.get(j[1], {}).get('envio')]
    if not js: continue
    alvo = dt.datetime.strptime('2026-12-15 ' + hora, '%Y-%m-%d %H:%M')
    while dt.datetime.now() < alvo - dt.timedelta(minutes=5): time.sleep(10)
    if os.path.exists(PAUSA): print('PAUSADO'); break
    for h_, bulk, fr, tpl, img, fl, notify, _ in js:
        if RG.get(bulk, {}).get('teste'): continue
        try: print(time.strftime('%H:%M:%S'), bulk, 'teste', envia('teste-' + bulk, fr, tpl, img, TESTE, None), flush=True)
        except Exception as e: print('teste falhou', bulk, e, flush=True)
        RG.setdefault(bulk, {})['teste'] = time.strftime('%H:%M'); json.dump(RG, open(REG, 'w'))
    while dt.datetime.now() < alvo: time.sleep(5)
    if os.path.exists(PAUSA): print('PAUSADO'); break
    for h_, bulk, fr, tpl, img, fl, notify, (sid, lin, nome) in js:
        try:
            ok, st = tpl_ok(fr, tpl)
            if not ok:
                pl('gravar', sid, f"'API'!H{lin}:H{lin}", [['NÃO ENVIADO']]); nota(sid, f'{nome} NÃO ENVIADA às {hora}: template {tpl} está {st}'); print('NAO', bulk, st, flush=True); continue
            L = fl(); RG.setdefault(bulk, {}).update({'envio': time.strftime('%H:%M:%S'), 'n': len(L)}); json.dump(RG, open(REG, 'w'))
            g = envia(bulk, fr, tpl, img, L, notify); RG[bulk]['status'] = g; json.dump(RG, open(REG, 'w'))
            print(time.strftime('%H:%M:%S'), bulk, len(L), g, flush=True)
            pl('gravar', sid, f"'API'!C{lin}:C{lin}", [[time.strftime('%H:%M')]]); pl('gravar', sid, f"'API'!H{lin}:I{lin}", [['ENVIADO', str(len(L))]])
            nota(sid, f"{nome} ENVIADA {time.strftime('%H:%M')} ({tpl}, com imagem) para {len(L)} · bulk {bulk} · ~R$ {len(L)*0.08:.2f} · teste 1203/Arthur {RG[bulk].get('teste')} · API linha {lin}")
        except Exception as e:
            print('ERRO', bulk, e, flush=True)
            try: pl('gravar', sid, f"'API'!H{lin}:H{lin}", [['NÃO ENVIADO']]); nota(sid, f'{nome} NÃO ENVIADA às {hora}: {str(e)[:150]}')
            except Exception: pass
print('fim', time.strftime('%H:%M'))
