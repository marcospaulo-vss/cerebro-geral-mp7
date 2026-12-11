"""Lógica do Arthur (04/12) para o convite dos MQLs da calculadora. Saída: listas fora do git, e só contagens na tela."""
import json, os, re, collections
W = os.path.expanduser('~/.local/share/sem07-mql')
rows = json.load(open(f'{W}/mqls.json'))['r']; H = rows[0]; I = {h: i for i, h in enumerate(H)}
def c(r, k): return (r[I[k]] if I[k] < len(r) else '').strip()
A = {'De R$ 2 milhões a R$ 5 milhões', 'De R$ 3 milhões a R$ 10 milhões', 'De R$ 3 milhões a R$ 5 milhões', 'R$ 3 mi a 10 mi'}
B = {'De R$ 1 milhão a R$ 3 milhões', 'De R$ 1 milhão a R$ 5 milhões', 'Entre 1 milhão e 10 milhões', 'Entre R$ 1 milhão e R$ 10 milhões', 'Mais de R$ 5 milhões', 'Acima de R$ 5 milhões', 'R$ 1 mi a 3 mi'}
def grupo(p):
    if p in A: return 'A'
    if p in B: return 'B'
    if re.fullmatch(r'[\d.]+,\d{2}', p):
        v = float(p.replace('.', '').replace(',', '.'))
        if 2_000_000 <= v <= 10_000_000: return 'A'
    return None
EL = {'Seminários antigos (Elaine)': 'Você se inscreveu em um dos meus Seminários', 'Seminário de Abril': 'Em abril, você se inscreveu no meu Seminário',
 'Seminário de Junho': 'Em junho, você se inscreveu no meu Seminário', 'Seminário de Julho': 'Em julho, você se inscreveu no meu Seminário',
 'Seminário de Setembro': 'Em setembro, você se inscreveu no meu Seminário', 'Seminário ATM Julho': 'Em julho, você se inscreveu na nossa live',
 'Seminário ATM Setembro': 'Em setembro, você se inscreveu na nossa live', 'Seminário ATM Outubro (13/10)': 'Em 13 de outubro, você se inscreveu na nossa live',
 'Seminário ATM Outubro (27/10)': 'Em 27 de outubro, você se inscreveu na nossa live'}
MA = {'Seminário de Fevereiro (Márcio)': 'Em fevereiro, você se inscreveu no Seminário do Prof. Marcio, meu sócio', 'Seminários antigos (Márcio)': 'Você se inscreveu em um Seminário do Prof. Marcio, meu sócio',
 'Seminário Márcio 2026': 'Este ano, você se inscreveu no Seminário do Prof. Marcio, meu sócio'}
PB = {'Patrimônio Brasil': 'Você se inscreveu no Patrimônio Brasil'}
def origem(f): return {**EL, **MA, **PB}.get(f, 'Você se inscreveu em um dos nossos Seminários')
def tpl(r):
    if 'Redução de impostos' in c(r, 'objetivo'): return 'imposto'
    f = c(r, 'fonte')
    if f in EL: return 'elaine'
    if f in MA: return 'marcio'
    if f in PB: return 'pb'
    return None
HER3 = {'Sim, filhos ou netos': 'os seus filhos e netos', 'Sim, cônjuge': 'quem divide a vida com você', 'Sim, outros familiares': 'os seus familiares'}
def fn(r):
    n = c(r, 'fn').split()
    if not n: return ''
    w = n[0]
    if len(w) < 2 or re.search(r'[\d@]', w): return ''
    return w[0].upper() + w[1:].lower()
def tel(t):
    d = re.sub(r'\D', '', t).lstrip('0')
    if len(d) in (10, 11): d = '55' + d
    if len(d) == 12 and d.startswith('55') and d[4] in '6789': d = d[:4] + '9' + d[4:]
    return d if len(d) == 13 and d.startswith('55') and d[4] == '9' else None
