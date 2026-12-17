"""tipo: script · atualizado: 2026-12-15
Ativação recorrente dos compradores do HT34 por API (Infobip 7946). Pedido do Marcos Paulo, 14/12: "enviar pra quem não fez
check-in do Óbvio, pra fazer check-in; não entrou no grupo, entrar no grupo. Separe bem e bora começar por API".

Dois públicos, cada um com a sua mensagem e a sua rodada (quem falta as duas coisas recebe as duas, em horários diferentes):
  CHECKIN  comprador com "Fez checkin no obvio?" = NÃO  → ht34_pos_checkin_img2 (Utilidade aprovada em 07/12; botão Área de membros medido)
  GRUPO    comprador ou sócio com "Entrou no grupo?" = NÃO → ht34_ativ_grupo_img2 (botão Entrar no grupo, sndflw.com/i/ht-34, medido)
Sócio fica fora do CHECKIN: o texto diz "e-mail da sua compra", que não vale para ele.

Fonte: planilha "Controle de ativação · HT34" (13ZFdEXr…, só leitura; atualiza sozinha pelo Óbvio e pela planilha de vendas),
lida NA HORA de cada rodada: quem já fez sai sozinho. A compra pela oferta jqigl9li (fora do CONFIG da planilha) entra pela
[BASE] Vendas Aprovadas, com o check-in conferido na [BASE] Obvio pelo e-mail. Reembolso = SIM fica fora.
Cada rodada sai uma vez (trava no log ~/.local/share/ht34/ativacao.jsonl). Teste: 1203 e Arthur (--teste), 5 min antes.
Dado de lead não é gravado no repositório: a lista de quem recebeu vai para ~/.local/share/ht34/ativacao_<rodada>.csv.

Uso: python3 -I ativacao_api.py --preparar            (sobe a arte, cria o link do Switchy e submete o template do grupo)
     python3 -I ativacao_api.py --status              (status dos templates e tamanho de cada público agora)
     python3 -I ativacao_api.py --rodada api-ativ-01 [--teste]"""
import csv, json, os, re, subprocess, sys, time, urllib.request, urllib.error
B = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(os.path.join(B, '..', '..', '..', '..', '..'))
D = os.path.expanduser('~/.config/infobip/'); K = open(D + 'api_key').read().strip(); FROM = open(D + 'remetente_7946').read().strip()
IB = 'https://8k6q23.api-us.infobip.com'; X = os.path.expanduser('~/.local/share/ht34/'); LOG = X + 'ativacao.jsonl'; os.makedirs(X, exist_ok=True)
CTRL = '13ZFdEXrUpvEUQkHMZUNthyY6ACcj09Q-D9UDA3EYb0g'
EQUIPE = 'https://hm.nivelouro.com.br/contato01'; SW = 'https://o.holdingtotal.com.br/'
ABRE = 'Olá, {{1}}. Aqui é o Prof. Marcio Carvalho de Sá.\n\n'
URLS = dict(l.split() for l in open(os.path.join(B, 'fonte', 'rec', 'urls.txt')) if l.strip())

# público: (template preferido, reserva, slug do Switchy do botão, destino)
# 14/12 13h2x: pedido dele, imagens sem a foto do Prof. Marcio (artes/ht34_ativ_*.jpg, chaves *_sf em urls.txt)
PUB = {'CHECKIN': ('ht34_pos_checkin_img2', 'ht34_pos_checkin_img1', 'ht34-fazer-check-in-ap', 'https://holdingtotal.obv.io/login', 'checkin_sf'),
       'GRUPO':   ('ht34_ativ_grupo_img2', 'ht34_ativ_grupo_u1', 'ht34-grupo-novo-ap', 'https://chat.whatsapp.com/HbyjoPpxk5S8zefO4BBuhs', 'grupo_sf'),
       # 14/12 14h4x, pedido dele: "cada um na sua individualidade". Quem falta as duas coisas recebe uma mensagem só com os 2 passos.
       'TUDO':    ('ht34_ativ_tudo_img1', None, None, None, 'tudo_sf')}
TXT_TUDO = (ABRE + 'Aviso da sua inscrição no Holding Total: faltam dois passos para a sua entrada no evento, o check-in na área de membros '
            'e a entrada no grupo dos participantes.\n\n'
            '1. Toque em *Área de membros* e entre com o e-mail da sua compra. No primeiro acesso, a senha é *12345678*. '
            'Crie a sua senha e aceite o acordo de participante.\n'
            '2. Depois, toque em *Entrar no grupo*. É por lá que a equipe envia os links de acesso do evento.')
TXT_GRUPO = (ABRE + 'Aviso da sua inscrição no Holding Total: a sua entrada no grupo dos participantes ainda está pendente. '
             'É por lá que a equipe envia os avisos e os links de acesso do evento.\n\n'
             'Para entrar, toque em *Entrar no grupo*. Se precisar de ajuda, toque em *Falar com a equipe*.')

