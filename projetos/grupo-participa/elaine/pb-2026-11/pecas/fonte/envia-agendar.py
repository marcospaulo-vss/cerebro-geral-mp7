"""Envia o template pb_2026_11_sv_agendar_u1 (1864, foto da Dra. Elaine) para quem comprou a Sessão e não agendou.
A lista é lida na hora da aba 'Não agendaram' da planilha PB - Agendamentos (nada de lead gravado aqui).
Uso: python3 -I envia-agendar.py --contar | --teste | --envio <pasta fora do git>"""
import json, os, re, subprocess, sys, time, urllib.request, urllib.error
IB, IK = os.environ['INFOBIP_BASE_URL'], os.environ['INFOBIP_API_KEY']; IB = IB if IB.startswith('http') else 'https://' + IB
FROM, NOME, BULK = '5521999871864', 'pb_2026_11_sv_agendar_u1', os.environ.get('BULK', 'pb-2026-11-sv-agendar')
IMG = 'https://gist.githubusercontent.com/marcospaulo-vss/e09793edc0d59dcf45f504d949a8b8b7/raw/pb_agende_sessao.jpg'
TESTE = open(os.path.expanduser('~/.config/infobip/teste_1203')).read().strip()
PLAN = '1JP8zu6sa70_coCpRda6iFRap9HPdnQXrwUS8VN8qS2Y'
PONTE = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../../../../automacao/planilha-local/planilha.py'))
H = {'Authorization': 'App ' + IK, 'Accept': 'application/json', 'Content-Type': 'application/json'}
def norm(t):
    t = re.sub(r'\D', '', str(t or '')).lstrip('0')
    if len(t) in (10, 11): t = '55' + t
    if len(t) == 12 and t.startswith('55') and t[4] in '6789': t = t[:4] + '9' + t[4:]
    return t if (len(t) == 13 and t.startswith('55') and t[4] == '9') else None
def primeiro(n):
    p = (n or '').strip().split(' ')[0].capitalize(); return p if p.isalpha() and len(p) > 1 else 'Participante'
def lista():
    r = json.loads(subprocess.run(['python3', '-I', PONTE, 'ler', PLAN, "'Não agendaram'!A2:Z400"], capture_output=True, text=True).stdout)['r']
    cab = r[0]; i = {n: k for k, n in enumerate(cab)}; out, sem = {}, 0
    for x in r[1:]:
        if not any(x): continue
        x = x + [''] * (len(cab) - len(x)); t = norm(x[i['Telefone']])
        if t: out[t] = primeiro(x[i['Nome']])
        else: sem += 1
    return out, sem
def aprovado():
    d = json.load(urllib.request.urlopen(urllib.request.Request(f'{IB}/whatsapp/2/senders/{FROM}/templates', headers=H), timeout=120))
    return [(t['status'], t['category']) for t in d['templates'] if t['name'] == NOME] == [('APPROVED', 'UTILITY')]
def enviar(tels, bulk):
    msgs = [{'from': FROM, 'to': t, 'callbackData': bulk, 'content': {'templateName': NOME, 'language': 'pt_BR', 'templateData': {'body': {'placeholders': [n]}, 'header': {'type': 'IMAGE', 'mediaUrl': IMG}}}} for t, n in tels.items()]
    d = json.loads(urllib.request.urlopen(urllib.request.Request(IB + '/whatsapp/1/message/template', data=json.dumps({'bulkId': bulk, 'messages': msgs}).encode(), method='POST', headers=H), timeout=120).read())
    st = {}
    for m in d.get('messages', []): st[m['status']['groupName']] = st.get(m['status']['groupName'], 0) + 1
    print(time.strftime('%H:%M:%S'), bulk, len(msgs), st, flush=True)
modo = sys.argv[1]
if modo == '--contar': l, s = lista(); print({'com_telefone': len(l), 'sem_telefone_valido': s}, 'aprovado:', aprovado())
elif modo == '--teste':
    if aprovado(): enviar({TESTE: 'Marcos'}, 'teste-' + BULK)
    else: print('template ainda não aprovado como Utilidade')
elif modo == '--envio':
    pasta = sys.argv[2]; os.makedirs(pasta, exist_ok=True); f = pasta + '/enviados.json'
    ja = set(json.load(open(f))) if os.path.exists(f) else set()
    if not aprovado(): sys.exit('template ainda não aprovado como Utilidade')
    l, s = lista(); sel = {t: n for t, n in l.items() if t not in ja}
    print('lista', len(l), 'sem telefone', s, 'novos', len(sel), flush=True)
    if sel: enviar(sel, BULK); json.dump(sorted(ja | set(sel)), open(f, 'w'))
