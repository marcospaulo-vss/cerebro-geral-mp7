"""Gera as 3 planilhas do modelo (CENTRAL, MENSAGERIA, LEADS 360) com dados FICTÍCIOS.
Uso: python gerar_modelo.py <pasta_saida> [valores.json]
Sem valores.json grava formulas.json; o calcular.js (HyperFormula) devolve valores.json,
e a segunda passada grava os resultados junto das fórmulas. Nunca usar dado real aqui."""
import sys, os, json, random, datetime as dt
import xlsxwriter
from xlsxwriter.utility import xl_col_to_name as L, xl_rowcol_to_cell as RC

out = sys.argv[1]; os.makedirs(out, exist_ok=True)
VAL = json.load(open(sys.argv[2])) if len(sys.argv) > 2 else {}
DUMP = {}
random.seed(7)
TAG = 'modelo-2026-12'
AGORA = dt.datetime(2026, 12, 8, 15, 0)
D = lambda d, h=0, m=0: dt.datetime(2026, 12, d, h, m)
def serial(x): return (x - dt.datetime(1899, 12, 30)).total_seconds() / 86400

STATUS = ['PENDENTE','REVISÃO','AJUSTE','APROVADO','PROGRAMADO','AGENDADO','TESTE OK','ENVIADO','NÃO ENVIADO','CANCELADO']
CORES = {'ENVIADO':'#B7E1CD','AGENDADO':'#CFE2F3','TESTE OK':'#D9EAD3','PROGRAMADO':'#DDEBF7','NÃO ENVIADO':'#F4B6B6','CANCELADO':'#D9D9D9','AJUSTE':'#FFE0B2','REVISÃO':'#FFF2CC'}
CANAIS = ['API','E-MAIL','GRUPO','LIGAÇÃO','SMS','APP']
SIGLA = {'API':'api','E-MAIL':'email','GRUPO':'grupo','LIGAÇÃO':'lig','SMS':'sms','APP':'app'}

class Livro:
    def __init__(s, nome):
        s.nome = nome; s.wb = xlsxwriter.Workbook(os.path.join(out, nome + '.xlsx')); s.abas = {}; s.fs = {}
    def f(s, **k):
        k = {'font_name':'Arial','font_size':10,'valign':'vcenter', **k}
        c = json.dumps(k, sort_keys=True)
        if c not in s.fs: s.fs[c] = s.wb.add_format(k)
        return s.fs[c]
    def aba(s, n, titulo, sub, larg, cor='#1F3864', congela=None):
        w = s.wb.add_worksheet(n); w.hide_gridlines(2); w.set_tab_color(cor); w.set_zoom(90)
        w.set_row(0, 28); w.write(0, 0, titulo, s.f(bold=True, font_size=15, font_color=cor))
        w.write(1, 0, sub, s.f(italic=True, font_color='#666666'))
        for i, x in enumerate(larg): w.set_column(i, i, x)
        if congela: w.freeze_panes(*congela)
        s.abas[n] = w; DUMP.setdefault(s.nome, {}).setdefault(n, {})
        s.put(n, 0, 0, titulo, font_size=15, bold=True, font_color=cor); s.put(n, 1, 0, sub, italic=True, font_color='#666666')
        return w
    def put(s, aba, r, c, v, **k):
        w = s.abas[aba]; a = RC(r, c); fmt = s.f(**k); d = DUMP[s.nome][aba]
        if isinstance(v, dt.datetime): v = serial(v)
        if isinstance(v, str) and v.startswith('='):
            d[a] = v; w.write_formula(r, c, v, fmt, VAL.get(s.nome, {}).get(aba, {}).get(a, 0) or (' ' if VAL.get(s.nome, {}).get(aba, {}).get(a) == '' else 0))  # espaço só na prévia do Mac; a fórmula recalcula ao abrir
        elif v is None or v == '': w.write_blank(r, c, None, fmt)
        else: d[a] = v; (w.write_number if isinstance(v, (int, float)) else w.write_string)(r, c, v, fmt)
    def cab(s, aba, r, nomes, grupos=None, cor='#1F3864'):
        s.abas[aba].set_row(r, 32)
        for i, n in enumerate(nomes):
            g = grupos[i] if grupos else cor
            s.put(aba, r, i, n, bold=True, font_color='white', bg_color=g, border=1, border_color='#FFFFFF', text_wrap=True, align='center')
    def status(s, aba, rng):
        for k, c in CORES.items():
            s.abas[aba].conditional_format(rng, {'type':'cell','criteria':'==','value':f'"{k}"','format':s.wb.add_format({'bg_color':c})})
    def vermelho(s, aba, rng, textos, cor='#F4B6B6'):
        for t in textos:
            s.abas[aba].conditional_format(rng, {'type':'text','criteria':'begins with','value':t,'format':s.wb.add_format({'bg_color':cor,'bold':True})})
B = dict(border=1, border_color='#E3E3E3')
ROBO, HUM, CALC = '#38761D', '#1F3864', '#7F7F7F'   # verde robô, azul equipe, cinza conta