# rodadas: código → (público, data, hora, linha na aba API). Horário no múltiplo de 3 antes; teste 5 min antes (runner).
# 14/12 14h4x, pedido dele: "duas mensagens no dia para cada pessoa, cada um na sua individualidade". A partir da rodada 11,
# toda rodada é SEGMENTADA: falta só o check-in → mensagem do check-in; falta só o grupo (e sócios fora) → mensagem do grupo;
# falta os dois → mensagem dos 2 passos (ht34_ativ_tudo_img1; enquanto não aprovar, check-in de manhã e grupo à tarde).
RODADAS = {  # 16/12: api-ativ-05 era 09h57, não saiu (Mac sem rede às 10h00, relógio caiu); refeito 10h15; api-ativ-06 era 15h57, antecipada por ordem dele (16/12 ~10h30: 'só a próxima, agora')
    'api-ativ-01': ('CHECKIN', '2026-12-14', '13:36', 26), 'api-ativ-02': ('GRUPO', '2026-12-14', '13:39', 27),  # 14/12 13h31: ordem dele "comece tudo agora"
    'api-ativ-11': ('SEGMENTADO', '2026-12-14', '18:57', 36),
    'api-ativ-03': ('SEGMENTADO', '2026-12-15', '09:57', 28), 'api-ativ-04': ('SEGMENTADO', '2026-12-15', '15:57', 29),
    'api-ativ-05': ('SEGMENTADO', '2026-12-16', '10:15', 30), 'api-ativ-06': ('SEGMENTADO', '2026-12-16', '10:30', 31),
    'api-ativ-07': ('SEGMENTADO', '2026-12-17', '09:57', 32), 'api-ativ-08': ('SEGMENTADO', '2026-12-17', '15:57', 33),
    'api-ativ-09': ('SEGMENTADO', '2026-12-18', '07:27', 34), 'api-ativ-10': ('SEGMENTADO', '2026-12-18', '09:03', 35),
    # 15/12 17h, pedido dele: "agende APIs constantes ... envie novas, cada uma com uma ação": mais uma rodada à noite em 16 e 17/12
    'api-ativ-12': ('SEGMENTADO', '2026-12-16', '19:57', 37), 'api-ativ-13': ('SEGMENTADO', '2026-12-17', '19:57', 53),
    # 16/12 ~12h15, pedido dele: "api para essa galera recorrentemente, uma à tarde e uma à noite": tarde de hoje (a 06 foi antecipada para 10h30)
    'api-ativ-14': ('SEGMENTADO', '2026-12-16', '15:57', 55),
}

# 15/12 17h, pedido dele: a partir da rodada 05, cada rodada tem mensagem NOVA (nunca repete) e cada mensagem tem UMA ação.
# Quem falta as duas coisas recebe só uma por rodada, alternando (ACAO_TUDO). Só texto, tom de aviso, um botão (Utilidade).
# Se o template novo não estiver APPROVED/UTILITY na hora, a rodada usa o aprovado antigo do mesmo público (e anota).
PASSOS = ('\n\n1. Toque em *Fazer check-in*.\n2. Entre com o e-mail da sua compra.\n'
          '3. No primeiro acesso, a senha é *12345678*. Depois, crie a sua senha.\n4. Aceite o acordo de participante.')
