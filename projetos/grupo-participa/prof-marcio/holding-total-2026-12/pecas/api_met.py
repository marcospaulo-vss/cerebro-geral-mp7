"""tipo: script · atualizado: 2026-12-08
API do Meteórico da base (Onda 3 HT34) para a lista que ele passou (planilha 1FkeGzwW…, aba Telefone válido: 15.353 números,
salva em ~/.local/share/ht34/api_met.json, fora do git). Templates de Utilidade de cria_tpl_met.py, botão sndflw.com/l/holding-2027-ap.
1203 e Arthur recebem junto. Só sai se o template estiver APPROVED/UTILITY. Nunca reenvia: bulk conferido no log api_met.jsonl.
Uso: python3 -I api_met.py --peca convite|video2|video3|fecha_qui|fecha_sex --enviar"""
import json, os, sys, time, urllib.request, urllib.error
D = os.path.expanduser('~/.config/infobip/'); K = open(D + 'api_key').read().strip(); FROM = open(D + 'remetente_7946').read().strip()
IB = 'https://8k6q23.api-us.infobip.com'; X = os.path.expanduser('~/.local/share/ht34/'); LOG = X + 'api_met.jsonl'
PECA = sys.argv[sys.argv.index('--peca') + 1] if '--peca' in sys.argv else 'convite'
TPL = 'holding_total_2026_12_met_' + {'fecha_qui': 'fecha_u2', 'fecha_sex': 'fecha_u2'}.get(PECA, PECA + '_u1'); BULK = 'ht34-api-met-' + PECA
def req(m, p, b=None):
    r = urllib.request.Request(IB + p, data=json.dumps(b).encode() if b else None, method=m, headers={'Authorization': 'App ' + K, 'Content-Type': 'application/json', 'Accept': 'application/json'})
    try: return 200, json.loads(urllib.request.urlopen(r, timeout=120).read())
    except urllib.error.HTTPError as e: return e.code, e.read().decode()[:300]
if __name__ == '__main__' and '--enviar' in sys.argv:
    if os.path.exists(LOG) and any(json.loads(l).get('bulk') == BULK for l in open(LOG)): sys.exit('já enviado: ' + BULK)
    s, T = req('GET', f'/whatsapp/2/senders/{FROM}/templates'); t = {x['name']: x for x in T['templates']}.get(TPL, {})
    if (t.get('status'), t.get('category')) != ('APPROVED', 'UTILITY'): sys.exit(f'template não está APPROVED/UTILITY: {t.get("status")} {t.get("category")}')
    P = json.load(open(X + 'api_met.json')); extra = [('Marcos', open(D + 'teste_1203').read().strip()), ('Arthur', open(D + 'teste_arthur').read().strip())]
    tels = {p['tel'] for p in P}; P = P + [{'nome': n, 'tel': t, 'base': 'teste'} for n, t in extra if t not in tels]
    ok = rej = 0; ini = time.strftime('%d/%m %H:%M:%S')
    open(LOG, 'a').write(json.dumps({'bulk': BULK, 'estado': 'iniciado', 'inicio': ini}) + '\n')  # trava antes do 1º lote
    for i in range(0, len(P), 500):
        ms = [{'from': FROM, 'to': p['tel'], 'content': {'templateName': TPL, 'language': 'pt_BR', 'templateData': {
            'body': {'placeholders': [(p['nome'] or '').strip().split(' ')[0].title() or 'tudo bem']}}}} for p in P[i:i + 500]]
        for _ in range(5):
            s, r = req('POST', '/whatsapp/1/message/template', {'bulkId': BULK, 'messages': ms})
            if s == 200: break
            time.sleep(5)
        else: print('lote falhou', i, s, str(r)[:200]); continue
        for m in r.get('messages', []):
            if m['status']['groupName'] in ('PENDING', 'DELIVERED'): ok += 1
            else: rej += 1
        time.sleep(1)
    reg = {'bulk': BULK, 'template': TPL, 'aceitos': ok, 'rejeitados': rej, 'total': len(P), 'inicio': ini, 'fim': time.strftime('%d/%m %H:%M:%S')}
    open(LOG, 'a').write(json.dumps(reg) + '\n'); print(json.dumps(reg))