# ---------- dados fictícios ----------
nomes = ['Pessoa Fictícia %02d' % i for i in range(1, 41)]
disp = [ # canal, etapa, data, hora, peça, público, status, motivo, tipo, teste
 ('API','Onboarding',D(1),'10:00','Confirmação de inscrição','Todos','ENVIADO','','UTILIDADE','OK'),
 ('E-MAIL','Onboarding',D(1),'10:05','Confirmação de inscrição','Todos','ENVIADO','','',''),
 ('GRUPO','Aquecimento',D(3),'09:00','Boas-vindas','Grupo','ENVIADO','','','OK'),
 ('API','Recuperação',D(4),'11:00','Entre no grupo','Fora do grupo','ENVIADO','','UTILIDADE','OK'),
 ('E-MAIL','Aquecimento',D(5),'08:00','O que vai acontecer','Todos','ENVIADO','','',''),
 ('API','Live 1',D(7),'12:00','É hoje','Todos','ENVIADO','','UTILIDADE','OK'),
 ('GRUPO','Live 1',D(7),'12:10','É hoje','Grupo','ENVIADO','','','OK'),
 ('API','Live 1',D(7),'18:30','Falta 1 hora','Todos','NÃO ENVIADO','Template virou Marketing','MARKETING','OK'),
 ('API','Live 2',D(8),'12:00','É hoje','Todos','ENVIADO','','UTILIDADE','OK'),
 ('GRUPO','Live 2',D(8),'12:10','É hoje','Grupo','AGENDADO','','','OK'),
 ('E-MAIL','Live 2',D(8),'17:00','Começa às 19h30','Todos','AGENDADO','','','OK'),
 ('API','Live 2',D(8),'18:30','Falta 1 hora','Todos','AGENDADO','','UTILIDADE',''),
 ('API','Live 2',D(8),'19:35','Ao vivo','Todos','APROVADO','','UTILIDADE',''),
 ('LIGAÇÃO','Live 2',D(8),'16:00','Convite por voz','Fora do grupo','PROGRAMADO','','',''),
 ('API','Live 3',D(9),'12:00','É hoje','Todos','REVISÃO','','UTILIDADE',''),
 ('SMS','Live 3',D(9),'18:00','Lembrete','Sem WhatsApp','PENDENTE','','',''),
]
n = {}; linhas = []
for x in disp:
    n[x[0]] = n.get(x[0], 0) + 1
    linhas.append((f"{TAG}-{SIGLA[x[0]]}-{n[x[0]]:02d}",) + x)
pessoas = []
for i, nm in enumerate(nomes):
    tel = '5511900000%03d' % (i + 1); semzap = i in (6, 19, 33)
    if i == 11: tel = ''
    gr = 'DENTRO' if i % 5 in (0, 1, 2) else ('SAIU' if i % 10 == 3 else 'FORA')
    pessoas.append(dict(k=tel or f'pessoa{i+1:02d}@exemplo.com', nome=nm, tel=tel, email=f'pessoa{i+1:02d}@exemplo.com',
        ent=D(1 + i % 3, 9 + i % 9, (7 * i) % 60), ori=['Meta Ads','Google','Orgânico','Base'][i % 4], pub=['MQL','GERAL'][i % 2],
        gr=gr, qual='' if gr == 'FORA' else ['VIP','GERAL'][i % 2], gent=D(3, 10, i) if gr != 'FORA' else '', gsai=D(5, 14, i) if gr == 'SAIU' else '',
        semzap=semzap, sair=i in (14,), desc=i in (22,), lig=''))
env = [l for l in linhas if l[7] == 'ENVIADO' and l[1] in ('API','E-MAIL')]
mat = {}
for p in pessoas:
    for l in env:
        c, can, pub = l[0], l[1], l[6]
        if pub == 'Fora do grupo' and p['gr'] == 'DENTRO': v = ''
        elif can == 'API' and not p['tel']: v = ''
        elif can == 'API' and p['semzap']: v = 'F'
        elif p['nome'].endswith('40'): v = ''
        else: v = random.choices('ERLC' if can == 'API' else 'RRLC', [1, 3, 5, 2])[0]
        mat[p['k'], c] = v
def conta(c, ls): return sum(1 for p in pessoas if mat[p['k'], c] in list(ls))

# ================= MENSAGERIA =================
m = Livro('2 - MENSAGERIA (modelo)')
m.aba('LEIA-ME','Como usar esta planilha','MODELO com dados fictícios. Nenhuma pessoa ou disparo é real.', [26, 100], '#C55A11')
for i, (a, b) in enumerate([('1 linha','É um disparo. Tudo é escrito só na aba DISPAROS; as abas API, E-MAIL, GRUPO e LIGAÇÃO mostram o que está lá.'),
 ('Azul','A equipe preenche.'),('Verde','O robô preenche (status, horário real, enviados, entregues, custo).'),('Cinza','Conta automática, não mexer.'),
 ('CÓDIGO','Nome único da peça: evento-canal-número. Nunca muda, mesmo se a linha trocar de lugar. O mesmo código vai na Infobip, no ActiveCampaign, no SendFlow e no link.'),
 ('ALERTA','Avisa sozinho: atrasado, sem motivo, sem horário real, sem teste ou código repetido.'),
 ('AGORA','Na aba CONFIG a data está fixa para a demonstração. Na planilha de verdade vira =AGORA().'),
 ('Linha nova','Copie o PRÓXIMO CÓDIGO da aba CONFIG e preencha as colunas azuis na primeira linha vazia de DISPAROS.')]):
    m.put('LEIA-ME', 3 + i, 0, a, bold=True, **B); m.put('LEIA-ME', 3 + i, 1, b, text_wrap=True, **B)
cols = [('CÓDIGO',24,HUM),('CANAL',11,HUM),('ETAPA',14,HUM),('DATA',11,HUM),('HORÁRIO',10,HUM),('PEÇA / CAMPANHA',26,HUM),('PÚBLICO / LISTA',17,HUM),('LINK',16,HUM),('COPY',12,HUM),('ARTE',12,HUM),('TEMPLATE / NÚMERO',20,HUM),('TIPO',12,HUM),('TESTE',8,HUM),
 ('STATUS',15,ROBO),('MOTIVO',24,ROBO),('HORÁRIO REAL',16,ROBO),('ENVIADOS',11,ROBO),('ENTREGUES',11,ROBO),('ABERTOS',10,ROBO),('CLIQUES',10,ROBO),('FALHAS',9,ROBO),('CUSTO (R$)',11,ROBO),
 ('% ENTREGA',10,CALC),('% ABERTURA',11,CALC),('% CLIQUE',10,CALC),('% FALHAS',10,CALC),('CUSTO POR ENTREGUE',12,CALC),('ALERTA',24,CALC),('OBSERVAÇÃO',26,HUM),('ORDEM (robô)',13,CALC),('MOMENTO (robô)',13,CALC)]