GRP = '\n\nPara entrar, toque em *Entrar no grupo*.'
NOVOS = {
  'api-ativ-14': ('Aviso da sua inscrição no Holding Total: o check-in na área de membros ainda não foi concluído. Faltam dois dias para o evento, de 18 a 20/12, e o acesso só é liberado depois dele.',
                  'Aviso da sua inscrição no Holding Total: o seu número ainda não consta no grupo dos participantes. Os links de acesso de 18 a 20/12 são publicados lá.'),
  'api-ativ-05': ('Aviso da sua inscrição no Holding Total (18 a 20/12): o seu check-in na área de membros ainda não foi feito. Sem o check-in, a entrada no evento não é liberada.',
                  'Aviso da sua inscrição no Holding Total: a sua entrada no grupo dos participantes ainda está pendente. É por lá que a equipe envia os links de acesso de cada dia do evento.'),
  'api-ativ-06': ('Confirmação pendente na sua inscrição do Holding Total: falta o check-in na área de membros para liberar o seu acesso ao evento, de 18 a 20/12.',
                  'Atualização da sua inscrição: você ainda não está no grupo dos participantes do Holding Total. Os links de acesso de 18, 19 e 20/12 são enviados no grupo.'),
  'api-ativ-12': ('Atualização da sua inscrição no Holding Total: o check-in na área de membros continua pendente. É ele que libera o seu acesso aos três dias, de 18 a 20/12.',
                  'Conferência da sua inscrição no Holding Total: o seu número ainda não está no grupo dos participantes, onde a equipe publica os avisos e os links de acesso do evento.'),
  'api-ativ-07': ('Aviso da sua inscrição: o seu acesso ao Holding Total está aguardando o check-in na área de membros. O evento começa amanhã, 18/12, às 10h.',
                  'Aviso da sua inscrição: o Holding Total começa amanhã, 18/12, às 10h, e a sua entrada no grupo dos participantes ainda está pendente. Os links de acesso são enviados no grupo.'),
  'api-ativ-08': ('Lembrete da sua inscrição: o Holding Total começa amanhã, 18/12, às 10h, e o seu check-in na área de membros ainda não consta. Sem ele, o acesso não é liberado.',
                  'Lembrete da sua inscrição: amanhã, 18/12, começa o Holding Total e o seu número ainda não está no grupo dos participantes, onde saem os links de acesso.'),
  'api-ativ-13': ('Conferência da sua inscrição antes de amanhã: o seu check-in na área de membros do Holding Total ainda não foi feito. A entrada só é liberada para quem fez o check-in.',
                  'Conferência da sua inscrição antes de amanhã: você ainda não entrou no grupo dos participantes do Holding Total. É no grupo que a equipe envia os links de acesso.'),
  'api-ativ-09': ('Aviso da sua inscrição: o Holding Total começa hoje, às 10h, e a sala abre às 9h. O seu check-in na área de membros ainda não consta, e sem ele a entrada não é liberada.',
                  'Aviso da sua inscrição: o Holding Total começa hoje, às 10h, e a sala abre às 9h. Os links de acesso são enviados no grupo dos participantes, e o seu número ainda não está nele.'),
  'api-ativ-10': ('O Holding Total começa às 10h e a sala já está aberta. O seu check-in na área de membros ainda não consta; sem ele, a entrada não é liberada.',
                  'O Holding Total começa às 10h e a sala já está aberta. O link de acesso está no grupo dos participantes, e o seu número ainda não está no grupo.'),
}
ACAO_TUDO = {'api-ativ-14': 'CHECKIN', 'api-ativ-05': 'CHECKIN', 'api-ativ-06': 'GRUPO', 'api-ativ-12': 'CHECKIN', 'api-ativ-07': 'GRUPO',
             'api-ativ-08': 'CHECKIN', 'api-ativ-13': 'GRUPO', 'api-ativ-09': 'CHECKIN', 'api-ativ-10': 'GRUPO'}
def nome_novo(cod, k): return f"ht34_ativ_{'ck' if k == 'CHECKIN' else 'gr'}_{cod[-2:]}_u1"
def texto_novo(cod, k): return ABRE + NOVOS[cod][0 if k == 'CHECKIN' else 1] + (PASSOS if k == 'CHECKIN' else GRP)

# 16/12 ~12h30, pedido dele: "copys individuais para cada um", aprovadas ("sim pode aprovar"). Padrão de 15/12: imagem no cabeçalho,
# sem "Aqui é o Prof.". Quatro casos: comprador sem check-in, comprador só falta grupo, sócio sem check-in, sócio só falta grupo.
# Sócio leva o primeiro nome do titular ({{2}}: "X cadastrou você como sócio(a)"). Check-in muda a frase de aviso em cada rodada.
OLA = 'Olá, {{1}}.\n\n'
PASSOS_C = ('\n\n1. Toque em *Fazer check-in*.\n2. Entre com o e-mail usado na compra.\n'
            '3. No primeiro acesso, a senha é *12345678*. Depois, crie a sua.\n4. Aceite o acordo de participante.')
PASSOS_S = ('\n\n1. Toque em *Fazer check-in*.\n2. Entre com o e-mail informado no seu cadastro de sócio(a).\n'
            '3. No primeiro acesso, a senha é *12345678*. Depois, crie a sua.\n4. Aceite o acordo de participante.')
