"""tipo: script · atualizado: 2026-12-17
API "grupo novo" (pedido do Marcos Paulo, 17/12 ~10h): o grupo dos compradores #1 foi suspenso pelo WhatsApp em 16/12;
avisar quem estava nele (e ainda não entrou no #2) para entrar no grupo novo. Imagem chamativa (artes/ht34_grupo_novo.jpg),
Utilidade, um botão. Público: export do SendFlow da campanha (lista em ~/.local/share/ht34/susp/leads.csv, fora do git).
Uso: --link (cria o link curto) · --criar (submete o template) · --status · --teste · --envio"""
import os, sys, json, csv, re, time, urllib.request
B = os.path.dirname(os.path.abspath(__file__)); sys.argv_ = sys.argv; __file__x = os.path.join(B, 'ativacao_api.py')
src = open(__file__x).read().split("if __name__ == '__main__':")[0]; g = {'__file__': __file__x, '__name__': 'x'}; exec(src, g)
ib, templates, ler, tel, FROM, D, X, SW = g['ib'], g['templates'], g['ler'], g['tel'], g['FROM'], g['D'], g['X'], g['SW']
NOME = 'ht34_grupo_novo_img1'; SLUG = 'ht34-grupo-novo-ap'
DEST = 'https://chat.whatsapp.com/HbyjoPpxk5S8zefO4BBuhs'   # grupo #2 (o que tem os agendados do 6536 e a descrição)
IMG = 'https://storage.sendflow.pro/temp/sendapi-uploads/Aio89bRO1kRK04YffONkJaYGWe73/a075e925-2a6b-4550-b1c9-ce201e3bad08/ht34_grupo_novo.jpg'
TXT = ('Olá, {{1}}.\n\nAviso da sua inscrição no Holding Total, de 18 a 20/12: o grupo dos participantes em que você estava foi suspenso '
       'pelo WhatsApp e não recebe mais mensagens. A equipe abriu um grupo novo, e é nele que os links de acesso de 18, 19 e 20/12 serão enviados.'
       '\n\nPara continuar recebendo, toque em *Entrar no grupo novo*.')
S = os.path.expanduser('~/.local/share/ht34/susp/')

def publico():
    L = list(csv.reader(open(S + 'leads.csv', encoding='utf-8-sig'), delimiter=';'))[1:]
    g1 = [r[3] for r in L if r[1].endswith('#1')]; outros = {r[3][-8:] for r in L if not r[1].endswith('#1')}
    eq = json.load(open(os.path.expanduser('~/.config/sendflow/admins-equipe.json')))
    time_ = {x['number'][-8:] for k in ('admins', 'operacao', 'contingencia_nao_por_em_grupo', 'fora_da_lista_desde_25_11') for x in eq.get(k, []) if isinstance(x, dict)}
    nomes = {}
    for aba, cn, ct in (('Compradores HT 34!A1:S1000', 'Nome', 'Telefone'),):
        c = ler(aba); h = {k.strip(): n for n, k in enumerate(c[0])}
        for r in c[1:]:
            r = r + [''] * 30; t = tel(r[h[ct]])
            if t: nomes[t[-8:]] = r[h[cn]]
    for r in ler('Ativação Sócios HT 34!A1:S1000')[1:]:
        r = r + [''] * 20
        if tel(r[7]): nomes.setdefault(tel(r[7])[-8:], r[4])
    out, vis = [], set()
    for t in g1:
        k = t[-8:]
        if k in outros or k in time_ or k in vis: continue
        vis.add(k); out.append({'tel': t, 'nome': (nomes.get(k) or '').strip().split(' ')[0].title() or 'tudo bem'})
    return out