def abertura(f):
    if f == 'Seminários antigos (Elaine)': return 'elaine-antigo', f'{origem(f)}, e eu guardei o seu contato para um momento como este.'
    if f in ('Seminário de Abril', 'Seminário de Junho', 'Seminário de Julho', 'Seminário de Setembro'): return 'elaine-2026', f'{origem(f)}, e volto a falar com você por um ponto que ficou pendente.'
    if f in EL: return 'elaine-live', f'{origem(f)}, e volto a falar com você por um ponto que ficou pendente.'
    if f in MA: return 'marcio', f'Sou advogada há cerca de 20 anos e sócia do escritório Carvalho de Sá & Montenegro. {origem(f)}, e por isso escrevo para você.'
    if f in PB: return 'pb', f'Sou advogada no Rio, vice-presidente da Comissão de Estruturação de Ativos e Negócios da OAB Barra. {origem(f)}, e por isso escrevo para você.'
    return 'padrao', 'Você se inscreveu em um dos nossos Seminários, e por isso escrevo para você.'
IMO = {'1 a 3': 'Você nos contou que tem de 1 a 3 imóveis. Cada um entra na conta, e é aí que muita família se surpreende.',
 '4 ou mais': 'Você nos contou que tem 4 imóveis ou mais. Uma frase que eu repito muito: imóvel não paga imposto, quem paga é dinheiro. Quando o patrimônio está em imóveis, a família precisa ter dinheiro na mão para passar por esse momento.',
 'Moradia e Alugado(s)': 'Você nos contou que tem o imóvel onde mora e imóvel alugado. Os dois entram na conta.',
 'Apenas de Moradia': 'Você nos contou que tem o imóvel onde mora. Ele também entra na conta.'}
for k in ('Nenhum', 'Não', 'Não possuo'): IMO[k] = 'Você nos contou que não tem imóveis no seu nome. Mesmo assim, investimentos, empresa e veículos também passam para a família, e também entram na conta.'
IMO_P = 'Imóveis, investimentos, empresa e veículos: tudo o que você construiu entra na conta do que passa para a família.'
HER = {'Sim, filhos ou netos': 'Sei que você pensa nos seus filhos e netos. Em 20 anos de advocacia, o que eu mais vejo não é medo do imposto. É medo de os filhos pararem de se falar.',
 'Sim': 'Sei que você tem herdeiros. Então essa conta não é só sua: é de quem vai receber o que você construiu.',
 'Sim, cônjuge': 'Sei que você pensa em quem divide a vida com você. Cuidar dessa pessoa começa por saber quanto custa, hoje, essa passagem.',
 'Sim, outros familiares': 'Sei que você pensa nos seus familiares. Saber quanto custa essa passagem é o primeiro cuidado com eles.',
 'Sim, outra pessoa ou instituição': 'Sei que você pensa em deixar o que construiu para outra pessoa ou para uma instituição. Esse caminho também tem custo, e vale conhecer antes.',
 'Ainda não definiu para quem deixar': 'Sei que você ainda não definiu para quem deixar o seu patrimônio. Tudo bem: muita família está nesse ponto, e a conta ajuda a começar a conversa.',
 'Não': 'Mesmo sem herdeiros definidos, o que você construiu vai passar para alguém. Vale saber, com tempo, quanto custa essa passagem.'}
HER_P = 'Quem vai receber o que você construiu merece que essa conta seja feita com tempo.'
def objetivo(o):
    if 'Redução de impostos' in o: return 'Você me falou da preocupação com o aumento de impostos. A Calculadora mostra, em faixa, quanto custa hoje: o imposto sobre a herança, os honorários e as custas do inventário.'
    if o in ('Proteção para herdeiros', 'Proteção dos bens, Proteção para herdeiros', 'Proteção dos bens, Proteção para herdeiros, Manutenção do controle empresarial'):
        return 'Pelas suas respostas, você quer proteger quem vem depois. Proteger é uma decisão que se toma em vida, e ela começa por saber o tamanho da conta.'
    if o == 'Proteção dos bens': return 'Pelas suas respostas, você quer proteger o que construiu. O primeiro passo é saber quanto custaria, hoje, passar tudo para a família.'
    if o == 'Manutenção do controle empresarial': return 'Pelas suas respostas, você quer continuar no comando do que construiu. Dá para decidir em vida sem abrir mão disso, e a conta mostra por que vale começar agora.'
    return 'Seja qual for o seu objetivo, o primeiro passo é o mesmo: saber o tamanho da conta antes que a família precise fazer.'