SOC = 'Você foi cadastrado(a) por {{2}} como sócio(a) no Holding Total'  # 16/12: a versão com {{2}} abrindo o parágrafo voltou REJECTED na hora (img1)
IND_CK = {  # rodada → (frase do comprador, frase do sócio)
  'api-ativ-14': ('Aviso da sua inscrição no Holding Total, de 18 a 20/12: o seu check-in na área de membros ainda não foi feito. O acesso aos três dias só é liberado depois dele.',
                  SOC + ', de 18 a 20/12. O seu lugar está garantido, mas o check-in na área de membros ainda não foi feito, e o acesso aos três dias só é liberado depois dele.'),
  'api-ativ-12': ('Atualização da sua inscrição no Holding Total: o check-in na área de membros continua pendente. É ele que libera o seu acesso aos três dias, de 18 a 20/12.',
                  SOC + ', de 18 a 20/12. O check-in na área de membros continua pendente, e é ele que libera o seu acesso aos três dias.'),
  'api-ativ-07': ('Aviso da sua inscrição: o seu acesso ao Holding Total está aguardando o check-in na área de membros. O evento começa amanhã, 18/12, às 10h.',
                  SOC + ', de 18 a 20/12. O seu acesso ao evento, que começa amanhã às 10h, ainda depende do check-in na área de membros.'),  # img2 REJECTED; img3
  'api-ativ-08': ('Lembrete da sua inscrição: o Holding Total começa amanhã, 18/12, às 10h, e o seu check-in na área de membros ainda não consta. Sem ele, o acesso não é liberado.',
                  SOC + '. O evento começa amanhã, 18/12, às 10h, e o seu check-in na área de membros ainda não consta. Sem ele, o acesso não é liberado.'),
  'api-ativ-13': ('Conferência da sua inscrição antes de amanhã: o seu check-in na área de membros do Holding Total ainda não foi feito. A entrada só é liberada para quem fez o check-in.',
                  SOC + '. Antes de amanhã: o seu check-in na área de membros ainda não foi feito, e a entrada só é liberada para quem fez o check-in.'),
  'api-ativ-09': ('Aviso da sua inscrição: o Holding Total começa hoje, às 10h, e a sala abre às 9h. O seu check-in na área de membros ainda não consta, e sem ele a entrada não é liberada.',
                  SOC + '. O evento começa hoje, às 10h, e a sala abre às 9h. O seu check-in na área de membros ainda não consta, e sem ele a entrada não é liberada.'),
  'api-ativ-10': ('O Holding Total começa às 10h e a sala já está aberta. O seu check-in na área de membros ainda não consta; sem ele, a entrada não é liberada.',
                  SOC + '. O evento começa às 10h e a sala já está aberta. O seu check-in na área de membros ainda não consta; sem ele, a entrada não é liberada.'),
}
IND_GR = ('Aviso da sua inscrição no Holding Total: o seu check-in já está feito. Falta entrar no grupo dos participantes, onde a equipe envia os links de acesso de 18, 19 e 20/12.',
          '{{2}} cadastrou você como sócio(a) no Holding Total e o seu check-in já está feito. Falta entrar no grupo dos participantes, onde a equipe envia os links de acesso de 18, 19 e 20/12.')
def ind_nome(cod, seg):  # seg: CHECKIN, SOCIO_CK, GRUPO, SOCIO_GR
    return {'CHECKIN': f'ht34_ind_ck_{cod[-2:]}_img1', 'SOCIO_CK': f'ht34_ind_sck_{cod[-2:]}_img' + ('3' if cod == 'api-ativ-07' else '2'), 'GRUPO': 'ht34_ind_gr_img1', 'SOCIO_GR': 'ht34_ind_sgr_img1'}[seg]
def ind_texto(cod, seg):
    if seg == 'CHECKIN': return OLA + IND_CK[cod][0] + PASSOS_C
    if seg == 'SOCIO_CK': return OLA + IND_CK[cod][1] + PASSOS_S
    return OLA + IND_GR[seg == 'SOCIO_GR'] + '\n\nPara entrar, toque em *Entrar no grupo*.'
def criar_individuais():
    ja = templates(); feitos = []
    alvos = [(c, k) for c in IND_CK for k in ('CHECKIN', 'SOCIO_CK')] + [('api-ativ-14', 'GRUPO'), ('api-ativ-14', 'SOCIO_GR')]
    for cod, seg in alvos:
        n = ind_nome(cod, seg)
        if n in ja or n in feitos: print(n, 'já existe', ja.get(n, {}).get('status'), ja.get(n, {}).get('category')); continue
        ck = seg in ('CHECKIN', 'SOCIO_CK'); soc = seg.startswith('SOCIO')
        corpo = {'name': n, 'language': 'pt_BR', 'category': 'UTILITY', 'structure': {
            'header': {'format': 'IMAGE', 'example': URLS['checkin_sf' if ck else 'grupo_sf']},
            'body': {'text': ind_texto(cod, seg), 'examples': ['Juan', 'Carlos'] if soc else ['Maria']},
            'buttons': [{'type': 'URL', 'text': 'Fazer check-in' if ck else 'Entrar no grupo', 'url': SW + '{{1}}', 'example': SW + PUB['CHECKIN' if ck else 'GRUPO'][2]}],
            'type': 'MEDIA'}}
        r = ib('POST', f'/whatsapp/2/senders/{FROM}/templates', corpo); feitos.append(n)
        print(n, r[0], (r[1].get('status'), r[1].get('category')) if isinstance(r[1], dict) else r[1][:200])

def criar_novos():
    ja = templates()
    for cod in NOVOS:
        for k, bt in (('CHECKIN', 'Fazer check-in'), ('GRUPO', 'Entrar no grupo')):
            n = nome_novo(cod, k)
            if n in ja: print(n, 'já existe', ja[n].get('status'), ja[n].get('category')); continue
            corpo = {'name': n, 'language': 'pt_BR', 'category': 'UTILITY', 'structure': {'body': {'text': texto_novo(cod, k), 'examples': ['Maria']},
                     'buttons': [{'type': 'URL', 'text': bt, 'url': SW + '{{1}}', 'example': SW + PUB[k][2]}], 'type': 'TEXT'}}
            print(n, ib('POST', f'/whatsapp/2/senders/{FROM}/templates', corpo))

