"""tipo: script · atualizado: 2026-12-17
API durante a Imersão (18 a 20/12). Pedido do Marcos 17/12 ~14h30: "como o grupo caiu, a API vai ser super importante… 5, 6 APIs
durante o dia pra essa galera toda"; templates de ao vivo já submetidos para aprovação. Só texto, Utilidade, um botão (link do Switchy
por envio, {{1}} = slug). Nada de pitch. Uso: --criar (submete) | --status"""
import sys, os
__file__ = os.path.join(os.path.dirname(os.path.abspath(sys.argv[0])), 'ativacao_api.py'); A = sys.argv[1:]; sys.argv = ['x']
exec(open(__file__).read().split("if __name__ == '__main__':")[0])
FIM = '\n\nPara entrar, toque em *Acessar a transmissão*.'
T = {
 'ht34_live_hoje_u1': 'Aviso da sua inscrição no Holding Total: a transmissão de hoje começa às 10h, horário de Brasília. O acesso é pela área de participantes, com o e-mail da sua compra.',
 'ht34_live_hoje_u2': 'Aviso de acesso ao Holding Total: hoje tem transmissão a partir das 10h, horário de Brasília, na área de participantes. Use o e-mail da sua compra para entrar.',
 'ht34_live_comecou_u1': 'Aviso da sua inscrição no Holding Total: a transmissão de hoje começou. O seu acesso está liberado na área de participantes, com o e-mail da sua compra.',
 'ht34_live_comecou_u2': 'Aviso de acesso ao Holding Total: a transmissão já está no ar e o seu acesso está liberado na área de participantes, com o e-mail da sua compra.',
 'ht34_live_andamento_u1': 'Atualização da sua inscrição no Holding Total: a transmissão de hoje está em andamento e o seu acesso continua liberado na área de participantes.',
 'ht34_live_andamento_u2': 'Aviso de acesso ao Holding Total: a transmissão segue em andamento e o seu acesso continua ativo na área de participantes, com o e-mail da sua compra.',
 'ht34_live_retorno_u1': 'Atualização da sua inscrição no Holding Total: a transmissão de hoje foi retomada depois do intervalo. O seu acesso continua liberado na área de participantes.',
 'ht34_live_retorno_u2': 'Aviso de acesso ao Holding Total: a transmissão voltou depois da pausa e o seu acesso continua ativo na área de participantes.',
 'ht34_live_pausa_u1': 'Atualização da sua inscrição no Holding Total: a transmissão de hoje está em pausa de 1 hora para o almoço. Na volta, tem sessão de dúvidas ao vivo, e o seu acesso continua liberado na área de participantes.',
 'ht34_live_amanha_u1': 'Aviso da sua inscrição no Holding Total: o próximo dia da transmissão é amanhã, às 10h, horário de Brasília. O acesso é pela área de participantes, com o e-mail da sua compra.',
 'ht34_live_amanha_u2': 'Aviso de acesso ao Holding Total: a transmissão continua amanhã, às 10h, horário de Brasília, na área de participantes. Use o e-mail da sua compra para entrar.',
}
LINK_EX = 'ht34-ao-vivo-ap'
def criar():
    ja = templates()
    for n, t in T.items():
        if n in ja: print(n, 'já existe', ja[n].get('status'), ja[n].get('category')); continue
        corpo = {'name': n, 'language': 'pt_BR', 'category': 'UTILITY', 'structure': {'body': {'text': OLA + t + FIM, 'examples': ['Maria']},
                 'buttons': [{'type': 'URL', 'text': 'Acessar a transmissão', 'url': SW + '{{1}}', 'example': SW + LINK_EX}], 'type': 'TEXT'}}
        r = ib('POST', f'/whatsapp/2/senders/{FROM}/templates', corpo)
        print(n, r[0], (r[1].get('status'), r[1].get('category')) if isinstance(r[1], dict) else str(r[1])[:200])