H = {c[0]: i for i, c in enumerate(cols)}; X = lambda nome: L(H[nome])
w = m.aba('DISPAROS',f'DISPAROS · {TAG}','Azul = equipe preenche · Verde = robô · Cinza = conta automática', [c[1] for c in cols], HUM, (4, 2))
m.cab('DISPAROS', 3, [c[0] for c in cols], [c[2] for c in cols])
P, U = 5, 104
for i in range(U - P + 1):
    r = P - 1 + i; e = r + 1; l = linhas[i] if i < len(linhas) else None
    v = {}
    if l:
        c, can, et, dat, hr, pe, pub, st, mo, ti, te = l
        h, mi = map(int, hr.split(':'))
        v = {'CÓDIGO':c,'CANAL':can,'ETAPA':et,'DATA':dat,'HORÁRIO':(h * 60 + mi) / 1440,'PEÇA / CAMPANHA':pe,'PÚBLICO / LISTA':pub,'LINK':'link próprio','COPY':'doc no Drive','ARTE':'' if can in ('LIGAÇÃO','SMS') else 'arte no Drive','TEMPLATE / NÚMERO':c.replace('-', '_') if can == 'API' else '','TIPO':ti,'TESTE':te,'STATUS':st,'MOTIVO':mo}
        if st == 'ENVIADO':
            v['HORÁRIO REAL'] = dat + dt.timedelta(hours=h, minutes=mi + 1)
            if can == 'GRUPO': v.update({'ENVIADOS':2,'ENTREGUES':2})
            else:
                en, ent = conta(c, 'ERLCF'), conta(c, 'RLC')
                v.update({'ENVIADOS':en,'ENTREGUES':ent,'ABERTOS':conta(c, 'LC'),'CLIQUES':conta(c, 'C'),'FALHAS':conta(c, 'F')})
                if can == 'API': v['CUSTO (R$)'] = f'={X("ENTREGUES")}{e}*CONFIG!$B$7'
    R = lambda a: f'${X(a)}{e}'
    A_ = lambda a, fim=U: f'${X(a)}${P}:${X(a)}{"$" if fim == U else ""}{fim}'
    pct = lambda a, b: f'=IF(SUM({R(b)})=0,"",SUM({R(a)})/{R(b)})'
    v.update({'% ENTREGA':pct('ENTREGUES','ENVIADOS'),'% ABERTURA':pct('ABERTOS','ENTREGUES'),'% CLIQUE':pct('CLIQUES','ENTREGUES'),'% FALHAS':pct('FALHAS','ENVIADOS'),
     'CUSTO POR ENTREGUE':f'=IF(OR(SUM({R("ENTREGUES")})=0,SUM({R("CUSTO (R$)")})=0),"",{R("CUSTO (R$)")}/{R("ENTREGUES")})',
     'ALERTA':f'=IF({R("CÓDIGO")}="","",IF(COUNTIF(${X("CÓDIGO")}${P}:${X("CÓDIGO")}${U},{R("CÓDIGO")})>1,"CÓDIGO REPETIDO",IF(AND({R("STATUS")}="NÃO ENVIADO",{R("MOTIVO")}=""),"FALTA O MOTIVO",IF(AND({R("STATUS")}="ENVIADO",SUM({R("HORÁRIO REAL")})=0),"FALTA HORÁRIO REAL",IF(AND({R("STATUS")}<>"ENVIADO",{R("STATUS")}<>"NÃO ENVIADO",{R("STATUS")}<>"CANCELADO",{R("DATA")}+{R("HORÁRIO")}<CONFIG!$B$5),"ATRASADO",IF(AND({R("STATUS")}="AGENDADO",{R("TESTE")}<>"OK"),"AGENDADO SEM TESTE",""))))))',
     'ORDEM (robô)':f'=IF({R("CANAL")}="","",{R("CANAL")}&"-"&(COUNTIFS({A_("CANAL")},{R("CANAL")},{A_("MOMENTO (robô)")},"<"&{R("MOMENTO (robô)")})+COUNTIFS({A_("CANAL",e)},{R("CANAL")},{A_("MOMENTO (robô)",e)},{R("MOMENTO (robô)")})))',
     'MOMENTO (robô)':f'=IF({R("CANAL")}="","",ROUND(({R("DATA")}+{R("HORÁRIO")})*1440,0))'})
    for nm, j in H.items():
        k = dict(B)
        if nm == 'DATA': k['num_format'] = 'dd/mm'
        elif nm == 'HORÁRIO': k['num_format'] = 'hh:mm'
        elif nm == 'HORÁRIO REAL': k['num_format'] = 'dd/mm hh:mm'
        elif nm.startswith('%'): k['num_format'] = '0.0%'
        elif 'CUSTO' in nm: k['num_format'] = '#,##0.00'
        if nm == 'CÓDIGO': k['bold'] = True
        if nm in ('ORDEM (robô)','MOMENTO (robô)'): k['font_color'] = '#AAAAAA'
        m.put('DISPAROS', r, j, v.get(nm, ''), **k)
