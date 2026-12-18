"""tipo: script · atualizado: 2026-12-18
Painel da mensageria do evento HT34 (artefato "Régua do evento HT34"), no formato que o Marcos pediu em 18/12 ~09h50:
uma aba por dia (Véspera, Dia 1, Dia 2, Dia 3) e, dentro de cada dia, três colunas lado a lado: API, Grupo e E-mail,
cada mensagem separada, com a copy, a arte e o status (saiu / agendada / espera você).
Status: API pelo log do relógio (ao_vivo_roda.log e ativacao_roda.log, com aceitos); grupo pelo registro do SendFlow
(grupo_evento2.json) e pelo horário (a página marca "saiu" sozinha quando passa a hora de uma peça agendada);
peças de comando (almoço, volta, encerramento) ficam "espera você" até saírem.
Uso: python3 -I painel_evento.py <pasta de saída>   (gera index.html; as artes já estão no artefato)
     python3 -I painel_evento.py --dados             (só o JSON das peças, para a aba Disparos › Evento do sistema; ver painel/sobe_evento.py)"""
import html, json, os, re, subprocess, sys, datetime as dt
B = os.path.dirname(os.path.abspath(__file__)); X = os.path.expanduser('~/.local/share/ht34/')
O = sys.argv[1] if len(sys.argv) > 1 else '.'; DADOS = O == '--dados'; ITENS = []
MID = json.load(open(X + 'grupo_evento2.json')).get('midia', {}); AIMG = json.load(open(X + 'api_img.json')) if os.path.exists(X + 'api_img.json') else {}
R = json.loads(subprocess.run(['python3', '-I', B + '/evento_regua.py', '--json'], capture_output=True, text=True).stdout)
src = open(B + '/ao_vivo_api.py').read()
T = {m.group(1): m.group(2) for m in re.finditer(r"'(ht34_live_\w+_(?:u1|img1|img3))': '([^']+)'", src)}
REG = json.load(open(X + 'grupo_evento2.json')).get('acoes', {})
e = html.escape

def log(arq):  # {codigo: (hora, dados)} só envios reais (não testes)
    out = {}
    if not os.path.exists(X + arq): return out
    for ln in open(X + arq):
        m = re.match(r'(\d\d/\d\d) (\d\d:\d\d):\d\d (\S+) envio \| (\{.*\}) \|', ln)
        if m:
            try: out[m.group(3)] = (m.group(1), m.group(2), json.loads(m.group(4)))
            except Exception: pass
    return out
APIL = log('ao_vivo_roda.log'); ATIV = log('ativacao_roda.log')

DIAS = [('17/12', 'Véspera', 'quinta, 17/12'), ('18/12', 'Dia 1', 'sexta, 18/12'), ('19/12', 'Dia 2', 'sábado, 19/12'), ('20/12', 'Dia 3', 'domingo, 20/12')]
L = lambda c: {'g-pre-1': 'ht34-amanha-comeca-g', 'g-pre-2': 'ht34-dia-um-g', 'g-pre-3': 'ht34-dia-dois-g', 'g-pre-4': 'ht34-dia-tres-g',
               'g-pre-5': 'ht34-check-in-hoje-g', 'g-pre-6': 'ht34-e-hoje-g'}.get(c, 'ht34-' + c[2:] + '-g')
MP = lambda r: r.get('copy_mp') or r['copy'].replace('e-mail da sua compra', 'e-mail da sua compra do Método Perfeito')
ts = lambda d, h: int(dt.datetime.strptime(f'2026-{d[3:5]}-{d[:2]} {h}', '%Y-%m-%d %H:%M').replace(tzinfo=dt.timezone(dt.timedelta(hours=-3))).timestamp())
NAPI = {'ht34_live_hoje': 'É hoje: a transmissão começa às 10h', 'ht34_live_comecou': 'Começou: o seu acesso está liberado', 'ht34_live_andamento': 'Em andamento: o acesso continua liberado', 'ht34_live_retorno': 'Voltamos do intervalo', 'ht34_live_amanha': 'Amanhã, às 10h, tem mais'}
SEG = {'CHECKIN': 'sem check-in', 'GRUPO': 'fora do grupo', 'SOCIO_CK': 'sócio sem check-in', 'SOCIO_GR': 'sócio fora do grupo'}

