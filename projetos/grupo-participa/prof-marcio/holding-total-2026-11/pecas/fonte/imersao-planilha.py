"""HT33, Imersão (20 a 22/11): põe a planilha [HT 33] DISPAROS (1ZeHW9ej...) no padrão da MENSAGERIA do HT33/PB (ordem dele, 19/11 18h).
Copia as abas-modelo da [holding-total-2026-11] MENSAGERIA (API, E-MAIL, GRUPO, LIGAÇÃO, NOTAS, CONFIG, LISTAS, TEMPLATES; SMS sai da LIGAÇÃO),
zera o miolo e grava as peças da imersão por dia (véspera, Dia 1, Dia 2, Dia 3), colunas A–W. Nada do que estava programado sai:
as abas antigas ficam com o prefixo "ANTIGA · " e as linhas, status da equipe e links de copy vêm delas (backup no scratchpad antes).
Uso: python3 -I imersao-planilha.py <pasta-do-backup>"""
import json, os, re, subprocess, sys, urllib.request
N = '1ZeHW9ej1cjTbAtru_rmhYkSLValBkZ8db1Lj7R222UM'; M = '1z8TQ50Kv2KgT8aH_fbNBwzWPfBSErAclUk2i6l37UZg'
PONTE = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../../../../automacao/planilha-local/planilha.py'))
BK = sys.argv[1]
def pl(*a):
    r = subprocess.run(['python3', '-I', PONTE, *a], capture_output=True, text=True); o = json.loads(r.stdout or '{}')
    if not o.get('ok'): raise RuntimeError(f'{a[:3]} → {r.stdout[:300]}')
    return o['r']
def old(n): return json.load(open(f'{BK}/v_{n}.json'))['r'], json.load(open(f'{BK}/f_{n}.json'))['r']

COLS = 23
SEC = [('V', '🟢 0 · VÉSPERA · quinta 19/11', '#38761D'), ('1', '🔵 1 · DIA 1 · sexta 20/11 · sala às 9h, início às 10h', '#1C4587'),
       ('2', '🟡 2 · DIA 2 · sábado 21/11 · sala às 9h, tira-dúvidas às 10h', '#B45F06'), ('3', '🔴 3 · DIA 3 · domingo 22/11 · sala às 9h, tira-dúvidas às 10h', '#990000')]
DIA = {'19/11/2026': 'V', '20/11/2026': '1', '21/11/2026': '2', '22/11/2026': '3'}
HDR = {'K': ['ENVIADOS', 'ENTREGUES', '% ENTREGA', 'ABERTOS', '% ABERTURA', 'CLIQUES', '% CLIQUE', 'FALHAS', '% FALHAS'],
       'L': ['ENVIADAS', 'ATENDIDAS', '% ATEND.', 'OUVIRAM INTEIRO', '% OUVIU', 'CLIQUES', '% CLIQUE', 'FALHAS', '% FALHAS']}
def header(kind): return ['ETAPA', 'DATA', 'HORÁRIO', 'PEÇA / CAMPANHA', 'LINK', 'PÚBLICO / LISTA', 'COPY', 'HORÁRIO REAL', 'TESTE', 'STATUS'] + HDR[kind] + ['PREVISTOS', 'CUSTO PREVISTO (R$)', 'CUSTO REAL (R$)', 'TEMPLATE / ARQUIVO / ASSUNTO']

PITCH = 'pitch: só com ordem dele (oferta, preço e link a confirmar)'
MOMENTO = 'sai no momento do evento (ele avisa)'
OBV = 'holdingtotal.obv.io'; SUP = 'o.holdingtotal.com.br/suporte_ht'

def linhas(aba, cod):
    v, f = old(aba); out = []
    for i, (a, b) in enumerate(zip(v, f)):
        if i == 0 or not a[0]: continue
        copia = b[2] if b[2].startswith('=') else a[2]
        out.append({'data': a[0], 'hora': a[1], 'nome': a[2].strip(), 'copy': copia, 'st': a[3].strip(), 'resto': a[4:], 'f': b})
    return out

