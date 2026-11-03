"""Quem entrou no grupo depois de qual disparo de recuperação do PB (botão do grupo). Atribui ao último disparo que a pessoa recebeu antes de entrar, até 48 h depois dele.
Fontes (só leitura): abas Ingressos Whatsapp e Leads da planilha de leads, listas de envio salvas em ~/Downloads. Saída fora do git.
Uso: python3 -I cruza-entradas-disparos.py <pasta de saída>"""
import collections, csv, datetime as dt, json, os, re, subprocess, sys
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
PONTE = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../../../../automacao/planilha-local/planilha.py'))
LEADS = '1UZQgSd1rd--uaaE_kyqvCoysKi5nAqfJOIpAq2uNRK0'
BR = dt.timezone(dt.timedelta(hours=-3)); DL = os.path.expanduser('~/Downloads/'); AP = DL + 'APAGAR-pb/arquivos-locais/'
def norm(t):
    t = re.sub(r'\D', '', str(t or '')).lstrip('0')
    if len(t) in (10, 11): t = '55' + t
    if len(t) == 12 and t.startswith('55') and t[4] in '6789': t = t[:4] + '9' + t[4:]
    return t if len(t) == 13 and t.startswith('55') and t[4] == '9' else None
def ler(rng):
    return json.loads(subprocess.run(['python3', '-I', PONTE, 'ler', LEADS, rng], capture_output=True, text=True, timeout=290).stdout)['r']
def csvl(p): return {norm(x['telefone']) for x in csv.DictReader(open(p, encoding='utf-8'))} - {None}
def jsl(p): return {norm(k) for k in json.load(open(p))} - {None}
def T(s): return dt.datetime.strptime(s, '%Y-%m-%d %H:%M').replace(tzinfo=BR)
D = [('26/10 12h13 · agenda das lives', T('2026-10-26 12:13'), {'VIP': csvl(AP + 'pb-aquecimento-2026-10-26/infobip_fora-mql.csv'), 'GERAL': csvl(AP + 'pb-aquecimento-2026-10-26/infobip_fora-geral.csv')}, 'exata'),
     ('27/10 18h10 · 5 especialistas', T('2026-10-27 18:10'), {'VIP': csvl(AP + 'pb-recuperacao-2026-10-27/infobip_fora-vip.csv'), 'GERAL': csvl(AP + 'pb-recuperacao-2026-10-27/infobip_fora-geral.csv')}, 'aproximada (lista das 11h25)'),
     ('28/10 15h55 · Live 2 é hoje', T('2026-10-28 15:55'), {'VIP': csvl(DL + 'pb-aquecimento-2026-10-28/infobip_fora-mql.csv'), 'GERAL': csvl(DL + 'pb-aquecimento-2026-10-28/infobip_fora-geral.csv')}, 'exata'),
     ('28/10 18h51 · Live 2 falta 1 hora', T('2026-10-28 18:51'), {'VIP': csvl(DL + 'pb-aquecimento-2026-10-28-1h/infobip_fora-mql.csv'), 'GERAL': csvl(DL + 'pb-aquecimento-2026-10-28-1h/infobip_fora-geral.csv')}, 'exata'),
     ('03/11 18h41 · Faltam 6 dias', T('2026-11-03 18:41'), {'VIP': jsl(DL + 'pb-rec-f6-2026-11-03/lista_vip.json'), 'GERAL': jsl(DL + 'pb-rec-f6-2026-11-03/lista_geral.json')}, 'exata')]
JAN = dt.timedelta(hours=48)
ev = collections.defaultdict(list); sai = collections.defaultdict(list); ultimo = ''
for a in range(2, 24000, 4000):
    try: linhas = ler(f'Ingressos Whatsapp!A{a}:K{a + 3999}')
    except Exception: break
    for x in linhas:
        if not any(x) or not x[0]: continue
        t = norm(x[6])
        try: w = dt.datetime.fromisoformat(x[0].replace('Z', '+00:00'))
        except ValueError: continue
        if not t: continue
        ultimo = max(ultimo, x[0])
        (ev if x[7].endswith('added') else sai)[t].append((w, x[4]))
H = ler('Leads!A1:AT1')[0]; idx = {n: i for i, n in reversed(list(enumerate(H)))}
pes = {}
for a in range(2, 24000, 5000):
    try: linhas = ler(f'Leads!A{a}:AT{a + 4999}')
    except Exception: break
    for x in linhas:
        if not any(x): continue
        g = lambda n: x[idx[n]] if idx[n] < len(x) else ''
        t = norm(g('Telefone normalizado') or g('Telefone'))
        if t: pes.setdefault(t, {'nome': g('Nome').strip(), 'email': g('Email').strip().lower(), 'mql': g('MQL'), 'faixa': g('Faixa de patrimonio'), 'pagina': g('Página origem')})
linhas, res = [], {d[0]: collections.Counter() for d in D}
for t in {t for d in D for s in d[2].values() for t in s}:
    recebeu = [(d, p) for d in D for p, s in d[2].items() if t in s]
    atrib = None
    for w, grupo in sorted(ev.get(t, []), key=lambda z: z[0]):
        ant = [(d, p) for d, p in recebeu if d[1] < w <= d[1] + JAN]
        if ant: atrib = (w, grupo, *max(ant, key=lambda z: z[0][1])); break
    if not atrib: continue
    w, grupo, d, p = atrib
    res[d[0]][p] += 1; res[d[0]][p + '2h'] += w <= d[1] + dt.timedelta(hours=2)
    i = pes.get(t, {})
    saiu = [s for s, _ in sai.get(t, []) if s > w]
    linhas.append({'nome': i.get('nome', ''), 'telefone': t, 'email': i.get('email', ''), 'publico_do_disparo': p, 'disparo': d[0], 'entrou_em': w.astimezone(BR).strftime('%d/%m/%Y %H:%M'),
                   'horas_depois': round((w - d[1]).total_seconds() / 3600, 1), 'grupo': grupo, 'disparos_recebidos': len({x[0][0] for x in recebeu if x[0][1] < w}), 'saiu_depois': 'sim' if saiu else '', 'mql': i.get('mql', ''), 'faixa': i.get('faixa', ''), 'pagina': i.get('pagina', '')})
linhas.sort(key=lambda r: (r['disparo'][3:5] + r['disparo'][:2], r['entrou_em']))
with open(f'{OUT}/pb-entradas-por-disparo.csv', 'w', newline='', encoding='utf-8-sig') as f:
    w = csv.DictWriter(f, fieldnames=list(linhas[0])); w.writeheader(); w.writerows(linhas)
resumo = []
for d in D:
    r = res[d[0]]; n = {p: len(s) for p, s in d[2].items()}; tot = sum(n.values()); e = r['VIP'] + r['GERAL']
    resumo.append({'disparo': d[0], 'lista': d[3], 'lista_vip': n['VIP'], 'lista_geral': n['GERAL'], 'entrou_vip': r['VIP'], 'entrou_geral': r['GERAL'], 'entrou_2h': r['VIP2h'] + r['GERAL2h'], 'total': e, 'custo': round(tot * .07, 2), 'custo_por_entrada': round(tot * .07 / e, 2) if e else None})
json.dump(resumo, open(f'{OUT}/resumo.json', 'w'), ensure_ascii=False, indent=1)
print('último evento', ultimo, '| linhas', len(linhas), '| sem nome', sum(1 for l in linhas if not l['nome']), '| saíram depois', sum(1 for l in linhas if l['saiu_depois']))
for r in resumo: print(r)