# 17/12 ~17h, pedido dele: "coloque imagem na API", mensagem mais completa. Versão com imagem no cabeçalho (_img1); se não aprovar
# como Utilidade, o envio usa a _u1/_u2 só texto. A imagem de cada envio é o quadro final do GIF do mesmo momento no grupo (campo img).
T_IMG = {
 'ht34_live_hoje_img1': 'Aviso da sua inscrição na Imersão Online Holding Total: hoje tem transmissão ao vivo a partir das 10h, horário de Brasília, com a sala aberta antes. O acesso é pela área de participantes, com o e-mail da sua compra. No primeiro acesso, a senha é 12345678.',
 'ht34_live_hoje_img2': 'Aviso da sua inscrição na Imersão Online Holding Total: a transmissão de hoje começa às 10h, horário de Brasília. O seu acesso é pela área de participantes, com o e-mail da sua compra. No primeiro acesso, a senha é 12345678.',  # img1 REJECTED na hora (17/12)
 'ht34_live_hoje_img3': 'Aviso da sua inscrição na Imersão Online Holding Total: o acesso de hoje está disponível na área de participantes, com início às 10h, horário de Brasília. Entre com o e-mail da sua compra.',  # img2 também REJECTED
 'ht34_live_comecou_img1': 'Aviso da sua inscrição na Imersão Online Holding Total: a transmissão de hoje começou e o seu acesso está liberado na área de participantes. Entre com o e-mail da sua compra. No primeiro acesso, a senha é 12345678.',
 'ht34_live_andamento_img1': 'Atualização da sua inscrição na Imersão Online Holding Total: a transmissão de hoje está em andamento e o seu acesso continua liberado na área de participantes, com o e-mail da sua compra. No primeiro acesso, a senha é 12345678.',
 'ht34_live_retorno_img1': 'Atualização da sua inscrição na Imersão Online Holding Total: a transmissão de hoje foi retomada depois do intervalo, com sessão de dúvidas. O seu acesso continua liberado na área de participantes, com o e-mail da sua compra.',
 'ht34_live_pausa_img1': 'Atualização da sua inscrição na Imersão Online Holding Total: a transmissão de hoje está em pausa de 1 hora para o almoço. Na volta, tem sessão de dúvidas ao vivo, e o seu acesso continua liberado na área de participantes, com o e-mail da sua compra.',  # 18/12 12h12, pedido dele
 'ht34_live_amanha_img1': 'Aviso da sua inscrição na Imersão Online Holding Total: o próximo dia da transmissão é amanhã, às 10h, horário de Brasília, com sessão de dúvidas antes. O acesso é pela área de participantes, com o e-mail da sua compra.',
}
IMGJ = X + 'api_img.json'
def img_url(cod):
    m = json.load(open(IMGJ)) if os.path.exists(IMGJ) else {}
    if cod in m: return m[cod]
    SFK = open(os.path.expanduser('~/.config/sendflow/api_key')).read().strip()
    q = urllib.request.Request('https://sendflow.pro/sendapi/media/upload-url', data=json.dumps({'fileName': f'ht34_api_{cod}.jpg', 'contentType': 'image/jpeg'}).encode(),
                               headers={'Authorization': 'Bearer ' + SFK, 'Content-Type': 'application/json', 'User-Agent': 'curl/8.7.1'}, method='POST')
    d = json.loads(urllib.request.urlopen(q, timeout=60).read()); up = d.get('uploadUrl') or (d.get('data') or {}).get('uploadUrl')
    out = json.loads(subprocess.run(['curl', '-s', '-X', 'PUT', '-H', 'Content-Type: application/octet-stream', '--data-binary', '@' + os.path.join(B, 'artes', 'gif-evento', cod + '.jpg'), up], capture_output=True, text=True).stdout)
    m[cod] = out['data']['url']; json.dump(m, open(IMGJ, 'w'), indent=1); return m[cod]