def segmentos(manha):
    """Separa quem falta o quê, lido agora: {'CHECKIN': só check-in, 'GRUPO': só grupo (com sócios), 'TUDO': os dois}."""
    P = publicos(); g = {p['tel'] for p in P['GRUPO']}; k = {p['tel'] for p in P['CHECKIN']}
    sk = {p['tel'] for p in P['SOCIO_CK']}
    return {'CHECKIN': [p for p in P['CHECKIN'] if p['tel'] not in g], 'GRUPO': [p for p in P['GRUPO'] if p['tel'] not in k and p['base'] != 'sócio'],
            'TUDO': [p for p in P['CHECKIN'] if p['tel'] in g],
            'SOCIO_CK': P['SOCIO_CK'], 'SOCIO_GR': [p for p in P['GRUPO'] if p['base'] == 'sócio' and p['tel'] not in sk]}

def ib(m, p, b=None):
    r = urllib.request.Request(IB + p, data=json.dumps(b).encode() if b else None, method=m, headers={'Authorization': 'App ' + K, 'Content-Type': 'application/json', 'Accept': 'application/json'})
    try: return 200, json.loads(urllib.request.urlopen(r, timeout=120).read())
    except urllib.error.HTTPError as e: return e.code, e.read().decode()[:400]

def templates():
    return {t['name']: t for t in ib('GET', f'/whatsapp/2/senders/{FROM}/templates')[1]['templates']}

def ler(aba):
    o = subprocess.run(['python3', '-I', os.path.join(R, 'automacao/planilha-local/planilha.py'), 'ler', CTRL, aba], capture_output=True, text=True)
    return json.loads(o.stdout)['r']

def tel(t):
    t = re.sub(r'\D', '', str(t)); return ('55' + t) if 10 <= len(t) <= 11 else t

_GA = []
def grupo_agora():
    if _GA: return _GA[0]
    """17/12 14h30, ordem do Marcos ('para quem não está em nenhum grupo, mande o aviso recorrentemente'): quem está no grupo é lido
    no SendFlow na hora (export da campanha, grupos ativos #2/#6), não na coluna 'Entrou no grupo?' da equipe. Falhou → None (usa a coluna)."""
    try:
        SK = open(os.path.expanduser('~/.config/sendflow/api_key')).read().strip()
        q = urllib.request.Request('https://sendflow.pro/sendapi/actions/export-leads', method='POST', headers={'Authorization': 'Bearer ' + SK, 'Content-Type': 'application/json', 'User-Agent': 'curl/8.4.0'},
                                   data=json.dumps({'releaseId': '6SO66LlVdd6j00IH2EYT', 'timeout': 180000}).encode())
        j = json.loads(urllib.request.urlopen(q, timeout=200).read())
        if not j.get('success'): raise RuntimeError(str(j)[:200])
        raw = urllib.request.urlopen(urllib.request.Request(j['url'], headers={'User-Agent': 'curl/8.4.0'}), timeout=60).read().decode('utf-8-sig')
        open(os.path.expanduser('~/.local/share/ht34/susp/grupos_rodada.csv'), 'w').write(raw)
        G = {re.sub(r'\D', '', r[3])[-8:] for r in csv.reader(raw.splitlines(), delimiter=';') if len(r) > 3 and re.sub(r'\D', '', r[3])}
        _GA.append(G if len(G) > 20 else None); return _GA[0]
    except Exception as e:
        print('grupo_agora falhou, uso a coluna da planilha:', e, file=sys.stderr); return None

def publicos():
    """Lê a planilha de ativação agora e devolve {'CHECKIN': [...], 'GRUPO': [...]}, cada item {nome, tel, base}."""
    GA = grupo_agora(); fora = lambda t, col: (t[-8:] not in GA) if GA else (str(col).strip().upper() != 'SIM')
    c = ler('Compradores HT 34!A1:S1000'); h = c[0]; cs = [r + [''] * (len(h) - len(r)) for r in c[1:] if any(r)]
    i = {k.strip(): n for n, k in enumerate(h)}
    out = {'CHECKIN': [], 'GRUPO': [], 'SOCIO_CK': []}; vistos = set()
    for r in cs:
        if r[i['Pediu reembolso?']].strip().upper() == 'SIM' or not tel(r[i['Telefone']]): continue
        p = {'nome': r[i['Nome']], 'tel': tel(r[i['Telefone']]), 'base': 'comprador'}; vistos.add(r[i['ID Transação']].strip())
        if r[i['Fez checkin no obvio?']].strip().upper() != 'SIM': out['CHECKIN'].append(p)
        if fora(p['tel'], r[i['Entrou no grupo?']]): out['GRUPO'].append(p)
    # compras que a planilha não conta (oferta fora do CONFIG, ex.: jqigl9li da recuperação)
    v = ler('[BASE] Vendas Aprovadas!A1:AH1000'); hv = v[0]; vi = {k.strip(): n for n, k in enumerate(hv)}
    ob = {str(r[2]).strip().lower() for r in ler('[BASE] Obvio!A1:F2000')[1:] if len(r) > 2}
    for r in v[1:]:
        r = r + [''] * (len(hv) - len(r))
        if not any(r) or r[vi['ID Transação']].strip() in vistos or r[vi['Status da Transação']] != 'APPROVED' or r[vi['Cancelou?']].upper() == 'SIM': continue
        p = {'nome': r[vi['Nome']], 'tel': tel(str(r[vi['DDD']]) + str(r[vi['Telefone']])), 'base': 'comprador (oferta fora do CONFIG)'}
        if r[vi['Email']].strip().lower() not in ob: out['CHECKIN'].append(p)
        if fora(p['tel'], r[vi['Entrou no grupo?']]): out['GRUPO'].append(p)
    s = ler('Ativação Sócios HT 34!A1:S1000'); hs = s[0]; si = {k.strip(): n for n, k in enumerate(hs)}
    for r in s[1:]:
        r = r + [''] * (len(hs) - len(r))
        if not any(r) or not tel(r[7]): continue
        if str(r[13]).strip().upper() not in ('SIM', 'NÃO'): continue   # 16/12: igual ao DASHBOARD da equipe (RECUSADA fora)
        sp = {'nome': r[4], 'tel': tel(r[7]), 'base': 'sócio', 'titular': (r[0] or '').strip().split(' ')[0].title()}
        if fora(sp['tel'], r[si['Entrou no grupo?']]): out['GRUPO'].append(sp)
        if r[si['Fez checkin no obvio?']].strip().upper() != 'SIM': out.setdefault('SOCIO_CK', []).append(sp)   # 16/12: sócio também recebe o check-in (texto próprio)
    for k in out:  # um envio por número
        u = {}; [u.setdefault(p['tel'], p) for p in out[k]]; out[k] = list(u.values())
    return out