def assunto(r, n):
    o, h = c(r, 'objetivo'), c(r, 'herdeiros')
    if 'Redução de impostos' in o: k, s = 'imposto', 'o imposto sobre a herança e o custo do inventário'
    elif h == 'Sim, filhos ou netos': k, s = 'filhos', 'quanto custa hoje passar o patrimônio aos seus filhos?'
    elif h == 'Ainda não definiu para quem deixar': k, s = 'indefinido', 'uma conta antes de decidir para quem deixar'
    else: k, s = 'padrao', 'quanto custa hoje passar o seu patrimônio para a família?'
    return k, (f'{n}, {s}' if n else s[0].upper() + s[1:])
EU = 'https://guardioesdolegado.com.br/reforma/?utm_source=email&utm_medium=mensageria&utm_campaign=mql-reforma-2a10&utm_content=email-'
AU = 'https://guardioesdolegado.com.br/reforma/?utm_source=api&utm_medium=mensageria&utm_campaign=mql-reforma-2a10&utm_content=api-'
lote = [(r, grupo(c(r, 'patrimonio'))) for r in rows[1:] if r and grupo(c(r, 'patrimonio'))]
cnt = collections.Counter(g for _, g in lote); print('lote', len(lote), dict(cnt))
api, email, vt, ve = [], [], set(), set(); semtel = sememail = semnome = 0
ct, cs, ca = collections.Counter(), collections.Counter(), collections.Counter()
for r, g in lote:
    n = fn(r); semnome += not n; t = tpl(r); ct[t] += 1
    o = c(r, 'fonte'); h3 = HER3.get(c(r, 'herdeiros'), 'a sua família')
    p = tel(c(r, 'phone'))
    if p and p not in vt: vt.add(p); api.append({'to': p, 'tpl': t, 'v1': n or 'tudo bem', 'v2': origem(o), 'v3': h3, 'grupo': g, 'email': c(r, 'email').lower(), 'nome': c(r, 'fn')})
    elif not p: semtel += 1
    e = c(r, 'email').lower()
    if re.fullmatch(r'[A-Za-z0-9._%+\-]+@[A-Za-z0-9\-]+(\.[A-Za-z0-9\-]+)*\.[A-Za-z]{2,}', e) and e not in ve:
        ve.add(e); ka, ab = abertura(o); ks, sj = assunto(r, n); cs[ks] += 1; ca[ka] += 1
        net = 'E quando há netos, a decisão que você toma hoje chega a duas gerações.' if c(r, 'netos') == 'Sim' else ''
        email.append({'email': e, 'first': n, 'assunto': sj, 'saudacao': f'Olá, {n}. Aqui é a Dra. Elaine Montenegro.' if n else 'Olá. Aqui é a Dra. Elaine Montenegro.',
            'abertura': ab, 'imoveis': IMO.get(c(r, 'imoveis'), IMO_P), 'herdeiros': HER.get(c(r, 'herdeiros'), HER_P), 'netos': net,
            'objetivo': objetivo(c(r, 'objetivo')), 'link': EU + ka, 'regra': ka, 'grupo': g, 'phone': p or ''})
    elif not re.fullmatch(r'[^@\s]+@[^@\s]+\.[^@\s]+', e): sememail += 1
for d in api: d['url_sufixo'] = d['tpl']
json.dump(api, open(f'{W}/api.json', 'w'), ensure_ascii=False); json.dump(email, open(f'{W}/email.json', 'w'), ensure_ascii=False)
print('templates (lote)', dict(ct)); print('assuntos', dict(cs)); print('aberturas', dict(ca))
print('API com telefone válido', len(api), '| sem telefone', semtel, '| e-mail válido', len(email), '| sem e-mail', sememail, '| sem nome', semnome)
print('os dois', len({d['email'] for d in api} & ve))
