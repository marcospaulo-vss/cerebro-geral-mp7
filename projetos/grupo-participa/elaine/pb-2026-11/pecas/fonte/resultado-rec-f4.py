"""Resultado do Faltam 4 por metade (A 18h15, B 20h30) e aviso no WhatsApp do Marcos Paulo (final 1203), pelo template de alerta.
Entrou = estava na lista salva da metade e não aparece mais como fora do grupo nas abas de recuperação (só leitura). Nenhum dado de lead é gravado.
Uso: python3 -I resultado-rec-f4.py <A|B|AB> <pasta das listas> [--enviar]"""
import json, os, re, subprocess, sys, urllib.request
modo, pasta = sys.argv[1].upper(), sys.argv[2]; enviar = '--enviar' in sys.argv
IB, IK = os.environ['INFOBIP_BASE_URL'], os.environ['INFOBIP_API_KEY']
FROM = open(os.path.expanduser('~/.config/infobip/remetente_2976')).read().strip(); TESTE = open(os.path.expanduser('~/.config/infobip/teste_1203')).read().strip()
PONTE = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../../../../automacao/planilha-local/planilha.py')); LEADS = '1UZQgSd1rd--uaaE_kyqvCoysKi5nAqfJOIpAq2uNRK0'
H = {'Authorization': 'App ' + IK, 'Accept': 'application/json', 'Content-Type': 'application/json'}
def norm(t):
    t = re.sub(r'\D', '', t or '').lstrip('0')
    if len(t) in (10, 11): t = '55' + t
    if len(t) == 12 and t.startswith('55') and t[4] in '6789': t = t[:4] + '9' + t[4:]
    return t
def fora():
    s = set()
    for nome in ('Recuperação Grupo VIP', 'Recuperação Grupo Geral'):
        v = json.loads(subprocess.run(['python3', '-I', PONTE, 'ler', LEADS, f"'{nome}'!A1:P20000"], capture_output=True, text=True, timeout=300).stdout)['r']
        c = dict(zip(v[0], range(len(v[0]))))
        s |= {norm(x[c['Telefone']]) for x in v[1:] if len(x) > c['Entrou no grupo?'] and x[c['Entrou no grupo?']] in ('Não', 'Saiu')}
    return s
def logs(bulk):
    env = ent = fal = 0; cur = ''
    while True:
        u = f'{IB}/messages-api/1/logs?sender={FROM}&bulkId={bulk}&limit=1000&useCursor=true' + (f'&cursor={cur}' if cur else '')
        d = json.load(urllib.request.urlopen(urllib.request.Request(u, headers=H), timeout=60))
        for m in d.get('results', []):
            if m.get('bulkId') != bulk: continue
            env += 1; g = (m.get('status') or {}).get('groupName')
            if g == 'DELIVERED': ent += 1
            elif g != 'PENDING': fal += 1
        cur = (d.get('cursor') or {}).get('nextCursor')
        if not cur: break
    return env, ent, fal
F = fora(); t = []
for arm in modo:
    env = ent = fal = lis = dentro = 0
    for pub in ('vip', 'geral'):
        l = json.load(open(f'{pasta}/lista_{pub}_{arm}.json')); l.pop(TESTE, None)
        lis += len(l); dentro += sum(1 for x in l if x not in F)
        e, n, f = logs(f'pb-2026-11-rec-f4-{pub}-{arm.lower()}'); env += e; ent += n; fal += f
    t.append(f'{arm}: {lis} na lista, {ent} entregues, {dentro} entraram no grupo ({dentro / max(ent, 1) * 100:.1f}% dos entregues), {fal} falhas')
tit = 'Resultado Faltam 4, ' + time_txt if (time_txt := os.environ.get('RESULTADO_QUANDO')) else 'Resultado Faltam 4'
det = ' · '.join(t)
print(tit, '|', det, flush=True)
if enviar:
    b = {'bulkId': 'pb-2026-11-alerta', 'messages': [{'from': FROM, 'to': TESTE, 'content': {'templateName': 'pb_2026_11_alerta_u1', 'language': 'pt_BR', 'templateData': {'body': {'placeholders': [tit[:200], det[:1000]]}}}}]}
    print(json.load(urllib.request.urlopen(urllib.request.Request(IB + '/whatsapp/1/message/template', data=json.dumps(b).encode(), method='POST', headers=H), timeout=60))['messages'][0]['status']['name'])
