"""Libera quem já passou pelas recuperações do ActiveCampaign para receber de novo na próxima edição.

tipo: ferramenta
atualizado: 2026-12-14

Problema: as recuperações (abandono, aguardando, boleto/pix, cancelada, pop-up) disparam quando a tag entra.
Quem já tem a tag não dispara de novo, e muita gente fica parada na "espera de 1 ano" do fim da automação.
Este script, para cada etapa, pega quem está com a tag há mais de 7 dias: tira a pessoa da automação
(se ainda estiver dentro) e remove a tag. Assim, no próximo carrinho, a tag entra de novo e a recuperação sai.

Não mexe em tags de compra (Compra Aprovada, Reembolsada etc.) nem no Acelera (gatilho de uma vez só).
Não grava dado de lead: só imprime contagens.

Uso: python3 -I liberar_recuperacoes.py            (só conta)
     python3 -I liberar_recuperacoes.py aplicar    (aplica)
O mesmo roda todo dia no n8n (workflow "[geral] AC · liberar recuperações após 7 dias").
"""
import json, os, sys, time, urllib.request, datetime

APLICAR = len(sys.argv) > 1 and sys.argv[1] == 'aplicar'
DIAS = 7
# automação -> tags do gatilho (só etapas de recuperação ligadas)
ETAPAS = {304: [247], 305: [243], 306: [244], 566: [721], 567: [722, 723], 312: [235], 316: [239], 317: [238],
          404: [355], 347: [305], 348: [309], 351: [306], 352: [307], 423: [410], 355: [255], 356: [359], 357: [362], 358: [360]}
d = os.path.expanduser('~/.config/activecampaign/')
K = open(d + 'api_key').read().strip(); U = open(d + 'base_url').read().strip().rstrip('/') + '/api/3/'

def ac(m, r):
    for t in range(5):
        try:
            q = urllib.request.Request(U + r, method=m, headers={'Api-Token': K})
            b = urllib.request.urlopen(q, timeout=60).read()
            time.sleep(0.22)
            return json.loads(b) if b else {}
        except urllib.error.HTTPError as e:
            if e.code == 429 or e.code >= 500: time.sleep(3 * (t + 1)); continue
            if e.code == 404: return {}
            raise
    raise RuntimeError('erro persistente do AC')

limite = datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(days=DIAS)
def velho(s): return datetime.datetime.fromisoformat(s) < limite

total = {'tags': 0, 'saidas': 0}
for aut, tags in ETAPAS.items():
    tag_set = {str(t) for t in tags}; n_tag = n_out = 0
    for tg in tags:
        off = 0
        while True:
            cs = ac('GET', f'contacts?tagid={tg}&limit=100&offset={off}').get('contacts', [])
            if not cs: break
            removidos_pagina = 0
            for c in cs:
                cts = [x for x in ac('GET', f"contacts/{c['id']}/contactTags").get('contactTags', []) if x['tag'] in tag_set]
                antigos = [x for x in cts if velho(x['cdate'])]
                if not antigos: continue
                for ca in ac('GET', f"contacts/{c['id']}/contactAutomations").get('contactAutomations', []):
                    if str(ca.get('seriesid') or ca.get('automation')) == str(aut) and ca['status'] == '1':
                        n_out += 1
                        if APLICAR: ac('DELETE', f"contactAutomations/{ca['id']}")
                for x in antigos:
                    n_tag += 1
                    if APLICAR: ac('DELETE', f"contactTags/{x['id']}"); removidos_pagina += 1
            off += 100 - removidos_pagina if APLICAR else 100
            if len(cs) < 100: break
    total['tags'] += n_tag; total['saidas'] += n_out
    print(aut, 'tags removidas' if APLICAR else 'tags a remover', n_tag, '| saem da automação', n_out, flush=True)
print('TOTAL', total, 'APLICADO' if APLICAR else '(só contagem)')
