"""tipo: script
atualizado: 2026-12-03
E-mails do Meteórico HT34 · onda 1 (9 mensagens × 11 bases da lista do Victor: 01–07, 09–12; 08 sem copy, 13 à espera), ordem do Marcos Paulo 03/12 ~11h30.
Copy do arquivo meteorico-ht34-onda1-email.md palavra por palavra ([NOME] vira o primeiro nome); visual do HT33 (fundo claro, botão laranja);
remetente Prof. Marcio Carvalho de Sá <contato@advmais.com>; link "Assiste aqui" trocado pelo Switchy da base e mensagem (utm_source=activecampaign, sck).
Contatos: só e-mail válido e não descadastrado (aba Email válido), uma lista do AC por base. Dados de lead ficam em ~/.local/share/ht34 (fora do git).
Uso (desta pasta): python3 emails.py <email.md> --extrair | --listas | --importar | --links | --teste <mtNN_bNN> | --agendar [mtNN...] | --ver"""
import html as Hh, importlib.util, json, os, re, sys, time, unicodedata, urllib.parse, urllib.request, urllib.error
from urllib.parse import quote
D = os.path.dirname(os.path.abspath(__file__)); X = os.path.expanduser('~/.local/share/ht34/')
_s = importlib.util.spec_from_file_location('l1', os.path.join(D, '..', 'mt01', 'links.py')); L1 = importlib.util.module_from_spec(_s); _s.loader.exec_module(L1)
C = os.path.expanduser('~/.config/activecampaign/'); U = open(C + 'base_url').read().strip().rstrip('/'); K = open(C + 'api_key').read().strip()
CJ = os.path.join(D, 'copies.json'); ST = X + 'email_ac.json'; S = json.load(open(ST)) if os.path.exists(ST) else {'listas': {}, 'msgs': {}}
TAG = '[holding-total-2026-12] METEÓRICO ONDA 1'; VELHO = 'https://r.holdingtotal.com.br/chat-email-mt01'
BASES = ['01', '02', '03', '04', '05', '06', '07', '09', '10', '11', '12']
QUANDO = {'mt01': '2026-12-03 13:00', 'mt02': '2026-12-03 16:00', 'mt03': '2026-12-03 19:30', 'mt04': '2026-12-04 09:00', 'mt05': '2026-12-04 19:30',
          'mt06': '2026-12-05 09:00', 'mt07': '2026-12-05 19:30', 'mt08': '2026-12-06 09:00', 'mt09': '2026-12-06 19:30'}  # mt01 era 02/12 19h30 (não saiu); mt02 era manhã de 03/12
def salva(): json.dump(S, open(ST, 'w'))
def v3(m, r, b=None): return json.loads(urllib.request.urlopen(urllib.request.Request(U + '/api/3/' + r, method=m, data=json.dumps(b).encode() if b else None, headers={'Api-Token': K, 'Content-Type': 'application/json'}), timeout=120).read())
def v1(a, d): return json.load(urllib.request.urlopen(urllib.request.Request(f'{U}/admin/api.php?api_action={a}&api_output=json', data=urllib.parse.urlencode(d).encode(), headers={'Api-Token': K}), timeout=150))
def asc(t): return re.sub(r'[^a-z0-9]+', '-', unicodedata.normalize('NFKD', t.lower()).encode('ascii', 'ignore').decode()).strip('-')
CP = json.load(open(CJ)) if os.path.exists(CJ) else {}
def slug(c):  # link camuflado: 4 primeiras palavras do assunto da base 01 da mensagem + base + -e
    a = CP[f"{c['msg']}_b01"]['assunto']; return '-'.join(asc(a).split('-')[:4]) + f"-b{c['base']}-e"
def corpo(c):
    t = c['texto']; assert t.startswith('Oi, [NOME].') and t.count(VELHO) == 1 and 'aula' not in t.lower()
    ps = t.split('\n\n'); out = []
    for p in ps:
        if p == 'Oi, [NOME].': out.append('Oi, %IF !empty($FIRSTNAME)%%FIRSTNAME%%ELSE%tudo bem%/IF%.'); continue
        if VELHO in p:
            pre = Hh.escape(p.replace(VELHO, '').strip(), quote=False); u = f'https://{L1.DOM}/{slug(c)}'
            out.append(('<P>' + pre if pre else '') + f'<BTN>{u}'); continue
        out.append('<P>' + Hh.escape(p, quote=False).replace('\n', '<br>'))
    return out