rg = lambda a: f'{X(a)}{P}:{X(a)}{U}'
w.data_validation(rg('CANAL'), {'validate':'list','source':'=CONFIG!$D$5:$D$10'})
w.data_validation(rg('STATUS'), {'validate':'list','source':'=CONFIG!$H$5:$H$14'})
w.autofilter(3, 0, U - 1, len(cols) - 1)
m.status('DISPAROS', rg('STATUS')); m.vermelho('DISPAROS', rg('ALERTA'), ['ATRASADO','FALTA','CÓDIGO','AGENDADO SEM'])
vis = ['CÓDIGO','ETAPA','DATA','HORÁRIO','PEÇA / CAMPANHA','PÚBLICO / LISTA','TESTE','STATUS','MOTIVO','HORÁRIO REAL','ENVIADOS','ENTREGUES','% ENTREGA','ABERTOS','% ABERTURA','CLIQUES','% CLIQUE','FALHAS','CUSTO (R$)','ALERTA']
for can in ['API','E-MAIL','GRUPO','LIGAÇÃO']:
    m.aba(can, f'{can} · só leitura', 'Vem sozinho da aba DISPAROS. Para mudar algo, mude lá.', [dict((c[0], c[1]) for c in cols)[x] for x in vis], ROBO, (4, 1))
    m.cab(can, 3, vis, cor=ROBO)
    for i in range(40):
        for j, nm in enumerate(vis):
            k = dict(B)
            if nm == 'DATA': k['num_format'] = 'dd/mm'
            elif nm == 'HORÁRIO': k['num_format'] = 'hh:mm'
            elif nm == 'HORÁRIO REAL': k['num_format'] = 'dd/mm hh:mm'
            elif nm.startswith('%'): k['num_format'] = '0.0%'
            elif 'CUSTO' in nm: k['num_format'] = '#,##0.00'
            ix = f'INDEX(DISPAROS!${X(nm)}${P}:${X(nm)}${U},MATCH("{can}-{i+1}",DISPAROS!${X("ORDEM (robô)")}${P}:${X("ORDEM (robô)")}${U},0))'
            m.put(can, 4 + i, j, f'=IFERROR(IF({ix}="","",{ix}),"")', **k)
    a = L(vis.index('STATUS')); m.status(can, f'{a}5:{a}44'); a = L(vis.index('ALERTA')); m.vermelho(can, f'{a}5:{a}44', ['ATRASADO','FALTA','CÓDIGO','AGENDADO SEM'])
m.aba('PAINEL','PAINEL do evento','Tudo por conta automática', [26] + [13] * 9, '#7030A0')
hp = ['CANAL','PEÇAS','ENVIADAS','AGENDADAS','NÃO ENVIADAS','ENVIOS','ENTREGUES','% ENTREGA','CLIQUES','CUSTO (R$)']; m.cab('PAINEL', 3, hp, cor='#7030A0')
Q = lambda a: f'DISPAROS!${X(a)}${P}:${X(a)}${U}'
for i, can in enumerate(CANAIS):
    r = 4 + i; e = r + 1; m.put('PAINEL', r, 0, can, bold=True, **B)
    cs = lambda st: f'=COUNTIFS({Q("CANAL")},$A{e},{Q("STATUS")},"{st}")'
    sm = lambda a: f'=SUMIFS({Q(a)},{Q("CANAL")},$A{e})'
    for j, fx in enumerate([f'=COUNTIF({Q("CANAL")},$A{e})', cs('ENVIADO'), cs('AGENDADO'), cs('NÃO ENVIADO'), sm('ENVIADOS'), sm('ENTREGUES'), f'=IF(F{e}=0,"",G{e}/F{e})', sm('CLIQUES'), sm('CUSTO (R$)')]):
        m.put('PAINEL', r, j + 1, fx, num_format='0.0%' if j == 6 else ('#,##0.00' if j == 8 else '#,##0'), **B)
m.put('PAINEL', 10, 0, 'TOTAL', bold=True, top=2)
for j in range(1, 10):
    c = L(j); m.put('PAINEL', 10, j, '=IF(F11=0,"",G11/F11)' if j == 7 else f'=SUM({c}5:{c}10)' + (f'-{c}7' if j in (5, 6, 8) else ''), bold=True, top=2, num_format='0.0%' if j == 7 else ('#,##0.00' if j == 9 else '#,##0'))
for i, t in enumerate(['ATRASADO','AGENDADO SEM TESTE','FALTA O MOTIVO','FALTA HORÁRIO REAL','CÓDIGO REPETIDO']):
    m.put('PAINEL', 13 + i, 0, t, bold=True, **B); m.put('PAINEL', 13 + i, 1, f'=COUNTIF({Q("ALERTA")},A{14+i})', **B)
m.put('PAINEL', 12, 0, 'ALERTAS', bold=True, font_color='#C00000')
m.put('PAINEL', 19, 0, 'Na linha GRUPO, ENVIOS e ENTREGUES contam grupos. Por isso o TOTAL de envios, entregues e cliques não soma o grupo.', italic=True, font_color='#666666')
m.aba('CONFIG','CONFIG do evento','Menus e parâmetros. Amarelo = preencher em cada evento.', [24, 22, 3, 14, 10, 28, 3, 18], '#7F7F7F')
for c, t in ((0,'PARÂMETRO'),(1,'VALOR'),(3,'CANAIS'),(4,'SIGLA'),(5,'PRÓXIMO CÓDIGO'),(7,'STATUS')): m.put('CONFIG', 3, c, t, bold=True, font_color='white', bg_color='#7F7F7F')
for i, (a, v, f) in enumerate([('AGORA (fixo na demonstração)',AGORA,'dd/mm/yyyy hh:mm'),('TAG DO EVENTO',TAG,'@'),('PREÇO API UTILIDADE (R$)',0.08,'0.00'),('CENTRAL (ID)','preencher','@'),('LEADS 360 (ID)','preencher','@')]):
    m.put('CONFIG', 4 + i, 0, a, **B); m.put('CONFIG', 4 + i, 1, v, num_format=f, bg_color='#FFFF00', align='left', **B)
m.put('CONFIG', 10, 0, 'Preço: medido na Infobip em 11/2026 (R$ 0,08).', italic=True, font_color='#666666')
for i, c in enumerate(CANAIS):
    m.put('CONFIG', 4 + i, 3, c, **B); m.put('CONFIG', 4 + i, 4, SIGLA[c], **B)
    m.put('CONFIG', 4 + i, 5, f'=$B$6&"-"&E{5+i}&"-"&TEXT(COUNTIF({Q("CANAL")},D{5+i})+1,"00")', **B)
