"""sms-01 (S010): recuperação por SMS para quem está fora do grupo e nunca recebeu API (etapa "Não receberam a API" do painel).
Monta o CSV para subir à mão na LigueLead (sem API): nome e telefone. Mesma regra do painel (agrega.js): grupo pelo fim do número,
API = alguma entrega ENTREGUE ou LIDA. Tira quem apertou Sair, equipe, teste e o 1203. Só lê; não envia nada.
O CSV tem dado de lead: sai em ~/Downloads/sem-07-sms (fora do git). Rodar da raiz do repo: python3 -I .../sms/lista_sms01.py"""
import csv, json, os, re, subprocess, urllib.request
ler = lambda f: open(os.path.expanduser(f)).read().strip()
NK, TESTE = ler('~/.config/n8n/api_key'), re.sub(r'\D', '', ler('~/.config/infobip/teste_1203'))
def norm(t):
    t = re.sub(r'\D', '', str(t or '')).lstrip('0')
    if len(t) in (10, 11): t = '55' + t
    if len(t) == 12 and t.startswith('55') and t[4] in '6789': t = t[:4] + '9' + t[4:]
    return t
def tabela(i):
    o, c = [], ''
    while True:
        d = json.load(urllib.request.urlopen(urllib.request.Request(f'https://n8n.grupoparticipa.app.br/api/v1/data-tables/{i}/rows?limit=250' + (f'&cursor={c}' if c else ''), headers={'X-N8N-API-KEY': NK}), timeout=90))
        o += d['data']; c = d.get('nextCursor')
        if not c: return o
f8 = lambda t: re.sub(r'\D', '', str(t or ''))[-8:]
leads = json.loads(subprocess.run(['python3', '-I', 'automacao/planilha-local/planilha.py', 'ler', '1KV_yHcwpNgvRlCgPFVcIy6TDxj0YBCSOX0_Isq-nDAQ', 'Leads!A2:L3000'], capture_output=True, text=True).stdout)['r']
ond = {}
for x in sorted(tabela('96lANiELSLkkpP7O'), key=lambda x: x['quando']): ond[f8(x['telefone'])] = x['evento'] == 'ENTROU'
api = {f8(x['telefone']) for x in tabela('xjbrpGTAUXlRHHh5') if x['status'] in ('ENTREGUE', 'LIDA')}
sai = {f8(x['telefone']) for x in tabela('932K3I6K72cv8HFO')}
eq = {f8(x) for x in json.loads([x for x in tabela('5pmeWE93C18XDlhE') if x['chave'] == 'equipe'][0]['valor'])}
out, vistos = [], set()
for l in leads:
    if not any(l) or len(l) < 4: continue
    t, k = norm(l[3]), f8(l[3])
    if len(k) < 8 or k in vistos or str(l[1]).lower().startswith('teste') or k == TESTE[-8:]: continue
    vistos.add(k)
    if ond.get(k) or k in api or k in sai or k in eq: continue
    out.append([' '.join(str(l[1]).split()[:2]).title(), t])
pasta = os.path.expanduser('~/Downloads/sem-07-sms'); os.makedirs(pasta, exist_ok=True)
arq = pasta + '/sms-01-nao-receberam-api.csv'
with open(arq, 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['nome', 'telefone']); w.writerows(out)
print(f'{len(out)} pessoas · inscritos {len(vistos)} · {arq}')
print('validos (13 digitos, celular):', sum(1 for _, t in out if len(t) == 13 and t[4] == '9'), '· outros:', sum(1 for _, t in out if not (len(t) == 13 and t[4] == '9')))