def preparar():
    import mimetypes
    if 'grupo' not in URLS:  # arte no storage do SendFlow (link público), como as da recuperação
        SK = open(os.path.expanduser('~/.config/sendflow/api_key')).read().strip(); f = os.path.join(B, 'artes', 'ht34_rec_grupo.jpg')
        q = urllib.request.Request('https://sendflow.pro/sendapi/media/upload-url', data=json.dumps({'fileName': 'ht34_rec_grupo.jpg', 'contentType': 'image/jpeg'}).encode(),
                                   headers={'Authorization': 'Bearer ' + SK, 'Content-Type': 'application/json', 'User-Agent': 'curl/8.7.1'}, method='POST')
        d = json.loads(urllib.request.urlopen(q, timeout=60).read()); up = d.get('uploadUrl') or d.get('data', {}).get('uploadUrl')
        pub = json.loads(subprocess.run(['curl', '-s', '-X', 'PUT', '-H', 'Content-Type: application/octet-stream', '--data-binary', '@' + f, up], capture_output=True, text=True).stdout)['data']['url']
        open(os.path.join(B, 'fonte', 'rec', 'urls.txt'), 'a').write(f'grupo {pub}\n'); URLS['grupo'] = pub; print('arte:', pub)
    SWK = open(os.path.expanduser('~/.config/switchy/api_key')).read().strip()
    b = {'link': {'domain': 'o.holdingtotal.com.br', 'id': PUB['GRUPO'][2], 'url': PUB['GRUPO'][3], 'title': 'HT34 ativação · entrar no grupo (API)', 'tags': ['holding-total-2026-12', 'ativacao', 'api']}}
    q = urllib.request.Request('https://api.switchy.io/v1/links/create', data=json.dumps(b).encode(), headers={'Api-Authorization': SWK, 'Content-Type': 'application/json', 'User-Agent': 'ht34-mensageria'}, method='POST')
    try: urllib.request.urlopen(q, timeout=60); print('switchy ok')
    except urllib.error.HTTPError as e: print('switchy:', e.code, e.read()[:120])
    if 'tudo_sf' not in URLS:
        SK = open(os.path.expanduser('~/.config/sendflow/api_key')).read().strip(); f = os.path.join(B, 'artes', 'ht34_ativ_tudo.jpg')
        q = urllib.request.Request('https://sendflow.pro/sendapi/media/upload-url', data=json.dumps({'fileName': 'ht34_ativ_tudo.jpg', 'contentType': 'image/jpeg'}).encode(),
                                   headers={'Authorization': 'Bearer ' + SK, 'Content-Type': 'application/json', 'User-Agent': 'curl/8.7.1'}, method='POST')
        d = json.loads(urllib.request.urlopen(q, timeout=60).read()); up = d.get('uploadUrl') or d.get('data', {}).get('uploadUrl')
        pub = json.loads(subprocess.run(['curl', '-s', '-X', 'PUT', '-H', 'Content-Type: application/octet-stream', '--data-binary', '@' + f, up], capture_output=True, text=True).stdout)['data']['url']
        open(os.path.join(B, 'fonte', 'rec', 'urls.txt'), 'a').write(f'tudo_sf {pub}\n'); URLS['tudo_sf'] = pub; print('arte tudo:', pub)
    ja = templates()
    if 'ht34_ativ_tudo_img1' not in ja:
        corpo = {'name': 'ht34_ativ_tudo_img1', 'language': 'pt_BR', 'category': 'UTILITY', 'structure': {'body': {'text': TXT_TUDO, 'examples': ['Maria']},
                 'buttons': [{'type': 'URL', 'text': 'Área de membros', 'url': SW + '{{1}}', 'example': SW + PUB['CHECKIN'][2]},
                             {'type': 'URL', 'text': 'Entrar no grupo', 'url': SW + '{{1}}', 'example': SW + PUB['GRUPO'][2]}, {'type': 'QUICK_REPLY', 'text': 'Sair'}],
                 'header': {'format': 'IMAGE', 'example': URLS['tudo_sf']}, 'type': 'MEDIA'}}
        print('ht34_ativ_tudo_img1', ib('POST', f'/whatsapp/2/senders/{FROM}/templates', corpo))
    eq = {'type': 'URL', 'text': 'Falar com a equipe', 'url': EQUIPE}; sair = {'type': 'QUICK_REPLY', 'text': 'Sair'}
    for nome, botao, extra in [('ht34_ativ_grupo_u1', {'type': 'URL', 'text': 'Entrar no grupo', 'url': PUB['GRUPO'][3]}, {}),
                               ('ht34_ativ_grupo_img2', {'type': 'URL', 'text': 'Entrar no grupo', 'url': SW + '{{1}}', 'example': SW + PUB['GRUPO'][2]},
                                {'header': {'format': 'IMAGE', 'example': URLS['grupo']}, 'type': 'MEDIA'})]:
        if nome in ja: continue
        corpo = {'name': nome, 'language': 'pt_BR', 'category': 'UTILITY', 'structure': {'body': {'text': TXT_GRUPO, 'examples': ['Maria']}, 'buttons': [botao, eq, sair], 'type': 'TEXT', **extra}}
        print(nome, ib('POST', f'/whatsapp/2/senders/{FROM}/templates', corpo))