for i, t in enumerate(STATUS): m.put('CONFIG', 4 + i, 7, t, **B)
m.status('CONFIG', 'H5:H14')
m.aba('NOTAS','NOTAS','Uma linha por acontecimento, a mais nova em cima', [18, 90, 18], '#BF9000'); m.cab('NOTAS', 3, ['QUANDO','O QUE ACONTECEU','QUEM'], cor='#BF9000')
for j, v in enumerate([D(7, 18, 20),'API "Falta 1 hora" não saiu: template virou Marketing.','robô']): m.put('NOTAS', 4, j, v, **({**B,'num_format':'dd/mm hh:mm'} if j == 0 else B))
m.wb.close()

# ================= LEADS 360 =================
l3 = Livro('3 - LEADS 360 (modelo)')
l3.aba('LEIA-ME','Como ler esta planilha','MODELO com 40 pessoas fictícias. Só o robô escreve aqui. Acesso restrito: tem telefone e e-mail.', [26, 100], '#C55A11')
for i, (a, b) in enumerate([('1 linha','É uma pessoa. Quem se inscreve duas vezes continua em uma linha só.'),('CHAVE','Telefone com 55 + DDD + 9 dígitos; sem telefone, o e-mail.'),
 ('MATRIZ','Pessoa x disparo. E = enviado sem confirmação · R = recebeu · L = leu/abriu · C = clicou · F = falhou · vazio = não foi para ela.'),
 ('LISTAS PRONTAS','Quem falta: fora do grupo, recebeu API e não entrou, não recebeu nada, sem WhatsApp.'),
 ('Não dá para saber','Quem assistiu no YouTube e quem clicou pelo Switchy, por pessoa.'),
 ('Escala','Aqui as contas são fórmulas, para você testar. Com milhares de pessoas o robô grava o resultado pronto, senão a planilha trava.')]):
    l3.put('LEIA-ME', 3 + i, 0, a, bold=True, **B); l3.put('LEIA-ME', 3 + i, 1, b, text_wrap=True, **B)
N0, N1 = 5, 4 + len(pessoas)
mr = ['CHAVE','NOME','API RECEBIDAS','API LIDAS','API CLIQUES','API FALHAS','E-MAIL RECEBIDOS','E-MAIL ABERTOS','E-MAIL CLIQUES']; b0 = len(mr)
c0, c1 = L(b0), L(b0 + len(env) - 1)
lc = [('CHAVE',21,ROBO),('NOME',20,ROBO),('TELEFONE',16,ROBO),('E-MAIL',24,ROBO),('INSCRIÇÃO',14,ROBO),('ORIGEM',11,ROBO),('PÚBLICO',10,ROBO),
 ('GRUPO',10,'#0B5394'),('QUAL GRUPO',11,'#0B5394'),('ENTROU EM',13,'#0B5394'),('SAIU EM',13,'#0B5394'),
 ('API RECEBIDAS',11,'#38761D'),('API LIDAS',9,'#38761D'),('API CLIQUES',9,'#38761D'),('API FALHAS',9,'#38761D'),('PEDIU PARA SAIR',10,'#38761D'),
 ('E-MAIL RECEBIDOS',11,'#B45F06'),('E-MAIL ABERTOS',10,'#B45F06'),('E-MAIL CLIQUES',10,'#B45F06'),('DESCADASTROU',14,'#B45F06'),
 ('LIGAÇÃO',11,'#741B47'),('PODE API',9,CALC),('PODE E-MAIL',9,CALC),('PRÓXIMA AÇÃO',26,CALC),('ALERTA',20,CALC),('L1',5,CALC),('L2',5,CALC),('L3',5,CALC),('L4',5,CALC)]
K = {c[0]: i for i, c in enumerate(lc)}; Y = lambda a: L(K[a])
w = l3.aba('LEADS',f'LEADS 360 · {TAG}','Uma linha por pessoa · cada cor é um canal · cinza = conta automática · L1 a L4 alimentam as LISTAS PRONTAS', [c[1] for c in lc], ROBO, (4, 2))
l3.cab('LEADS', 3, [c[0] for c in lc], [c[2] for c in lc])
for i, p in enumerate(pessoas):
    r = 4 + i; e = r + 1; Z = lambda a: f'${Y(a)}{e}'
    def mz(a): c = L(mr.index(a)); return f'=IFERROR(INDEX(MATRIZ!${c}${N0+1}:${c}${N1+1},MATCH($A{e},MATRIZ!$A${N0+1}:$A${N1+1},0)),0)'
    v = {'CHAVE':p['k'],'NOME':p['nome'],'TELEFONE':p['tel'],'E-MAIL':p['email'],'INSCRIÇÃO':p['ent'],'ORIGEM':p['ori'],'PÚBLICO':p['pub'],'GRUPO':p['gr'],'QUAL GRUPO':p['qual'],'ENTROU EM':p['gent'],'SAIU EM':p['gsai'],
     'PEDIU PARA SAIR':'SIM' if p['sair'] else '','DESCADASTROU':'SIM' if p['desc'] else '','LIGAÇÃO':p['lig'],
     'PODE API':f'=IF(OR({Z("TELEFONE")}="",{Z("PEDIU PARA SAIR")}="SIM",{Z("API FALHAS")}>=2),"NÃO","SIM")',
     'PODE E-MAIL':f'=IF(OR({Z("E-MAIL")}="",{Z("DESCADASTROU")}="SIM"),"NÃO","SIM")',
     'PRÓXIMA AÇÃO':f'=IF(AND({Z("PODE API")}="NÃO",{Z("PODE E-MAIL")}="NÃO"),"Ligação ou SMS",IF({Z("GRUPO")}="DENTRO","Seguir pelo grupo",IF({Z("PODE API")}="SIM","Convite do grupo por API","Convite do grupo por e-mail")))',
     'ALERTA':f'=IF(COUNTIF($A${N0}:$A${N1},$A{e})>1,"CHAVE REPETIDA",IF({Z("TELEFONE")}="","SEM TELEFONE",IF(LEN({Z("TELEFONE")})<>13,"TELEFONE INVÁLIDO","")))'}
    for a in mr[2:]: v[a] = mz(a)
    cond = {'L1':f'{Z("GRUPO")}<>"DENTRO"','L2':f'AND({Z("GRUPO")}="FORA",{Z("API RECEBIDAS")}>0)','L3':f'{Z("API RECEBIDAS")}+{Z("E-MAIL RECEBIDOS")}=0','L4':f'OR({Z("TELEFONE")}="",{Z("API FALHAS")}>=2)'}
    for q, cd in cond.items():
        c = Y(q); v[q] = f'=IF({cd},MAX({c}$4:{c}{e-1})+1,"")'
    for nm, j in K.items():
        k = dict(B)
        if nm in ('INSCRIÇÃO','ENTROU EM','SAIU EM'): k['num_format'] = 'dd/mm hh:mm'
        if nm in ('CHAVE','TELEFONE'): k['num_format'] = '@'
        if nm[0] == 'L' and len(nm) == 2: k['font_color'] = '#AAAAAA'
        l3.put('LEADS', r, j, v.get(nm, ''), **k)
