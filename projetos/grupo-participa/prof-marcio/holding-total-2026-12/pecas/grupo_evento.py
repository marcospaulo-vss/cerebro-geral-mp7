"""tipo: script · atualizado: 2026-12-17
Grupos da régua do evento (evento_regua.py) e da régua de conteúdo de 17/12. Pelo 0541 (6536 caiu), uma conta por ação, menção sem admins
só nas mensagens de AO VIVO/COMEÇOU. Grupos: HT34 #2 e Turma Método Perfeito #1 (o #6, com 7 pessoas, só se o 0541 for admin lá).
Uso: --links (cria os links curtos -g) | --previa (Contingência, uma mensagem por peça, em ordem) | --agendar (peças AGENDA, ainda não
agendadas) | --agora <cod> (peça COMANDO, sai na hora). Registro: ~/.local/share/ht34/grupo_evento.json"""
import json, os, sys, subprocess, time, urllib.request, urllib.error
B = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, B); sys.dont_write_bytecode = True
import evento_regua
X = os.path.expanduser('~/.local/share/ht34/'); REG = X + 'grupo_evento2.json'  # v1 (até 17/12 17h) em grupo_evento_v1.json, cancelada
K = open(os.path.expanduser('~/.config/sendflow/api_key')).read().strip(); H = {'Authorization': 'Bearer ' + K, 'Content-Type': 'application/json', 'User-Agent': 'curl/8.7.1', 'Accept': '*/*'}
CONT_REL, CONT_GID, C0541 = 'JdyS5RoWxQk57twFG9Im', '120363409772085182', 'KQXPt5wwslHavxEWlJJ7'
ALVOS = [('6SO66LlVdd6j00IH2EYT', '120363432737707730', 'HT34 #2'), ('qPm2UwYZiGE75hU5iN48', '120363436862173118', 'Método Perfeito')]
ART = os.path.join(B, 'artes', 'gif-evento'); OBVIO = 'https://holdingtotal.obv.io/login'
SLUG = {  # link curto com cara de copy, sufixo -g (um por peça)
 'g-pre-1': 'ht34-amanha-comeca-g', 'g-pre-2': 'ht34-dia-um-g', 'g-pre-3': 'ht34-dia-dois-g', 'g-pre-4': 'ht34-dia-tres-g', 'g-pre-5': 'ht34-check-in-hoje-g', 'g-pre-6': 'ht34-e-hoje-g'}
def slug(cod): return SLUG.get(cod) or 'ht34-' + cod.replace('g-', '') + '-g'
CONTEUDO = 'c-trailer c-dia1 c-dia2 c-dia3 c-frase'.split()
def reg():
    return json.load(open(REG)) if os.path.exists(REG) else {}
def salva(r): json.dump(r, open(REG, 'w'), ensure_ascii=False, indent=1)
def req(m, u, b=None):
    q = urllib.request.Request('https://sendflow.pro/sendapi/' + u, data=json.dumps(b).encode() if b is not None else None, headers=H, method=m)
    try: return json.loads(urllib.request.urlopen(q, timeout=90).read())
    except urllib.error.HTTPError as e:
        t = e.read().decode()[:300]
        if 'api-key-blocked' in t: sys.exit('PAROU: api-key-blocked (' + t[:120] + ')')   # regra: parar no primeiro bloqueio
        return {'erro': e.code, 'txt': t}
def midia(cod):
    r = reg(); m = r.setdefault('midia', {})
    if cod in m: return m[cod]
    for _ in range(6):
        d = req('POST', 'media/upload-url', {'fileName': f'ht34_{cod}.mp4', 'contentType': 'video/mp4'}); up = d.get('uploadUrl') or (d.get('data') or {}).get('uploadUrl')
        if up: break
        print('upload-url', cod, str(d)[:120]); time.sleep(30)
    else: sys.exit('PAROU: upload-url falhou para ' + cod)
    out = json.loads(subprocess.run(['curl', '-s', '-X', 'PUT', '-H', 'Content-Type: application/octet-stream', '--data-binary', '@' + os.path.join(ART, cod + '.mp4'), up], capture_output=True, text=True).stdout)
    m[cod] = out['data']['url']; salva(r); time.sleep(8); return m[cod]
def pecas():
    """[(cod, dia, hora, modo, tipo, item)] da régua do evento (v2), em ordem."""
    out = [(r['cod'], r['dia'], r['hora'], r['modo'], 'gif' if r['arte'] else 'nome', r) for r in evento_regua.R if r['canal'] == 'GRUPO']
    return sorted(out, key=lambda x: (x[1][3:5], x[1][:2], x[2]))
def texto(r, mp):
    if not mp: return r['copy']
    return r.get('copy_mp') or r['copy'].replace('e-mail da sua compra', 'e-mail da sua compra do Método Perfeito')
def msg(cod, r, mp=False):
    arq = cod + '-mp' if (mp and r.get('arte_mp')) else cod
    return {'type': 'videoMessage', 'message': {'video': {'url': midia(arq)}, 'caption': texto(r, mp).replace('{LINK}', 'https://o.holdingtotal.com.br/' + slug(cod)), 'gifPlayback': True, 'mimetype': 'video/mp4'}}
