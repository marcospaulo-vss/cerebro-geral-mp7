"""E-mail dos MQLs da calculadora em 3 lotes com A/B (lógica do Arthur 04/12): L1 já clicou, L2 só abriu, L3 demais (lotes_email.py).
Cada lote é dividido ao meio: A = assunto por pessoa (%MQL_ASSUNTO%), B = assunto fixo. Corpo = rascunho 4167 (campos por pessoa) + arte da calculadora + link do lote (Victor).
Tira inscritos do Seminário (planilha de Leads). Listas e ids fora do git em ~/.local/share/sem07-mql. Uso (raiz do repo): --listas | --teste | --agendar"""
import json, os, random, subprocess, sys, time, urllib.parse, urllib.request
sys.dont_write_bytecode = True
W = os.path.expanduser('~/.local/share/sem07-mql'); C = os.path.expanduser('~/.config/activecampaign/')
U = open(C + 'base_url').read().strip().rstrip('/'); K = open(C + 'api_key').read().strip()
S = f'{W}/email_lotes_ids.json'; I = json.load(open(S)) if os.path.exists(S) else {}
def salva(): json.dump(I, open(S, 'w'))
def v3(m, r, b=None): return json.loads(urllib.request.urlopen(urllib.request.Request(U + '/api/3/' + r, method=m, data=json.dumps(b).encode() if b else None, headers={'Api-Token': K, 'Content-Type': 'application/json'}), timeout=120).read() or b'{}')
def v1(a, d): return json.load(urllib.request.urlopen(urllib.request.Request(f'{U}/admin/api.php?api_action={a}&api_output=json', data=urllib.parse.urlencode(d).encode(), headers={'Api-Token': K}), timeout=150))
ARTE = 'https://gist.githubusercontent.com/marcospaulo-vss/3312c56862fb4a2408f438a48d522eb0/raw/sem_07_mqlcalc_api.jpg'
LINK = {'1': 'https://o.guardioesdolegado.com.br/calc-email-clicou', '2': 'https://o.guardioesdolegado.com.br/calc-email-abriu', '3': 'https://o.guardioesdolegado.com.br/calc-email-demais'}
QUANDO = {'1': None, '2': '2026-12-05 09:00:00', '3': '2026-12-05 15:00:00'}  # L1: daqui a 20 min (Brasília)
ASS = {'A': '%MQL_ASSUNTO%', 'B': 'Ficou pendente: o cálculo da herança da sua família'}
PRE = '4 itens na Calculadora, menos de 1 minuto. O resultado sai na hora.'
NOME = {'1': 'já clicou', '2': 'só abriu', '3': 'demais'}
def html(l):
    h = open(f'{W}/email_mql.html').read().replace('%MQL_LINK%', LINK[l])
    img = f'<tr><td style="padding:0 0 26px;"><a href="{LINK[l]}"><img src="{ARTE}" width="560" alt="Quanto custa a herança da sua família? Calcule em 4 itens o que a reforma muda." style="display:block;width:100%;max-width:560px;height:auto;border:0;border-radius:6px;"></a></td></tr>'
    i = h.index('</td></tr>', h.index('sem_07_logo_oficial.png')) + len('</td></tr>'); h = h[:i] + img + h[i:]
    assert 'meu Seminário' not in h and ' aula' not in h.lower() and h.count(LINK[l]) == 3; return h
def inscritos():
    r = json.loads(subprocess.run(['python3', '-I', 'automacao/planilha-local/planilha.py', 'ler', '1KV_yHcwpNgvRlCgPFVcIy6TDxj0YBCSOX0_Isq-nDAQ', 'Leads!C2:C6000'], capture_output=True, text=True).stdout)['r']
    return {x[0].strip().lower() for x in r if x}
modo = sys.argv[1]
if modo == '--listas':
    L = json.load(open(f'{W}/lotes.json')); ins = inscritos(); random.seed(4167); tot = {}
    for l in '123':
        es = [x['email'].lower() for x in L[l] if x['email'].lower() not in ins]; random.shuffle(es)
        for ab, part in (('A', es[0::2]), ('B', es[1::2])):
            k = f'L{l}{ab}'
            if k not in I:
                I[k] = int(v3('POST', 'lists', {'list': {'name': f'[sem-07-2026-12] MQL reforma · lote {l} ({NOME[l]}) · {ab}', 'stringid': f'sem-07-2026-12-mql-reforma-l{l}{ab.lower()}',
                    'sender_url': 'https://guardioesdolegado.com.br/reforma/', 'sender_reminder': 'Você recebe este e-mail porque se inscreveu em um Seminário ou live da Dra. Elaine Montenegro.'}})['list']['id']); salva()
            for i in range(0, len(part), 250):
                v3('POST', 'import/bulk_import', {'contacts': [{'email': e, 'subscribe': [{'listid': I[k]}]} for e in part[i:i+250]], 'callback': None, 'exclude_automations': True}); time.sleep(.5)
            tot[k] = len(part)
        print(f'lote {l}: {len(L[l])} na lista, {len(L[l]) - len(es)} já inscritos fora')
    I['tot'] = tot; salva(); print(tot)
elif modo in ('--teste', '--agendar'):
    for l in '123':
        for ab in 'AB':
            k = f'L{l}{ab}'; mk = f'm{k}'
            if mk not in I:
                I[mk] = v1('message_add', {'format': 'html', 'subject': ASS[ab], 'fromemail': 'apoio@advmais.com', 'fromname': 'Elaine Montenegro', 'reply2': 'apoio@advmais.com', 'priority': '3', 'charset': 'utf-8',
                    'encoding': 'quoted-printable', 'htmlconstructor': 'editor', 'html': html(l), f'p[{I[k]}]': I[k]})['id']
                v3('PUT', f'messages/{I[mk]}', {'message': {'preheader_text': PRE}}); salva()
            nome = f'[sem-07-2026-12] E-MAIL · MQL calculadora · lote {l} ({NOME[l]}) · {ab}'
            if modo == '--teste':
                if l != '1': continue
                r = v1('campaign_create', {'type': 'single', 'name': nome + ' (teste)', 'status': '0', 'public': '0', 'tracklinks': 'all', 'trackreads': '1', 'htmlunsub': '1', 'sdate': '2026-12-31 23:59:00', f'p[{I[k]}]': I[k], f'm[{I[mk]}]': '100'})
                print(k, v1('campaign_send', {'email': 'marcospaulo@advmais.com', 'campaignid': r['id'], 'messageid': I[mk], 'type': 'mime', 'action': 'test'}).get('result_message')); continue
            ck = f'c{k}'
            if ck in I: print('já agendado', k, I[ck]); continue
            q = QUANDO[l] or time.strftime('%Y-%m-%d %H:%M:00', time.localtime(time.time() + 1200))
            r = v1('campaign_create', {'type': 'single', 'name': nome, 'status': '1', 'public': '0', 'tracklinks': 'all', 'trackreads': '1', 'htmlunsub': '1', 'sdate': q, f'p[{I[k]}]': I[k], f'm[{I[mk]}]': '100'})
            I[ck] = r.get('id'); salva(); c = v3('GET', f'campaigns/{I[ck]}')['campaign']
            print(k, q, r.get('result_message'), 'status', c['status'], 'sdate', c['sdate'], flush=True); time.sleep(2)