def criar_img():
    ja = templates(); ex = img_url('g-pre-1')
    for n, t in T_IMG.items():
        if n in ja: print(n, 'já existe', ja[n].get('status'), ja[n].get('category')); continue
        corpo = {'name': n, 'language': 'pt_BR', 'category': 'UTILITY', 'structure': {'body': {'text': OLA + t + FIM, 'examples': ['Maria']},
                 'header': {'format': 'IMAGE', 'example': ex},
                 'buttons': [{'type': 'URL', 'text': 'Acessar a transmissão', 'url': SW + '{{1}}', 'example': SW + LINK_EX}], 'type': 'MEDIA'}}
        r = ib('POST', f'/whatsapp/2/senders/{FROM}/templates', corpo)
        print(n, r[0], (r[1].get('status'), r[1].get('category')) if isinstance(r[1], dict) else str(r[1])[:200])
LOGV = X + 'ao_vivo.jsonl'; DEST = 'https://holdingtotal.obv.io/login'
def fone_venda(ddd, fone):
    """[BASE] Vendas Aprovadas: a coluna Telefone já vem com o DDD; só junta o DDD quando o número tem 8 ou 9 dígitos (bug 17/12: DDD+Telefone dava 1111…, número inválido e a mesma pessoa duas vezes)."""
    f = re.sub(r'\D', '', str(fone)); return f if len(f) >= 10 else re.sub(r'\D', '', str(ddd)) + f
def todos():
    """Compradores (sem reembolso, inclusive ofertas fora do CONFIG), sócios ativos e compradores do Método Perfeito; um por número."""
    out = {}
    c = ler('Compradores HT 34!A1:S1000'); h = c[0]; i = {k.strip(): n for n, k in enumerate(h)}
    for r in c[1:]:
        r = r + [''] * (len(h) - len(r))
        if any(r) and r[i['Pediu reembolso?']].strip().upper() != 'SIM' and tel(r[i['Telefone']]): out.setdefault(tel(r[i['Telefone']]), {'nome': r[i['Nome']], 'base': 'comprador'})
    v = ler('[BASE] Vendas Aprovadas!A1:AH1000'); hv = v[0]; vi = {k.strip(): n for n, k in enumerate(hv)}
    for r in v[1:]:
        r = r + [''] * (len(hv) - len(r))
        if any(r) and r[vi['Status da Transação']] == 'APPROVED' and r[vi['Cancelou?']].upper() != 'SIM':
            t = tel(fone_venda(r[vi['DDD']], r[vi['Telefone']])); t and out.setdefault(t, {'nome': r[vi['Nome']], 'base': 'comprador'})
    s_ = ler('Ativação Sócios HT 34!A1:S1000')
    for r in s_[1:]:
        r = r + [''] * (19 - len(r))
        if any(r) and tel(r[7]) and str(r[13]).strip().upper() in ('SIM', 'NÃO'): out.setdefault(tel(r[7]), {'nome': r[4], 'base': 'sócio'})
    o = subprocess.run(['python3', '-I', os.path.join(R, 'automacao/planilha-local/planilha.py'), 'ler', '1bx_EuDyYrqkKVhRAegpKS8fSZmJhxBwhosFWnyhJlPk', 'Compradores!A1:E400'], capture_output=True, text=True)
    for r in json.loads(o.stdout)['r'][1:]:
        r = r + [''] * (5 - len(r))
        if tel(r[3]): out.setdefault(tel(r[3]), {'nome': r[1], 'base': 'método perfeito'})
    res, vis = [], set()   # um por número (últimos 8 dígitos): a mesma pessoa pode vir das duas abas com formatos diferentes
    for t, p in out.items():
        if t[-8:] in vis: continue
        vis.add(t[-8:]); res.append(dict(p, tel=t))
    return res