def item(canal, d, h, titulo, quem, st, partes=(), cls=''):
    ITENS.append({'canal': canal, 'd': d, 'h': h, 'ts': ts(d, h), 'titulo': titulo, 'quem': quem, 'k': st[0], 'st': st[1] or '', 'cls': cls, 'partes': list(partes)})

def card(d, h, titulo, quem, corpo, st, cls=''):
    # st: ('ok', texto) já confirmado | ('ag', None) agendada (a página vira "saiu" sozinha) | ('cmd', None) espera você | ('no', texto)
    k, txt = st[0], st[1] or ""
    pill = {'ok': f'<span class="p ok">✓ {e(txt)}</span>', 'no': f'<span class="p no">{e(txt)}</span>',
            'cmd': '<span class="p cmd">espera você avisar</span>', 'ag': '<span class="p ag">agendada</span>'}[k]
    return (f'<article class="c {cls}" data-ts="{ts(d, h)}" data-k="{k}"><header><b class="hr">{h}</b>{pill}</header>'
            f'<h4>{e(titulo)}</h4><p class="q">{e(quem)}</p>' + (f'<details><summary>Ver a mensagem</summary>{corpo}</details>' if corpo else '') + '</article>')

def midia(v, img=False):
    if img: return f'<img loading="lazy" src="{v}.jpg" alt="">'
    return f'<video data-src="{v}.mp4" poster="{v}.jpg" muted loop playsinline controls preload="none"></video>'

def st_grupo(r):
    if r['modo'] == 'COMANDO': return ('ok', 'saiu') if r['cod'] in REG else ('cmd', None)
    return ('ag', None) if r['cod'] in REG else ('no', 'não agendada')

cols = {d: {'API': [], 'GRUPO': [], 'EMAIL': []} for d, _, _ in DIAS}
for r in R:
    d, h = r['dia'], r['hora']
    if r['canal'] == 'API':
        base = r['copy']; img = base + ('_img3' if base.endswith('hoje') else '_img1'); txt = T.get(img) or T.get(base + '_u1', '')
        if r['cod'] in APIL:
            dd, hh, x = APIL[r['cod']]; st = ('ok', f"saiu {hh} · {x.get('aceitos')} aceitos")
        else: st = ('cmd', None) if r['modo'] == 'COMANDO' else ('ag', None)
        corpo = f'<div class="m">{midia(r["img"], True)}<pre>{e("Olá, Maria." + chr(10) * 2 + txt + chr(10) * 2 + "[ botão: Acessar a transmissão ]")}</pre></div>'
        tit = NAPI.get(base, base) + (' (' + r['peca'].split(' · ')[-1] + ')' if r['peca'].count(' · ') > 1 else ''); quem = 'Compradores, sócios e Método Perfeito (~236) · R$ 0,08 cada'
        cols[d]['API'].append((h, card(d, h, tit, quem, corpo, st)))
        item('API', d, h, tit, quem, st, [{'lb': 'Como a pessoa recebe', 'img': AIMG.get(r['img'], ''), 'txt': 'Olá, Maria.\n\n' + txt + '\n\n[ botão: Acessar a transmissão ]'}])
    elif r['arte'] is None:
        cols[d]['GRUPO'].append((h, card(d, h, 'Nome do grupo: ' + r['copy'], 'Só o grupo HT34 #2', '', st_grupo(r), 'acao')))
        item('GRUPO', d, h, 'Nome do grupo: ' + r['copy'], 'Só o grupo HT34 #2', st_grupo(r), cls='acao')
    else:
        lk = 'https://o.holdingtotal.com.br/' + L(r['cod']); dup = r.get('arte_mp') or r.get('copy_mp')
        corpo = f'<p class="lb">HT34 #2{"" if dup else " e Turma Método Perfeito"}</p><div class="m">{midia(r["cod"])}<pre>{e(r["copy"].replace("{LINK}", lk))}</pre></div>'
        if dup: corpo += f'<p class="lb">Turma Método Perfeito (isenção)</p><div class="m">{midia(r["cod"] + "-mp" if r.get("arte_mp") else r["cod"])}<pre>{e(MP(r).replace("{LINK}", lk))}</pre></div>'
        cols[d]['GRUPO'].append((h, card(d, h, r['peca'], 'HT34 #2 + Turma Método Perfeito · pelo 0541', corpo, st_grupo(r))))
        pt = [{'lb': 'HT34 #2' + ('' if dup else ' e Turma Método Perfeito'), 'vid': MID.get(r['cod'], ''), 'txt': r['copy'].replace('{LINK}', lk)}]
        if dup: pt.append({'lb': 'Turma Método Perfeito (isenção)', 'vid': MID.get(r['cod'] + '-mp' if r.get('arte_mp') else r['cod'], ''), 'txt': MP(r).replace('{LINK}', lk)})
        item('GRUPO', d, h, r['peca'], 'HT34 #2 + Turma Método Perfeito · pelo 0541', st_grupo(r), pt)