a = sys.argv[1:]
if '--links' in a:
    SK = open(os.path.expanduser('~/.config/switchy/api_key')).read().strip()
    for cod, *_ in [p for p in pecas() if p[4] == 'gif']:
        b = {'link': {'domain': 'o.holdingtotal.com.br', 'id': slug(cod), 'url': OBVIO, 'title': f'HT34 grupo · {cod}', 'tags': ['holding-total-2026-12', 'evento', 'grupo']}}
        q = urllib.request.Request('https://api.switchy.io/v1/links/create', data=json.dumps(b).encode(), headers={'Api-Authorization': SK, 'Content-Type': 'application/json', 'User-Agent': 'ht34-mensageria'}, method='POST')
        try: urllib.request.urlopen(q, timeout=60); print('ok', slug(cod))
        except urllib.error.HTTPError as e: print('link', slug(cod), e.code, e.read()[:100])
        time.sleep(0.5)
if '--previa' in a:
    P = [p for p in pecas() if p[4] == 'gif' and (not a[a.index('--previa') + 1:] or p[0] in a)]
    ms = [{'type': 'extendedTextMessage', 'message': {'text': f'*PRÉVIA · RÉGUA DO EVENTO HT34 (v2, fundo novo)* · {len(P)} peças de grupo em ordem de horário, pelo 0541. Trocas de nome não entram na prévia (estão no artefato e na planilha).'}}]
    for cod, dia, hora, modo, tipo, r in P:
        ms.append({'type': 'extendedTextMessage', 'message': {'text': f'*{dia} {hora}* · {cod} · ' + ('SAI QUANDO O MARCOS AVISAR' if modo == 'COMANDO' else 'agendado') + (' · versão do grupo HT34' if (r.get('copy_mp') or r.get('arte_mp')) else '')}})
        ms.append(msg(cod, r))
        if r.get('copy_mp') or r.get('arte_mp'):
            ms.append({'type': 'extendedTextMessage', 'message': {'text': f'*{dia} {hora}* · {cod} · versão do grupo do MÉTODO PERFEITO'}}); ms.append(msg(cod, r, True))
    for i in range(0, len(ms), 20):  # lotes de 20 mensagens por ação
        r = req('POST', 'actions/send-messages', {'releaseId': CONT_REL, 'accountsFrom': 'accounts', 'accounts': [C0541], 'to': {'type': 'groups', 'ids': [CONT_GID]}, 'data': {'messages': ms[i:i + 20]}})
        print('prévia', i, r.get('id') or r.get('actionId') or r); time.sleep(25)
def agenda(cod, dia, hora, tipo, r0, quando=None):
    r = reg(); feitos = r.setdefault('acoes', {})
    if cod in feitos: print(cod, 'já agendado', feitos[cod]); return
    q = quando or f'2026-{dia[3:5]}-{dia[:2]}T{hora}:00-03:00'; ids = list(r.get('parcial', {}).get(cod, []))
    for rel, gid, nome in ALVOS:
        if any(n == nome for n, i in ids): continue
        if tipo == 'nome':
            if rel != ALVOS[0][0]: continue   # troca de nome só no grupo do HT34
            b = {'releaseId': rel, 'accountsFrom': 'accounts', 'accounts': [C0541], 'to': {'type': 'groups', 'ids': [gid]}, 'data': {'subject': r0['copy']}}
            if q != 'agora': b['scheduledTo'] = q
            x = req('POST', 'actions/update-group-subject', b)
        else:
            vivo = any(w in cod for w in ('-on', '-volta', '-sala'))
            b = {'releaseId': rel, 'accountsFrom': 'accounts', 'accounts': [C0541], 'to': {'type': 'groups', 'ids': [gid]}, 'data': {'messages': [msg(cod, r0, nome == 'Método Perfeito')]},
                 'options': {'mentionAllParticipants': vivo, 'mentionAllSkipAdmins': vivo}}
            if q != 'agora': b['scheduledTo'] = q
            x = req('POST', 'actions/send-messages', b)
        ids.append([nome, x.get('id') or x.get('actionId') or x]); print(cod, nome, ids[-1][1])
        if isinstance(ids[-1][1], str): r = reg(); r.setdefault('parcial', {})[cod] = ids; salva(r)
        time.sleep(20)
    if all(isinstance(i, str) for n, i in ids): r = reg(); r.setdefault('acoes', {})[cod] = ids; salva(r)
    else: sys.exit(f'PAROU em {cod}: {ids}')
if '--agendar' in a:
    so = a[a.index('--agendar') + 1:]
    for cod, dia, hora, modo, tipo, r0 in pecas():
        if modo == 'AGENDA' and (not so or cod in so): agenda(cod, dia, hora, tipo, r0)
if '--agora' in a:
    cod = a[a.index('--agora') + 1]; p = next(p for p in pecas() if p[0] == cod); agenda(cod, p[1], p[2], p[4], p[5], 'agora')
if '--lista' in a:
    for p in pecas(): print(p[1], p[2], p[3], p[4], p[0])
