"""tipo: script · atualizado: 2026-12-12
Lista de e-mail do encerramento: inscritos da lista 732 menos compradores (aba "vendas aprovadas" da planilha do Matheus, cruzada na hora).
Cria a lista "[sem-07-2026-12] ENCERRAMENTO · inscritos sem compra" no AC e copia os ativos da 732 que não compraram.
Rodar de novo antes de cada e-mail: tira (status 2 só nesta lista) quem comprou depois e soma inscritos novos da 732.
Dado de lead só no AC; aqui só IDs e contagens em ~/.local/share/sem-07/enc-lista.json."""
import json, os, sys, subprocess, urllib.request, time
sys.dont_write_bytecode = True
LS = os.path.expanduser('~/.local/share/sem-07/'); REG = LS + 'enc-lista.json'; R = json.load(open(REG)) if os.path.exists(REG) else {}
RAIZ = '/Users/admcsm/orca/cerebro-geral-mp7'; PL = '1DhCDXMHg2dT7AL5KAO7yXD2VbrmaS_qtvvUT8ecKsaw'
C = os.path.expanduser('~/.config/activecampaign/'); U = open(C + 'base_url').read().strip().rstrip('/'); K = open(C + 'api_key').read().strip()
def v3(m, rr, b=None):
    for t in range(4):
        try: return json.loads(urllib.request.urlopen(urllib.request.Request(U + '/api/3/' + rr, method=m, data=json.dumps(b).encode() if b else None, headers={'Api-Token': K, 'Content-Type': 'application/json'}), timeout=60).read())
        except Exception as e: err = e; time.sleep(3 + 5 * t)
    raise err
def ler(rng): return json.loads(subprocess.run(['python3', '-I', RAIZ + '/automacao/planilha-local/planilha.py', 'ler', PL, rng], capture_output=True, text=True, cwd=RAIZ).stdout)['r']
comp = {r[0].strip().lower() for r in ler("'vendas aprovadas'!D2:D3000") if r and r[0] and '@' in r[0]}
def membros(lid):
    out, off = {}, 0
    while True:
        x = v3('GET', f'contacts?listid={lid}&status=1&limit=100&offset={off}')['contacts']
        for c in x: out[c['email'].strip().lower()] = c['id']
        if len(x) < 100: return out
        off += 100
base = membros(732)
L = R.setdefault('lista_enc', {})
if 'id' not in L:
    l = v3('POST', 'lists', {'list': {'name': '[sem-07-2026-12] ENCERRAMENTO · inscritos sem compra', 'stringid': 'sem-07-encerramento-sem-compra', 'sender_url': 'https://guardioesdolegado.com.br', 'sender_reminder': 'Você se inscreveu no Seminário de Estruturação Patrimonial.'}})
    L['id'] = l['list']['id']
lid = L['id']; ja = membros(lid)
add = [cid for em, cid in base.items() if em not in comp and em not in ja]
tira = [cid for em, cid in ja.items() if em in comp]
for cid in add: v3('POST', 'contactLists', {'contactList': {'list': lid, 'contact': cid, 'status': 1}})
for cid in tira: v3('POST', 'contactLists', {'contactList': {'list': lid, 'contact': cid, 'status': 2}})
L.update({'base_732': len(base), 'compradores': len(comp), 'compradores_na_732': len([e for e in base if e in comp]), 'adicionados': L.get('adicionados', 0) + len(add), 'tirados': L.get('tirados', 0) + len(tira),
          'ativos': len(ja) + len(add) - len(tira), 'atualizado': time.strftime('%d/%m %H:%M')})
json.dump(R, open(REG, 'w'), indent=1, ensure_ascii=False); print(json.dumps(L, ensure_ascii=False))
