"""tipo: script · atualizado: 2026-12-17
17/12 ~10h45, ordem do Marcos ("pode enviar para os leads"): compradores e sócios pendentes que não estão em nenhum grupo
(nem no #1 suspenso, que já recebeu o aviso do grupo novo) recebem agora o convite do grupo #2.
Só grupo (check-in feito): ht34_ind_gr_img1 / ht34_ind_sgr_img1. Faltam os dois: ht34_ativ_tudo_img1 (check-in + grupo).
Botão do grupo: ht34-grupo-novo-ap (convite do #2). Uso: --teste | --envio"""
import sys, csv, time, os
__file__ = os.path.join(os.path.dirname(os.path.abspath(sys.argv[0])), 'ativacao_api.py'); A = sys.argv[1:]; sys.argv = ['x']
exec(open(__file__).read().split("if __name__ == '__main__':")[0])
GS = 'ht34-grupo-novo-ap'
L = list(csv.reader(open(os.path.expanduser('~/.local/share/ht34/susp/leads.csv'), encoding='utf-8-sig'), delimiter=';'))[1:]
em = {r[3][-8:] for r in L}
TPL = {'GRUPO': 'ht34_ind_gr_img1', 'SOCIO_GR': 'ht34_ind_sgr_img1', 'TUDO': 'ht34_ativ_tudo_img1'}
def msg(p, k):
    t = TPL[k]; ph = [(p['nome'] or '').strip().split(' ')[0].title() or 'tudo bem']
    if k == 'SOCIO_GR': ph.append(p.get('titular') or 'O titular')
    bt = [{'type': 'URL', 'parameter': PUB['CHECKIN'][2]}, {'type': 'URL', 'parameter': GS}, {'type': 'QUICK_REPLY', 'parameter': 'HT34REC_SAIR'}] if k == 'TUDO' else [{'type': 'URL', 'parameter': GS}]
    return {'from': FROM, 'to': p['tel'], 'content': {'templateName': t, 'language': 'pt_BR', 'templateData': {
        'body': {'placeholders': ph}, 'buttons': bt, 'header': {'type': 'IMAGE', 'mediaUrl': URLS['tudo_sf' if k == 'TUDO' else 'grupo_sf']}}}}
if '--teste' in A:
    tst = [{'nome': n, 'tel': open(D + f).read().strip(), 'titular': 'Carlos'} for n, f in (('Marcos', 'teste_1203'), ('Arthur', 'teste_arthur'))]
    ms = [msg(p, k) for k in TPL for p in tst]; bulk = 'ht34-grupo-leads-teste-' + time.strftime('%H%M%S')
else:
    S = segmentos(False); lst = [(p, k) for k in TPL for p in S.get(k, []) if p['tel'][-8:] not in em]
    ms = [msg(p, k) for p, k in lst]; bulk = 'ht34-grupo-leads-1712'
    print({k: sum(1 for _, x in lst if x == k) for k in TPL})
s, r = ib('POST', '/whatsapp/1/message/template', {'bulkId': bulk, 'messages': ms})
st = [m['status']['groupName'] for m in r.get('messages', [])] if isinstance(r, dict) else [r]
print(bulk, s, 'alvo', len(ms), 'aceitos', sum(x != 'REJECTED' for x in st), 'rejeitados', st.count('REJECTED'))
if '--envio' in A:
    with open(X + f'ativacao_{bulk}.csv', 'w', newline='') as f:
        csv.writer(f).writerows([['nome', 'telefone', 'segmento', 'status', 'quando']] + [[p['nome'], p['tel'], k, x, time.strftime('%d/%m %H:%M')] for (p, k), x in zip(lst, st)])