def enviar(lista, bulk):
    ms = [{'from': FROM, 'to': p['tel'], 'content': {'templateName': NOME, 'language': 'pt_BR', 'templateData': {
        'body': {'placeholders': [p['nome']]}, 'header': {'type': 'IMAGE', 'mediaUrl': IMG}, 'buttons': [{'type': 'URL', 'parameter': SLUG}]}}} for p in lista]
    s, r = ib('POST', '/whatsapp/1/message/template', {'bulkId': bulk, 'messages': ms})
    ac = [m for m in r.get('messages', [])] if isinstance(r, dict) else []
    rej = [m for m in ac if m['status']['groupName'] == 'REJECTED']
    with open(X + f'grupo_novo_{bulk}.csv', 'w', newline='') as f:
        csv.writer(f).writerows([['nome', 'telefone', 'status', 'quando', 'messageId']] + [[p['nome'], p['tel'], m['status']['groupName'], time.strftime('%d/%m %H:%M'), m['messageId']] for p, m in zip(lista, ac)])
    print(bulk, s, 'alvo', len(lista), 'aceitos', len(ac) - len(rej), 'rejeitados', len(rej), (rej[:2] if rej else ''))

def extra():
    """17/12 ~11h (ordem: 'mandar para todos os leads sobre esse aviso'): compradores e sócios marcados com grupo SIM na planilha
    da equipe que não estão no #2/#6 e não receberam o aviso das 10:33 (entraram no #1 com outro número, por exemplo)."""
    T = list(csv.reader(open(S + 'leads_todos.csv', encoding='utf-8-sig'), delimiter=';'))[1:]
    em2 = {r[3][-8:] for r in T if not r[1].endswith('#1')}
    ja = {r[1][-8:] for f in ('grupo_novo_ht34-grupo-novo.csv', 'ativacao_ht34-grupo-leads-1712.csv') for r in list(csv.reader(open(X + f)))[1:]}
    eq = json.load(open(os.path.expanduser('~/.config/sendflow/admins-equipe.json')))
    tm = {x['number'][-8:] for k in eq for x in (eq[k] if isinstance(eq[k], list) else []) if isinstance(x, dict)}
    out, vis = [], set()
    c = ler('Compradores HT 34!A1:S1000'); h = {k.strip(): n for n, k in enumerate(c[0])}
    rows = [(r + [''] * 30)[:30] for r in c[1:]]
    cand = [(tel(r[h['Telefone']]), r[h['Nome']], r[h['Entrou no grupo?']]) for r in rows if r[h['Pediu reembolso?']].strip().upper() != 'SIM']
    cand += [(tel(r[7]), r[4], r[11]) for r in [(x + [''] * 20) for x in ler('Ativação Sócios HT 34!A1:S1000')[1:]] if str(r[13]).strip().upper() in ('SIM', 'NÃO')]
    for t, n, g in cand:
        k = (t or '')[-8:]
        if not t or g.strip().upper() != 'SIM' or k in em2 or k in ja or k in tm or k in vis: continue
        vis.add(k); out.append({'tel': t, 'nome': (n or '').strip().split(' ')[0].title() or 'tudo bem'})
    return out

def fone_venda(ddd, fone):
    """[BASE] Vendas Aprovadas: a coluna Telefone já vem com o DDD; só junta o DDD quando o número tem 8 ou 9 dígitos (bug 17/12: DDD+Telefone dava 1111…, número inválido e a mesma pessoa duas vezes)."""
    f = re.sub(r'\D', '', str(fone)); return f if len(f) >= 10 else re.sub(r'\D', '', str(ddd)) + f