def link(cod):
    SWK = open(os.path.expanduser('~/.config/switchy/api_key')).read().strip(); slug = f'ht34-live-{cod}-ap'
    b = {'link': {'domain': 'o.holdingtotal.com.br', 'id': slug, 'url': DEST, 'title': f'HT34 ao vivo · {cod} (API)', 'tags': ['holding-total-2026-12', 'ao-vivo', 'api']}}
    q = urllib.request.Request('https://api.switchy.io/v1/links/create', data=json.dumps(b).encode(), headers={'Api-Authorization': SWK, 'Content-Type': 'application/json', 'User-Agent': 'ht34-mensageria'}, method='POST')
    try: urllib.request.urlopen(q, timeout=60)
    except urllib.error.HTTPError as e:
        if e.code not in (400, 409, 500): raise   # Switchy devolve 500 quando o link já existe (17/12)
    return slug
def envia(cod, base, teste, img=None):
    ts = templates(); tpl = next((n for n in (base + '_img1', base + '_img2', base + '_img3') if (ts.get(n, {}).get('status'), ts.get(n, {}).get('category')) == ('APPROVED', 'UTILITY')), None)
    hdr = {'header': {'type': 'IMAGE', 'mediaUrl': img_url(img)}} if '_img' in (tpl or '') else {}
    if not tpl: sys.exit(f'{cod}: nenhum {base}_img APPROVED/UTILITY, não saiu (regra 19/12: API sempre com imagem)')
    bulk = 'ht34-' + cod + ('-teste-' + time.strftime('%H%M%S') if teste else '')
    if not teste and os.path.exists(LOGV) and any(json.loads(l).get('bulk') == bulk for l in open(LOGV)): sys.exit('já enviado: ' + bulk)
    tst = [{'nome': n, 'tel': open(D + f).read().strip(), 'base': 'teste'} for n, f in (('Marcos', 'teste_1203'), ('Arthur', 'teste_arthur'))]
    P = tst if teste else todos() + tst; slug = link(cod)
    if not teste: open(LOGV, 'a').write(json.dumps({'bulk': bulk, 'estado': 'iniciado', 'inicio': time.strftime('%d/%m %H:%M:%S')}) + '\n')
    ok = rej = 0; rec = []
    for j in range(0, len(P), 200):
        ms = [{'from': FROM, 'to': p['tel'], 'content': {'templateName': tpl, 'language': 'pt_BR', 'templateData': {**hdr,
               'body': {'placeholders': [(p['nome'] or '').strip().split(' ')[0].title() or 'tudo bem']}, 'buttons': [{'type': 'URL', 'parameter': slug}]}}} for p in P[j:j + 200]]
        for _ in range(5):
            st, r = ib('POST', '/whatsapp/1/message/template', {'bulkId': bulk, 'messages': ms})
            if st == 200: break
            time.sleep(5)
        else: print('lote falhou', j, st, str(r)[:200]); continue
        for p, m in zip(P[j:j + 200], r.get('messages', [])):
            a = m['status']['groupName'] in ('PENDING', 'DELIVERED'); ok += a; rej += not a; rec.append([p['nome'], p['tel'], p['base'], m['status']['groupName']])
    reg = {'bulk': bulk, 'template': tpl, 'alvo': len(P), 'aceitos': ok, 'rejeitados': rej, 'link': slug, 'fim': time.strftime('%d/%m %H:%M:%S')}
    if not teste:
        open(LOGV, 'a').write(json.dumps(reg) + '\n')
        with open(X + f'ao_vivo_{bulk}.csv', 'w', newline='') as f: csv.writer(f).writerows([['nome', 'telefone', 'base', 'status']] + rec)
    print(json.dumps(reg))
if '--criar' in A: criar()
if '--criar-img' in A: criar_img()
if '--contar' in A:
    T_ = todos(); import collections; print(len(T_), collections.Counter(p['base'] for p in T_))
if '--rodada' in A:
    sys.path.insert(0, B); import evento_regua
    cod = A[A.index('--rodada') + 1]; r = next(x for x in evento_regua.R if x['cod'] == cod and x['canal'] == 'API'); envia(cod, r['copy'], '--teste' in A, r.get('img'))
if '--status' in A:
    ja = templates(); [print(n, ja.get(n, {}).get('status'), ja.get(n, {}).get('category')) for n in list(T) + list(T_IMG)]