# API individual de ativação (quem falta check-in ou grupo) e reforço do grupo novo
for cod, (dd, hh, x) in ATIV.items():
    if dd not in cols: continue
    seg = ', '.join(f'{v} {SEG.get(k, k)}' for k, v in (x.get('segmentos') or {}).items())
    cols[dd]['API'].append((hh, card(dd, hh, 'Aviso individual: falta check-in ou grupo', f'Só quem estava pendente: {seg}', '', ('ok', f"saiu {hh} · {x.get('aceitos')} aceitos"), 'ativ')))
    item('API', dd, hh, 'Aviso individual: falta check-in ou grupo', f'Só quem estava pendente: {seg}', ('ok', f"saiu {hh} · {x.get('aceitos')} aceitos"), cls='ativ')
cols['17/12']['API'].append(('21:24', card('17/12', '21:24', 'O grupo antigo foi suspenso: entre no novo', 'Todos os compradores e sócios (sem Método Perfeito)', '', ('ok', 'saiu 21:24 · 136 aceitos'), 'ativ')))
item('API', '17/12', '21:24', 'O grupo antigo foi suspenso: entre no novo', 'Todos os compradores e sócios (sem Método Perfeito)', ('ok', 'saiu 21:24 · 136 aceitos'), cls='ativ')
if DADOS:
    print(json.dumps({'agora': dt.datetime.now().strftime('%d/%m %H:%M'), 'dias': [[d, n, s] for d, n, s in DIAS], 'itens': sorted(ITENS, key=lambda i: i['ts']),
                      'email': 'O ActiveCampaign está no limite de envios do mês (volta em janeiro). Toda a comunicação do evento vai por API e grupo.'}, ensure_ascii=False)); sys.exit()
for d, _, _ in DIAS:
    cols[d]['EMAIL'].append(('00:00', '<article class="c vazio"><h4>Sem e-mail neste evento</h4><p class="q">O ActiveCampaign está no limite de envios do mês (volta em janeiro). Toda a comunicação vai por API e grupo.</p></article>'))

agora = dt.datetime.now().strftime('%d/%m às %H:%M')
abas = ''.join(f'<button data-d="{d}">{n}<small>{s}</small></button>' for d, n, s in DIAS)
secs = ''
for d, n, s in DIAS:
    c = cols[d]
    def col(k, nome, cor):
        itens = ''.join(x for _, x in sorted(c[k], key=lambda y: y[0]))
        return f'<div class="col"><h3 style="--k:{cor}">{nome}<span>{len([1 for x in c[k] if "vazio" not in x[1]])}</span></h3>{itens}</div>'
    secs += f'<section class="dia" data-id="d{d[:2]}" hidden><div class="res"></div><div class="grid">{col("API", "API (WhatsApp individual)", "#3ccf8e")}{col("GRUPO", "Grupo (SendFlow)", "#ff7a1a")}{col("EMAIL", "E-mail", "#8a94a6")}</div></section>'

doc = open(B + '/fonte/painel_evento.html').read().replace('%%ABAS%%', abas).replace('%%SECS%%', secs).replace('%%AGORA%%', agora)
open(os.path.join(O, 'index.html'), 'w').write(doc); print('ok', {d: {k: len(v) for k, v in c.items()} for d, c in cols.items()})