w.autofilter(3, 0, N1 - 1, len(lc) - 1)
for a, t, cor in (('GRUPO','DENTRO','#B7E1CD'),('GRUPO','FORA','#F4B6B6'),('GRUPO','SAIU','#FFE0B2'),('PODE API','NÃO','#F4B6B6'),('PODE E-MAIL','NÃO','#F4B6B6')):
    l3.vermelho('LEADS', f'{Y(a)}{N0}:{Y(a)}{N1}', [t], cor)
l3.vermelho('LEADS', f'{Y("ALERTA")}{N0}:{Y("ALERTA")}{N1}', ['SEM','CHAVE','TELEFONE'])
l3.aba('MATRIZ','MATRIZ · pessoa x disparo','E enviado · R recebeu · L leu ou abriu · C clicou · F falhou · vazio = não foi para ela', [21, 20] + [11] * 7 + [12] * len(env), '#0B5394', (5, 2))
for j in range(b0): l3.put('MATRIZ', 3, j, '', bg_color='#0B5394')
for j, x in enumerate(env): l3.put('MATRIZ', 3, b0 + j, x[1], bold=True, font_color='white', bg_color='#0B5394', align='center')
l3.cab('MATRIZ', 4, mr + [x[0].replace(TAG + '-', '') for x in env], cor='#0B5394')
for i, p in enumerate(pessoas):
    r = 5 + i; e = r + 1; l3.put('MATRIZ', r, 0, p['k'], num_format='@', **B); l3.put('MATRIZ', r, 1, p['nome'], **B)
    ct = lambda can, ls: '=' + '+'.join(f'COUNTIFS(${c0}$4:${c1}$4,"{can}",${c0}{e}:${c1}{e},"{q}")' for q in ls)
    for j, fx in enumerate([ct('API','RLC'), ct('API','LC'), ct('API','C'), ct('API','F'), ct('E-MAIL','RLC'), ct('E-MAIL','LC'), ct('E-MAIL','C')]): l3.put('MATRIZ', r, 2 + j, fx, align='center', **B)
    for j, x in enumerate(env): l3.put('MATRIZ', r, b0 + j, mat[p['k'], x[0]], align='center', **B)
for q, cor in (('R','#D9EAD3'),('L','#B6D7A8'),('C','#6AA84F'),('F','#F4B6B6'),('E','#FFF2CC')): l3.vermelho('MATRIZ', f'{c0}6:{c1}{N1+1}', [q], cor)
l3.aba('LISTAS PRONTAS','LISTAS PRONTAS','Quem falta alcançar. Atualiza sozinho.', [5, 22, 21, 3] * 4, '#C00000', (4, 0))
for b, (q, t) in enumerate([('L1','Fora do grupo'),('L2','Recebeu API e não entrou'),('L3','Não recebeu nada'),('L4','Sem WhatsApp')]):
    c = b * 4; Cq = f'LEADS!${Y(q)}${N0}:${Y(q)}${N1}'
    l3.put('LISTAS PRONTAS', 2, c + 1, t, bold=True, font_color='#C00000'); l3.put('LISTAS PRONTAS', 2, c + 2, f'=MAX({Cq})', bold=True, align='left')
    for j, h in enumerate(['#','NOME','CHAVE']): l3.put('LISTAS PRONTAS', 3, c + j, h, bold=True, font_color='white', bg_color='#C00000')
    for i in range(len(pessoas)):
        l3.put('LISTAS PRONTAS', 4 + i, c, f'=IF({i+1}<=${L(c+2)}$3,{i+1},"")', font_color='#AAAAAA')
        for j, a in ((1,'NOME'),(2,'CHAVE')): l3.put('LISTAS PRONTAS', 4 + i, c + j, f'=IFERROR(INDEX(LEADS!${Y(a)}${N0}:${Y(a)}${N1},MATCH({i+1},{Cq},0)),"")')