def todos_ht():
    """17/12 ~21h (ordem: 'mande para todo mundo que o grupo foi suspenso, foi criado outro, reforce'): todos os compradores do HT34
    (sem reembolso, inclusive ofertas fora do CONFIG) e sócios ativos, um por número, sem a equipe. Sem o Método Perfeito (grupo próprio, não caiu)."""
    eq = json.load(open(os.path.expanduser('~/.config/sendflow/admins-equipe.json')))
    tm = {x['number'][-8:] for k in eq for x in (eq[k] if isinstance(eq[k], list) else []) if isinstance(x, dict)}
    out = {}
    c = ler('Compradores HT 34!A1:S1000'); h = {k.strip(): n for n, k in enumerate(c[0])}
    for r in c[1:]:
        r = r + [''] * 30
        if any(r) and r[h['Pediu reembolso?']].strip().upper() != 'SIM' and tel(r[h['Telefone']]): out.setdefault(tel(r[h['Telefone']]), r[h['Nome']])
    v = ler('[BASE] Vendas Aprovadas!A1:AH1000'); vi = {k.strip(): n for n, k in enumerate(v[0])}
    for r in v[1:]:
        r = r + [''] * 40
        if any(r) and r[vi['Status da Transação']] == 'APPROVED' and r[vi['Cancelou?']].upper() != 'SIM':
            t = tel(fone_venda(r[vi['DDD']], r[vi['Telefone']])); t and out.setdefault(t, r[vi['Nome']])
    for r in ler('Ativação Sócios HT 34!A1:S1000')[1:]:
        r = r + [''] * 20
        if any(r) and tel(r[7]) and str(r[13]).strip().upper() in ('SIM', 'NÃO'): out.setdefault(tel(r[7]), r[4])
    res, vis = [], set()
    for t, n in out.items():
        k = t[-8:]
        if k in tm or k in vis: continue
        vis.add(k); res.append({'tel': t, 'nome': (n or '').strip().split(' ')[0].title() or 'tudo bem'})
    return res

a = sys.argv[1:]
if '--extra' in a: print('extra', len(extra())); 
if '--todos' in a: print('todos', len(todos_ht()))
if '--envio-todos' in a:
    if os.path.exists(X + 'grupo_novo_ht34-grupo-novo-todos.csv'): sys.exit('já enviado: ht34-grupo-novo-todos')
    enviar(todos_ht(), 'ht34-grupo-novo-todos')
if '--envio-extra' in a: enviar(extra(), 'ht34-grupo-novo-extra')
if '--link' in a:
    K = open(os.path.expanduser('~/.config/switchy/api_key')).read().strip()
    b = {'link': {'domain': 'o.holdingtotal.com.br', 'id': SLUG, 'url': DEST, 'title': 'HT34 · grupo novo (API)', 'tags': ['holding-total-2026-12', 'grupo-novo', 'ap']}}
    q = urllib.request.Request('https://api.switchy.io/v1/links/create', data=json.dumps(b).encode(), headers={'Api-Authorization': K, 'Content-Type': 'application/json', 'User-Agent': 'ht34-mensageria'}, method='POST')
    try: urllib.request.urlopen(q, timeout=60); print('link ok', SW + SLUG)
    except urllib.error.HTTPError as e: print('link ERRO', e.code, e.read()[:200])
if '--criar' in a:
    corpo = {'name': NOME, 'language': 'pt_BR', 'category': 'UTILITY', 'structure': {'header': {'format': 'IMAGE', 'example': IMG},
             'body': {'text': TXT, 'examples': ['Maria']}, 'buttons': [{'type': 'URL', 'text': 'Entrar no grupo novo', 'url': SW + '{{1}}', 'example': SW + SLUG}], 'type': 'MEDIA'}}
    print(ib('POST', f'/whatsapp/2/senders/{FROM}/templates', corpo))
if '--status' in a:
    t = templates().get(NOME, {}); print(NOME, t.get('status'), t.get('category')); P = publico(); print('público', len(P))
if '--teste' in a or '--envio' in a:
    t = templates().get(NOME, {})
    if (t.get('status'), t.get('category')) != ('APPROVED', 'UTILITY'): sys.exit(f'{NOME}: {t.get("status")} {t.get("category")}, não sai')
    if '--teste' in a: enviar([{'tel': open(D + f).read().strip(), 'nome': n} for n, f in (('Marcos', 'teste_1203'), ('Arthur', 'teste_arthur'))], 'ht34-grupo-novo-teste-' + time.strftime('%H%M%S'))
    else: enviar(publico(), 'ht34-grupo-novo')