def monta(aba_nova, aba_velha, kind, prefixo, publico, previsto, custo_un, extra):
    corpo, regras, r = [], [], 5
    itens = linhas(aba_velha, prefixo)
    for sid, titulo, cor in SEC:
        sel = [x for x in itens if DIA.get(x['data']) == sid]
        if not sel: continue
        corpo.append([titulo] + [''] * (COLS - 1)); regras.append({'r': f'A{r}:W{r}', 'fundo': cor, 'cor': '#FFFFFF', 'negrito': True, 'tam': 11}); r += 1
        corpo.append(header(kind)); regras.append({'r': f'A{r}:W{r}', 'fundo': '#D9D9D9', 'negrito': True, 'quebra': True, 'v': 'middle'}); r += 1
        ini = r
        for k, x in enumerate(sel, 1):
            cod = f'{prefixo}-{"V" if sid == "V" else "D" + sid}-{k:02d}'
            st, obs = extra(x)
            row = [cod, x['data'], x['hora'], x['nome'], obs.get('link', ''), publico, x['copy'], obs.get('real', ''), obs.get('teste', ''), st] + [''] * 9 + [obs.get('prev', previsto), obs.get('custo', f'{previsto * custo_un:.2f}'.replace('.', ',') if custo_un and isinstance(previsto, int) else ''), obs.get('custo_real', ''), obs.get('tpl', '')]
            for kk, vv in obs.get('met', {}).items(): row[10 + kk] = vv
            corpo.append(row); r += 1
        regras.append({'r': f'A{ini}:W{r - 1}', 'fundo': '#FFFFFF', 'quebra': True, 'v': 'middle', 'borda': '#B7B7B7'})
        corpo.append([''] * COLS); r += 1
    return corpo, regras

def st_padrao(x, tem_pitch=False, momento=False):
    s = x['st'] or (x['resto'][0].strip() if x['resto'] and x['resto'][0].strip() in ('PARA REVISÃO', 'AJUSTANDO', 'APROVADA', 'AGENDADA', 'ENVIADA') else '')
    base = 'PROGRAMADO' + (f' · {s}' if s else '')
    if tem_pitch: base += f' · {PITCH}'
    if momento: base += f' · {MOMENTO}'
    return base

def tem_hora(h): return bool(re.match(r'^\d{1,2}h', h.strip()))
PITCH_EMAIL = {'[HT] Dia 02 - Disparo 4 - E-mail', 'Fim do Dia 2', '[HT] Dia 03 - Disparo 1 - E-mail'}
PITCH_GRUPO = {'[HT] Dia 02 - Disparo 8', '[HT] Dia 02 - Disparo 9', '[HT] Dia 03 - Disparo 1', '[HT] Dia 03 - Disparo 3', '[HT] Dia 03 - Disparo 3.1', '[HT] Dia 03 - Disparo 4'}
PRINT = {'[HT] Dia 01 - Disparo 5', '[HT] Dia 01 - Disparo 9'}

def ac_metricas(cid):
    H = os.path.expanduser; U = open(H('~/.config/activecampaign/base_url')).read().strip(); K = open(H('~/.config/activecampaign/api_key')).read().strip()
    c = json.load(urllib.request.urlopen(urllib.request.Request(f'{U}/api/3/campaigns/{cid}', headers={'Api-Token': K}), timeout=60))['campaign']
    return c

def ex_email(x):
    if x['data'] == '19/11/2026':
        try: c = ac_metricas(3954); env = c.get('send_amt') or ''; ab = c.get('uniqueopens') or ''; cl = c.get('uniquelinkclicks') or ''
        except Exception: env = ab = cl = ''
        return 'ENVIADO', {'link': f'{OBV} · {SUP}', 'real': '17h36', 'teste': 'OK 17h34 (marcospaulo@advmais.com)', 'tpl': 'AC 3954 · Assunto: Prepare-se para o Holding Total - Nosso Evento Transformador Começa Amanhã!',
                           'met': {0: str(env), 3: str(ab), 5: str(cl)}, 'prev': 599}
    nome = x['nome']
    link = OBV + (' · hm.nivelouro.com.br (venda HT32)' if nome in PITCH_EMAIL else ' · secretaria (trocar por suporte_ht)')
    return st_padrao(x, nome in PITCH_EMAIL, not tem_hora(x['hora'])), {'link': link}

def ex_grupo(x):
    if x['data'] == '19/11/2026':
        return 'ENVIADO', {'link': f'{OBV} · {SUP}', 'real': '17h33', 'teste': 'OK 17h33 (Contingência, pelo 6933)', 'tpl': 'texto · SendFlow, lento, sem marcar todos', 'prev': '2 grupos', 'met': {0: '2 grupos'}}
    nome = x['nome']; s = st_padrao(x, nome in PITCH_GRUPO, not tem_hora(x['hora']))
    if nome in PRINT: s += ' · precisa do print da tela'
    return s, {'link': OBV + (' · hm.nivelouro.com.br (venda HT32)' if nome in PITCH_GRUPO else ''), 'prev': '2 grupos'}