l3.aba('RESUMO','RESUMO','Funil do evento e conferência com a MENSAGERIA', [34, 12, 12, 12, 12, 12, 12], '#7030A0')
l3.cab('RESUMO', 3, ['INDICADOR','TOTAL','MQL','GERAL'], cor='#7030A0')
G = lambda a: f'LEADS!${Y(a)}${N0}:${Y(a)}${N1}'
for i, (t, a, cr) in enumerate([('Inscritos','NOME','<>'),('No grupo','GRUPO','DENTRO'),('Fora do grupo','GRUPO','FORA'),('Saíram do grupo','GRUPO','SAIU'),('Receberam ao menos 1 API','API RECEBIDAS','>0'),('Leram ao menos 1 API','API LIDAS','>0'),('Clicaram em API','API CLIQUES','>0'),('Receberam ao menos 1 e-mail','E-MAIL RECEBIDOS','>0'),('Abriram ao menos 1 e-mail','E-MAIL ABERTOS','>0'),('Podem receber API','PODE API','SIM'),('Podem receber e-mail','PODE E-MAIL','SIM')]):
    r = 4 + i; l3.put('RESUMO', r, 0, t, bold=i == 0, **B); l3.put('RESUMO', r, 1, f'=COUNTIF({G(a)},"{cr}")', **B)
    for j, pb in ((2,'MQL'),(3,'GERAL')): l3.put('RESUMO', r, j, f'=COUNTIFS({G("PÚBLICO")},"{pb}",{G(a)},"{cr}")', **B)
r0 = 18; l3.put('RESUMO', r0 - 1, 0, 'POR DISPARO (bate com a MENSAGERIA)', bold=True, font_color='#7030A0')
l3.cab('RESUMO', r0, ['CÓDIGO','CANAL','ENVIADOS','RECEBERAM','LERAM','CLICARAM','FALHARAM'], cor='#7030A0')
for i, x in enumerate(env):
    c = L(b0 + i); rr = f'MATRIZ!${c}$6:${c}${N1+1}'; l3.put('RESUMO', r0 + 1 + i, 0, x[0], **B); l3.put('RESUMO', r0 + 1 + i, 1, x[1], **B)
    for j, ls in enumerate(['ERLCF','RLC','LC','C','F']): l3.put('RESUMO', r0 + 1 + i, 2 + j, '=' + '+'.join(f'COUNTIF({rr},"{q}")' for q in ls), **B)
l3.wb.close()

# ================= CENTRAL =================
c = Livro('1 - CENTRAL (modelo)')
c.aba('LEIA-ME','CENTRAL DE EVENTOS','MODELO com dados fictícios. Liga todos os projetos. Não tem dado de lead.', [26, 100], '#C55A11')
for i, (a, b) in enumerate([('EVENTOS','Uma linha por evento. É o cadastro que os robôs leem: ligar um evento novo é preencher uma linha aqui.'),('DISPAROS','Todos os eventos juntos. O robô traz de cada MENSAGERIA.'),('HOJE','O que sai hoje, o que saiu, o que atrasou.'),('SAÚDE','Última coleta de cada fonte. Vermelho = parou.')]):
    c.put('LEIA-ME', 3 + i, 0, a, bold=True, **B); c.put('LEIA-ME', 3 + i, 1, b, text_wrap=True, **B)
ev = ['TAG','EVENTO','ESPECIALISTA','INÍCIO','FIM','ATIVO','MENSAGERIA (ID)','LEADS 360 (ID)','LEADS ORIGEM (ID, só leitura)','SENDFLOW (campanhas)','INFOBIP (remetente)','AC (conta e listas)','SWITCHY (domínio)','PREÇO API (R$)','ORÇAMENTO (R$)','DISPAROS','ENVIADOS','ATRASADOS','GASTO API (R$)','% ORÇAMENTO']
c.aba('EVENTOS','EVENTOS','Azul = preencher uma vez por evento · Cinza = conta automática', [18, 28, 18, 11, 11, 8] + [18] * 7 + [10, 12] + [11] * 5, HUM, (4, 1))
c.cab('EVENTOS', 3, ev, [HUM] * 15 + [CALC] * 5)
dd = ['EVENTO','CÓDIGO','CANAL','DATA','HORÁRIO','PEÇA','STATUS','HORÁRIO REAL','ENVIADOS','ENTREGUES','CUSTO (R$)','ALERTA','ORDEM HOJE','MOMENTO']; V0, V1 = 5, 204
for i, t in enumerate([(TAG,'Seminário modelo (fictício)','Especialista X',D(7),D(9),'SIM'),('outro-2027-01','Outro evento (fictício)','Especialista Y',dt.datetime(2027,1,12),dt.datetime(2027,1,14),'NÃO')]):
    r = 4 + i; e = r + 1; DQ = lambda q: f'DISPAROS!${L(dd.index(q))}${V0}:${L(dd.index(q))}${V1}'
    vv = list(t) + ['preencher'] * 7 + [0.08, 100 if i == 0 else 3000, f'=COUNTIF({DQ("EVENTO")},$A{e})', f'=COUNTIFS({DQ("EVENTO")},$A{e},{DQ("STATUS")},"ENVIADO")', f'=COUNTIFS({DQ("EVENTO")},$A{e},{DQ("ALERTA")},"ATRASADO")', f'=SUMIFS({DQ("CUSTO (R$)")},{DQ("EVENTO")},$A{e})', f'=IF(O{e}=0,"",S{e}/O{e})']
    for j, v in enumerate(vv):
        k = dict(B)
        if j in (3, 4): k['num_format'] = 'dd/mm/yyyy'
        if j in (13, 14, 18): k['num_format'] = '#,##0.00'
        if j == 19: k['num_format'] = '0.0%'
        if j < 15: k['font_color'] = '#0000FF'
        c.put('EVENTOS', r, j, v, **k)
