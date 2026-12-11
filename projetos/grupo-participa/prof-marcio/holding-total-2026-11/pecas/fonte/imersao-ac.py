"""HT33, Imersão (20 a 22/11): base única do evento no ActiveCampaign (ordem dele, 19/11 17h).
Lê a aba Aptos da planilha de leads da imersão (1abAlJdgI5AGYMPeZ5LGTnnwNqGfoH8_6lvO7SikDaa4) na hora; nada de lead é gravado aqui.
Cria (ou acha) a lista "[holding-total-2026-11] IMERSÃO · participantes" e importa todos com a tag holding-total-2026-11-imersao.
Uso: python3 -I imersao-ac.py lista | importar | contar"""
import json, os, re, subprocess, sys, urllib.error, urllib.parse, urllib.request
H = os.path.expanduser
U = open(H('~/.config/activecampaign/base_url')).read().strip(); K = open(H('~/.config/activecampaign/api_key')).read().strip()
LEADS = '1abAlJdgI5AGYMPeZ5LGTnnwNqGfoH8_6lvO7SikDaa4'
PONTE = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../../../../automacao/planilha-local/planilha.py'))
NOME_LISTA = '[holding-total-2026-11] IMERSÃO · participantes'
TAG = 'holding-total-2026-11-imersao'

def v3(metodo, path, body=None):
    req = urllib.request.Request(f'{U}/api/3/{path}', data=json.dumps(body).encode() if body is not None else None, method=metodo,
                                 headers={'Api-Token': K, 'Content-Type': 'application/json'})
    return json.load(urllib.request.urlopen(req, timeout=120))

def aptos():
    r = json.loads(subprocess.run(['python3', '-I', PONTE, 'ler', LEADS, 'Aptos!A1:D2000'], capture_output=True, text=True).stdout)['r']
    out = {}
    for x in r[1:]:
        x = (x + [''] * 4)[:4]
        e = str(x[2]).strip().lower()
        if re.fullmatch(r'[^@\s]+@[^@\s]+\.[a-z]{2,}', e): out.setdefault(e, (str(x[1]).strip(), str(x[3]).strip()))
        elif e: print('email inválido descartado (linha', r.index(x) + 1, ')', flush=True)
    return out

def lista():
    ls = v3('GET', 'lists?' + urllib.parse.urlencode({'filters[name]': NOME_LISTA}))['lists']
    if ls: return ls[0]['id']
    return v3('POST', 'lists', {'list': {'name': NOME_LISTA, 'stringid': 'holding-total-2026-11-imersao', 'sender_url': 'https://holdingtotal.com.br',
                                         'sender_reminder': 'Você está recebendo porque está inscrito na Imersão Holding Total.'}})['list']['id']

if __name__ == '__main__':
    modo = sys.argv[1]
    lid = lista()
    if modo == 'lista': print(json.dumps({'lista': lid})); sys.exit()
    if modo == 'contar':
        print(json.dumps({'lista': lid, 'ativos': v3('GET', f'contacts?listid={lid}&status=1&limit=1')['meta']['total']})); sys.exit()
    base = aptos(); ids = []
    cs = [{'email': e, 'first_name': n.split(' ')[0].capitalize() if n else '', 'last_name': ' '.join(n.split(' ')[1:]).title(),
           'phone': t, 'tags': [TAG], 'subscribe': [{'listid': lid}]} for e, (n, t) in base.items()]
    ini = int(sys.argv[2]) if len(sys.argv) > 2 else 0
    for i in range(ini, len(cs), 250):
        lote = cs[i:i + 250]
        for _ in range(10):
            try: r = v3('POST', 'import/bulk_import', {'contacts': lote, 'callback': None}); break
            except urllib.error.HTTPError as e:
                corpo = json.loads(e.read().decode()); fr = corpo.get('failureReasons', [])
                ruins = {f['contact'] for f in fr if isinstance(f, dict) and 'contact' in f}
                if not ruins: print(json.dumps({'bloco': i // 250 + 1, 'erro': corpo}), flush=True); r = {}; break
                print(json.dumps({'bloco': i // 250 + 1, 'recusados_pelo_ac': len(ruins)}), flush=True)
                lote = [c for k, c in enumerate(lote) if k not in ruins]
        ids.append(r.get('batchId')); print(json.dumps({'bloco': i // 250 + 1, 'contatos': len(cs[i:i + 250]), 'r': r.get('success', r)}), flush=True)
    print(json.dumps({'lista': lid, 'enviados_para_importar': len(cs), 'lotes': ids}))