def ex_api(x):
    if x['data'] == '19/11/2026':
        return 'ENVIADO', {'link': f'botões: {OBV} · {SUP}', 'real': '17h56', 'teste': 'OK 17h54 (1203)', 'tpl': 'ht33_imersao_vespera_u (Utilidade, aprovado 17h54) · bulk ht33-imersao-vespera', 'prev': 630, 'custo': '50,40', 'met': {0: '630'}}
    nome = x['nome']; pit = 'pós pitch' in nome.lower() or nome == 'Sala aberta - Dia 3'
    sem_doc = not x['copy'].startswith('=')
    s = st_padrao(x, pit) + (' · sem copy (doc não existe)' if sem_doc else '') + ' · template a criar em Utilidade'
    return s, {'link': OBV}

def ex_sms(x):
    if x['data'] == '19/11/2026': return 'NÃO ENVIADO (sem ferramenta de SMS conectada; aguarda por onde enviar)', {'link': OBV}
    return st_padrao(x) + ' · sem ferramenta de SMS conectada', {'link': OBV}

def ex_lig(x): return st_padrao(x) + ' · áudio de 2024, conferir se cita horário', {'tpl': x['nome']}

ABAS = [('API', 'API', 'K', 'IM-API', 'Aptos da planilha de leads da imersão · 629 telefones (sem SAIR) · 7946', 629, 0.08, ex_api,
         '📱 API · WhatsApp Infobip · 7946 · Imersão Online Holding Total (20 a 22/11)', 'Como ler: uma seção por dia, em ordem de horário. Só para os aptos da planilha de leads da imersão. Templates em Utilidade, teste no 1203 antes de cada envio.'),
        ('E-MAIL', 'E-mail', 'K', 'IM-EMAIL', 'Lista AC 731 · [holding-total-2026-11] IMERSÃO · participantes (tag holding-total-2026-11-imersao) · 599 ativos', 599, 0, ex_email,
         '📧 E-MAIL · ActiveCampaign · Imersão Online Holding Total (20 a 22/11)', 'Como ler: remetente Prof. Marcio Carvalho de Sá (contato@advmais.com), só a lista 731 da imersão. Teste para marcospaulo@advmais.com antes de cada envio.'),
        ('GRUPO', 'WhatsApp', 'K', 'IM-GRUPO', 'Grupos dos participantes (2: 298 + 15) · SendFlow campanha KFHgyVwFyMlb8avQxDfj · pelo 6933', '2 grupos', 0, ex_grupo,
         '📲 GRUPOS · SendFlow · Imersão Online Holding Total (20 a 22/11)', 'Como ler: mensagens nos 2 grupos dos participantes, pelo 6933 (3994 e 2536 banidos), lento, sem marcar todos. Teste no Contingência antes.'),
        ('SMS', 'SMS', 'L', 'IM-SMS', 'Aptos da planilha de leads da imersão · 634 telefones', 634, 0, ex_sms,
         '✉️ SMS · Imersão Online Holding Total (20 a 22/11)', 'Como ler: SMS para os aptos. Ferramenta de envio a definir.'),
        ('LIGAÇÃO', 'Ligação', 'L', 'IM-LIG', 'Aptos da planilha de leads da imersão · 634 telefones', 634, 0.1472, ex_lig,
         '📞 LIGAÇÃO · Imersão Online Holding Total (20 a 22/11)', 'Como ler: ligação gravada para os aptos. Áudios do HT32 (2024).')]

if __name__ == '__main__':
    existentes = {a['nome'] for a in pl('abas', N)}
    for _, velha, *_ in ABAS:
        if velha in existentes: pl('renomear_aba', N, velha, f'ANTIGA · {velha}')
    for nova, velha, kind, pref, pub, prev, cu, ex, t1, t2 in ABAS:
        pl('copiar_aba', N, M, 'LIGAÇÃO' if nova == 'SMS' else nova, nova)
        pl('formatar', N, nova, json.dumps({'zerar': 'A4:W300'})); pl('limpar', N, f'{nova}!A1:X300')
        corpo, regras = monta(nova, f'{velha}', kind, pref, pub, prev, cu, ex)
        fim = 4 + len(corpo)
        pl('gravar', N, f'{nova}!A1:W3', json.dumps([[t1] + [''] * 22, [t2] + [''] * 22,
            [f'="Enviados: "&TEXT(SUM(K5:K{fim});"#,##0")&" · custo previsto: R$ "&TEXT(SUM(U5:U{fim});"#,##0.00")&" · custo real: R$ "&TEXT(SUM(V5:V{fim});"#,##0.00")'] + [''] * 22]))
        pl('gravar', N, f'{nova}!A5:W{fim}', json.dumps(corpo))
        pl('formatar', N, nova, json.dumps({'regras': [{'r': 'A1:W1', 'negrito': True, 'tam': 14}, {'r': 'A2:W2', 'quebra': False}, {'r': 'A3:W3', 'negrito': True}] + regras, 'congelar': 0}))
        print(nova, 'linhas', len(corpo), flush=True)