c.abas['EVENTOS'].data_validation('F5:F60', {'validate':'list','source':['SIM','NÃO']})
c.aba('DISPAROS','DISPAROS de todos os eventos','O robô traz de cada MENSAGERIA. Não editar.', [17, 25, 11, 10, 10, 26, 15, 15, 11, 11, 11, 22, 11, 11], ROBO, (4, 2)); c.cab('DISPAROS', 3, dd, cor=ROBO)
for i in range(V1 - V0 + 1):
    r = 4 + i; e = r + 1; v = [''] * 11
    if i < len(linhas):
        co, can, et, dat, hr, pe, pub, st, mo, ti, te = linhas[i]; h, mi = map(int, hr.split(':')); s_ = st == 'ENVIADO'
        v = [TAG, co, can, dat, (h*60+mi)/1440, pe, st, dat + dt.timedelta(hours=h, minutes=mi+1) if s_ else '', (2 if can == 'GRUPO' else conta(co,'ERLCF')) if s_ else '', (2 if can == 'GRUPO' else conta(co,'RLC')) if s_ else '', conta(co,'RLC') * .08 if s_ and can == 'API' else '']
    v += [f'=IF(A{e}="","",IF(AND(G{e}<>"ENVIADO",G{e}<>"NÃO ENVIADO",G{e}<>"CANCELADO",D{e}+E{e}<LISTAS!$B$5),"ATRASADO",IF(G{e}="NÃO ENVIADO","NÃO SAIU","")))', f'=IF(A{e}="","",IF(D{e}=INT(LISTAS!$B$5),COUNTIFS($D${V0}:$D${V1},D{e},$N${V0}:$N${V1},"<"&N{e})+COUNTIFS($D${V0}:$D{e},D{e},$N${V0}:$N{e},N{e}),""))', f'=IF(A{e}="","",ROUND((D{e}+E{e})*1440,0))']
    for j, x in enumerate(v): c.put('DISPAROS', r, j, x, **{**B, **({3:{'num_format':'dd/mm'},4:{'num_format':'hh:mm'},7:{'num_format':'dd/mm hh:mm'},10:{'num_format':'#,##0.00'},12:{'font_color':'#AAAAAA'},13:{'font_color':'#AAAAAA'}}.get(j, {}))})
c.status('DISPAROS', f'G5:G{V1}'); c.vermelho('DISPAROS', f'L5:L{V1}', ['ATRASADO','NÃO SAIU'])
hj = ['HORÁRIO','EVENTO','CANAL','PEÇA','STATUS','HORÁRIO REAL','ENVIADOS','ENTREGUES','ALERTA','CÓDIGO']
c.aba('HOJE','HOJE','Todos os eventos, só o dia de hoje', [10, 17, 11, 28, 15, 15, 11, 11, 20, 26], '#C00000', (6, 0))
for j, (t, fx) in enumerate([('DATA','=INT(LISTAS!$B$5)'),('SAÍRAM','=COUNTIF($E$7:$E$46,"ENVIADO")'),('AGENDADOS','=COUNTIF($E$7:$E$46,"AGENDADO")'),('ATRASADOS','=COUNTIF($I$7:$I$46,"ATRASADO")')]):
    c.put('HOJE', 2, j, t, bold=True, font_color='#666666'); c.put('HOJE', 3, j, fx, bold=True, font_size=16, align='left', num_format='dd/mm' if j == 0 else '0')
c.cab('HOJE', 5, hj, cor='#C00000')
for i in range(40):
    for j, h in enumerate(hj):
        q = L(dd.index(h)); ix = f'INDEX(DISPAROS!${q}${V0}:${q}${V1},MATCH({i+1},DISPAROS!$M${V0}:$M${V1},0))'
        c.put('HOJE', 6 + i, j, f'=IFERROR(IF({ix}="","",{ix}),"")', **{**B, **({0:{'num_format':'hh:mm'},5:{'num_format':'dd/mm hh:mm'}}.get(j, {}))})
c.status('HOJE', 'E7:E46'); c.vermelho('HOJE', 'I7:I46', ['ATRASADO','NÃO SAIU'])
c.aba('SAÚDE','SAÚDE das coletas','Vermelho = parou de coletar. O robô grava a ÚLTIMA COLETA.', [18, 16, 20, 18, 16, 16, 14], '#7030A0'); c.cab('SAÚDE', 3, ['EVENTO','FONTE','FLUXO','ÚLTIMA COLETA','LIMITE (min)','PARADA HÁ (min)','SITUAÇÃO'], cor='#7030A0')
for i, (fo, fl, mn, lim) in enumerate([('Inscritos','1 INSCRITOS',6,30),('SendFlow','2 GRUPO',3,60),('Infobip','3 API',11,45),('ActiveCampaign','4 E-MAIL',190,120),('Switchy e botões','5 CLIQUES',4,15),('Consolidação','6 CONSOLIDA',5,30)]):
    r = 4 + i; e = r + 1
    for j, v in enumerate([TAG, fo, fl, AGORA - dt.timedelta(minutes=mn), lim, f'=ROUND((LISTAS!$B$5-D{e})*1440,0)', f'=IF(F{e}>E{e},"PAROU","OK")']): c.put('SAÚDE', r, j, v, **{**B, **({'num_format':'dd/mm hh:mm'} if j == 3 else {})})
c.vermelho('SAÚDE', 'G5:G40', ['PAROU']); c.vermelho('SAÚDE', 'G5:G40', ['OK'], '#B7E1CD')
c.aba('LISTAS','LISTAS','Menus únicos, iguais em todos os eventos', [30, 20, 3, 18, 3, 14], '#7F7F7F')
c.put('LISTAS', 4, 0, 'AGORA (fixo na demonstração)', **B); c.put('LISTAS', 4, 1, AGORA, num_format='dd/mm/yyyy hh:mm', bg_color='#FFFF00', **B)
c.put('LISTAS', 3, 3, 'STATUS', bold=True); c.put('LISTAS', 3, 5, 'CANAIS', bold=True)
for i, t in enumerate(STATUS): c.put('LISTAS', 4 + i, 3, t, **B)
for i, t in enumerate(CANAIS): c.put('LISTAS', 4 + i, 5, t, **B)
c.status('LISTAS', 'D5:D14')
c.wb.close()
json.dump(DUMP, open(os.path.join(os.environ.get('TMPJSON', out), 'formulas.json'), 'w'))