def html(c):
    td = '<tr><td style="padding:0 28px 18px;color:#222222;font-size:17px;line-height:1.6">%s</td></tr>'
    rows = []
    for b in corpo(c):
        if b.startswith('Oi, %IF'): rows.append(td % b); continue
        if '<BTN>' in b:
            pre, u = b.split('<BTN>'); 
            if pre: rows.append(td % pre[3:])
            rows.append(f'<tr><td align="center" style="padding:8px 28px 18px"><a href="{u}" style="display:inline-block;background:#FB7D04;color:#FFFFFF;font-size:18px;font-weight:bold;text-decoration:none;padding:16px 36px;border-radius:999px">Assistir ao vídeo</a></td></tr>'
                        f'<tr><td align="center" style="padding:0 28px 24px;color:#777777;font-size:13px;line-height:1.5">Se o botão não abrir, use este link:<br><a href="{u}" style="color:#C25F00">{u[8:]}</a></td></tr>'); continue
        rows.append(td % b[3:])
    pre = Hh.escape(c['pre'], quote=False)
    return ('<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width"></head>\n<body style="margin:0;background:#F4F2EE;font-family:Arial,Helvetica,sans-serif">\n'
            f'<div style="display:none;max-height:0;overflow:hidden">{pre}</div>\n<table width="100%" cellpadding="0" cellspacing="0" style="background:#F4F2EE"><tr><td align="center" style="padding:24px 12px">\n'
            '<table width="600" cellpadding="0" cellspacing="0" style="max-width:600px;width:100%;background:#FFFFFF;border-radius:8px">\n<tr><td style="height:28px"></td></tr>' + ''.join(rows) +
            '<tr><td style="height:8px"></td></tr>\n</table>\n<table width="600" cellpadding="0" cellspacing="0" style="max-width:600px;width:100%"><tr><td align="center" style="padding:16px 24px;color:#888888;font-size:11px;line-height:1.5">Prof. Marcio Carvalho de Sá · %SENDER-INFO-SINGLELINE%<br><a href="%UNSUBSCRIBELINK%" style="color:#888888">Não quero mais receber estes e-mails</a></td></tr></table>\n</td></tr></table></body></html>')
def texto(c): return c['texto'].replace('Oi, [NOME].', 'Oi, %FIRSTNAME%.').replace(VELHO, f'https://{L1.DOM}/{slug(c)}')
def nome(c): return f"[holding-total-2026-12] E-MAIL · METEÓRICO {c['msg'].upper()} · base {c['base']} · {c['assunto'][:45]}"
def msg(c):
    k = f"{c['msg']}_b{c['base']}"
    if k in S['msgs']: return S['msgs'][k]
    L = S['listas'][c['base']]
    m = v1('message_add', {'format': 'html', 'subject': c['assunto'], 'fromemail': 'contato@advmais.com', 'fromname': 'Prof. Marcio Carvalho de Sá', 'reply2': 'contato@advmais.com', 'priority': '3', 'charset': 'utf-8',
                           'encoding': 'quoted-printable', 'htmlconstructor': 'editor', 'html': html(c), 'textconstructor': 'editor', 'text': texto(c), f'p[{L}]': L})['id']
    v3('PUT', f'messages/{m}', {'message': {'preheader_text': c['pre']}}); S['msgs'][k] = m; salva(); return m