def escolhe(pub, ts):
    ok = lambda n: (ts.get(n, {}).get('status'), ts.get(n, {}).get('category')) == ('APPROVED', 'UTILITY')
    for n in PUB[pub][:2]:
        if n and ok(n): return n
    return None

def rodada(cod, teste):
    pub, dia, hora, _ = RODADAS[cod]; bulk = 'ht34-' + cod + ('-teste-' + time.strftime('%H%M%S') if teste else '')
    if not teste and os.path.exists(LOG) and any(json.loads(l).get('bulk') == bulk for l in open(LOG)): sys.exit('já enviado: ' + bulk)
    ts = templates(); manha = hora < '12:00'
    if pub == 'SEGMENTADO':
        S = {k: [] for k in ('CHECKIN', 'GRUPO', 'TUDO', 'SOCIO_CK', 'SOCIO_GR')} if teste else segmentos(manha)
        if cod in ACAO_TUDO: S[ACAO_TUDO[cod]] += S.pop('TUDO')   # 15/12: uma ação por mensagem, alternando
        if os.path.exists(os.path.expanduser('~/.local/share/ht34/GRUPO_SUSPENSO')):  # 16/12: grupo suspenso pelo WhatsApp; o link do grupo
            S['CHECKIN'] += S.pop('TUDO', []); S.pop('GRUPO', None); S.pop('SOCIO_GR', None)   # faria o SendFlow criar grupo novo (baniu o 1223). Só check-in até o grupo voltar
        elif not escolhe('TUDO', ts):  # 2 passos ainda não aprovado: check-in de manhã, grupo à tarde
            S['CHECKIN' if manha else 'GRUPO'] += S.pop('TUDO')
    else:
        S = {pub: [] if teste else publicos()[pub]}
    seg = {k: len(v) for k, v in S.items()}; alvo = sum(seg.values())
    tst = [{'nome': n, 'tel': open(D + f).read().strip(), 'base': 'teste', 'titular': 'Carlos'} for n, f in (('Marcos', 'teste_1203'), ('Arthur', 'teste_arthur'))]
    if teste:  # no teste, o 1203 e o Arthur recebem cada versão que vai sair
        for k in S: S[k] = list(tst)
    else:  # no envio, vão junto uma vez (runner desconta 2)
        S[next((k for k in S if S[k]), list(S)[0])] += tst
    TP = {k: escolhe(k, ts) if k in PUB else None for k in S}
    if cod in NOVOS:   # 15/12: mensagem nova da rodada; se ainda não aprovou, fica a antiga (anotado no registro)
        for k in S:
            nn = nome_novo(cod, k) if k in ('CHECKIN', 'GRUPO') else None
            if nn and (ts.get(nn, {}).get('status'), ts.get(nn, {}).get('category')) == ('APPROVED', 'UTILITY'): TP[k] = nn
    if cod in IND_CK:   # 16/12: copys individuais com imagem; sócio só sai com o template dele (o antigo fala em "e-mail da sua compra")
        for k in S:
            nn = ind_nome(cod, k) if k in ('CHECKIN', 'SOCIO_CK', 'GRUPO', 'SOCIO_GR') else None
            if nn and (ts.get(nn, {}).get('status'), ts.get(nn, {}).get('category')) == ('APPROVED', 'UTILITY'): TP[k] = nn
    if TP.get('SOCIO_GR') is None and 'SOCIO_GR' in S: TP['SOCIO_GR'] = escolhe('GRUPO', ts)
    for k in [k for k in S if k == 'SOCIO_CK' and not (TP.get(k) or '').startswith('ht34_ind_')]:
        print(f'{cod}: template do sócio (check-in) ainda não aprovado; {len(S[k])} sócios ficam para a próxima rodada', file=sys.stderr); S[k] = []; TP[k] = None
    for k in S:
        if S[k] and not TP[k]: sys.exit(f'{cod}: nenhum template de {k} APPROVED/UTILITY, não saiu')
    P = [dict(p, seg=k) for k in S for p in S[k]]
    if not teste: open(LOG, 'a').write(json.dumps({'bulk': bulk, 'estado': 'iniciado', 'inicio': time.strftime('%d/%m %H:%M:%S')}) + '\n')
    ok = rej = 0; ini = time.strftime('%d/%m %H:%M:%S'); rec = []
    for j in range(0, len(P), 200):
        ms = []
        for p in P[j:j + 200]:
            k = p['seg']; tpl = TP[k]
            novo = tpl.startswith(('ht34_ativ_ck_', 'ht34_ativ_gr_', 'ht34_ind_'))
            kp = {'SOCIO_CK': 'CHECKIN', 'SOCIO_GR': 'GRUPO'}.get(k, k)   # sócio usa o botão e a arte do público equivalente
            bt = ([{'type': 'URL', 'parameter': PUB['CHECKIN'][2]}, {'type': 'URL', 'parameter': PUB['GRUPO'][2]}] if k == 'TUDO'
                  else [{'type': 'URL', 'parameter': PUB[kp][2]}] if (tpl.endswith('_img2') or novo) else [])
            ph = [(p['nome'] or '').strip().split(' ')[0].title() or 'tudo bem']
            if tpl.startswith('ht34_ind_s'): ph.append(p.get('titular') or 'O titular')
            td = {'body': {'placeholders': ph}, 'buttons': bt + ([] if novo else [{'type': 'QUICK_REPLY', 'parameter': 'HT34REC_SAIR'}])}
            if 'img' in tpl: td['header'] = {'type': 'IMAGE', 'mediaUrl': URLS[PUB[kp][4]]}
            ms.append({'from': FROM, 'to': p['tel'], 'content': {'templateName': tpl, 'language': 'pt_BR', 'templateData': td}})
        for _ in range(5):
            s, r = ib('POST', '/whatsapp/1/message/template', {'bulkId': bulk, 'messages': ms})
            if s == 200: break
            time.sleep(5)
        else: print('lote falhou', j, s, str(r)[:200]); continue
        for p, m in zip(P[j:j + 200], r.get('messages', [])):
            a = m['status']['groupName'] in ('PENDING', 'DELIVERED'); ok += a; rej += not a
            rec.append([p['nome'], p['tel'], p['base'], 'aceito' if a else m['status']['name'], time.strftime('%d/%m/%Y %H:%M'), p['seg'], m.get('messageId', '')])
    with open(X + f'ativacao_{bulk}.csv', 'w', newline='') as f: csv.writer(f).writerows([['nome', 'telefone', 'base', 'recebeu', 'quando', 'tema', 'messageId']] + rec)
    reg = {'bulk': bulk, 'codigo': cod, 'publico': pub, 'template': ' + '.join(sorted({v for k, v in TP.items() if S[k]})), 'segmentos': seg, 'alvo': alvo, 'aceitos': ok, 'rejeitados': rej, 'inicio': ini, 'fim': time.strftime('%d/%m %H:%M:%S')}
    if not teste: open(LOG, 'a').write(json.dumps(reg) + '\n')
    print(json.dumps(reg)); return reg

if __name__ == '__main__':
    a = sys.argv
    if '--preparar' in a: preparar()
    if '--status' in a or '--preparar' in a:
        ts = templates()
        for n in ('ht34_pos_checkin_img2', 'ht34_pos_checkin_img1', 'ht34_ativ_grupo_img2', 'ht34_ativ_grupo_u1', 'ht34_ativ_tudo_img1'):
            print(f'{n:26} {ts.get(n, {}).get("status", "-"):10} {ts.get(n, {}).get("category", "-")}')
        P = publicos(); print({k: len(v) for k, v in P.items()}, {k: sum(p['base'] == 'sócio' for p in v) for k, v in P.items()})
        print('segmentos agora', {k: len(v) for k, v in segmentos(True).items()})
    if '--criar-novos' in a: criar_novos()
    if '--criar-individuais' in a: criar_individuais()
    if '--novos' in a:
        ts = templates()
        for cod in NOVOS:
            for k in ('CHECKIN', 'GRUPO'): n = nome_novo(cod, k); print(f'{cod} {k:8} {n:22} {ts.get(n, {}).get("status", "-"):10} {ts.get(n, {}).get("category", "-")}')
    if '--rodada' in a: rodada(a[a.index('--rodada') + 1], '--teste' in a)