if __name__ == '__main__':
    a = sys.argv
    if '--extrair' in a:
        md, out = open(a[1]).read(), {}
        for x in re.finditer(r'^### (.+?) · mensagem (\d) de 9 · (.+?)\n(.*?)```\n(.*?)\n```', md, re.S | re.M):
            pub, n, st, meta, txt = x.groups(); b = re.search(r'Base: (\d+)', meta).group(1)
            if b not in BASES: continue
            out[f'mt0{n}_b{b}'] = {'msg': f'mt0{n}', 'base': b, 'publico': pub, 'status': st, 'assunto': re.search(r'Assunto: (.+)', meta).group(1).strip(),
                                   'pre': re.search(r'Pré-cabeçalho: (.+)', meta).group(1).strip(), 'texto': txt}
        json.dump(out, open(CJ, 'w'), ensure_ascii=False, indent=1); print(len(out), 'e-mails', {s: sum(1 for v in out.values() if v['status'] == s) for s in {v['status'] for v in out.values()}})
    if '--listas' in a:
        nomes = {}
        for k, c in CP.items(): nomes[c['base']] = c['publico']
        for b in BASES:
            if b in S['listas']: continue
            n = f'[holding-total-2026-12] METEÓRICO ONDA 1 · base {b} · {nomes[b]}'[:100]
            r = v3('POST', 'lists', {'list': {'name': n, 'stringid': f'ht34-meteorico-base-{b}', 'sender_url': 'https://holdingtotal.com.br', 'sender_reminder': 'Você recebe porque se cadastrou com o Prof. Marcio.'}})
            S['listas'][b] = r['list']['id']; salva(); print(b, r['list']['id'], n)
    if '--importar' in a:
        rows = json.load(open(X + 'email_valido.json')); feitos = set(S.get('importados', []))
        for b in BASES:
            if b in feitos: continue
            cs = [(r[2].strip().lower(), r[1].strip().split(' ')[0].title() if r[1] else '') for r in rows if r[0][:2] == b and str(r[3]).strip().lower() == 'não']
            for i in range(0, len(cs), 250):
                body = {'contacts': [{'email': e, 'first_name': n, 'tags': [TAG], 'subscribe': [{'listid': int(S['listas'][b])}]} for e, n in cs[i:i + 250]]}
                for t in range(4):
                    try: v3('POST', 'import/bulk_import', body); break
                    except urllib.error.HTTPError as e: print('erro', b, i, e.code, e.read()[:200]); time.sleep(5)
                time.sleep(.6)
            S.setdefault('importados', []).append(b); salva(); print('base', b, len(cs), 'importados', flush=True)
    if '--links' in a:
        cs = list(CP.values()); ex = L1.ver([slug(c) for c in cs])
        for c in cs:
            if slug(c) in ex: continue
            t = f"{c['msg']}-b{c['base']}"; sck = '|'.join(['activecampaign', 'email', 'holding-total-2026-12', 'chat', t])
            url = f'https://holdingtotal.com.br/chat?utm_source=activecampaign&utm_medium=email&utm_campaign=holding-total-2026-12&utm_content=chat&utm_term={t}&sck={quote(sck, safe="")}'
            L1.post('https://api.switchy.io/v1/links/create', {'link': {'domain': L1.DOM, 'id': slug(c), 'url': url, 'title': f"HT34 · meteórico onda 1 · {c['msg']} · e-mail · base {c['base']}", 'tags': ['holding-total-2026-12', 'meteorico-' + c['msg'], 'email']}})
        print(len(L1.ver([slug(c) for c in cs])), 'links')
    if '--ver' in a:
        for k, c in CP.items(): print(k, QUANDO[c['msg']], slug(c), c['assunto'][:50])
    if '--teste' in a:
        c = CP[a[a.index('--teste') + 1]]; m = msg(c); L = S['listas'][c['base']]
        r = v1('campaign_create', {'type': 'single', 'name': nome(c) + ' · TESTE', 'status': '0', 'public': '0', 'tracklinks': 'all', 'trackreads': '1', 'htmlunsub': '1', 'sdate': '2026-12-31 23:59:00', f'p[{L}]': L, f'm[{m}]': '100'})
        print(v1('campaign_send', {'email': 'marcospaulo@advmais.com', 'campaignid': r['id'], 'messageid': m, 'type': 'mime', 'action': 'test'}).get('result_message'))
    if '--agendar' in a:
        alvo = [x for x in a[a.index('--agendar') + 1:] if x.startswith('mt')] or list(QUANDO)
        nomes = {c['name'] for c in v3('GET', 'campaigns?limit=100&orders[id]=DESC')['campaigns']}
        for k, c in CP.items():
            if c['msg'] not in alvo: continue
            if nome(c) in nomes: print('já agendado', k); continue
            q = QUANDO[c['msg']] + ':00'
            if time.mktime(time.strptime(q, '%Y-%m-%d %H:%M:%S')) - time.time() < 600: print('menos de 10 min, pulei', k); continue
            m = msg(c); L = S['listas'][c['base']]
            r = v1('campaign_create', {'type': 'single', 'name': nome(c), 'status': '1', 'public': '0', 'tracklinks': 'all', 'trackreads': '1', 'htmlunsub': '1', 'sdate': q, f'p[{L}]': L, f'm[{m}]': '100'})
            S.setdefault('camps', {})[k] = r.get('id'); salva(); print(k, q, r.get('result_message'), r.get('id'), flush=True); time.sleep(2)
