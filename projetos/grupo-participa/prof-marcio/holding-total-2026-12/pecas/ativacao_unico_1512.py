"""tipo: script · atualizado: 2026-12-15
Disparo único de 15/12 à tarde (ordem do Marcos 14h5x): quem não fez o check-in recebe o vídeo do check-in (holding_total_2026_12_onb_video_u2,
vídeo de onboarding com o passo a passo da área de membros); quem não entrou no grupo recebe a mensagem do grupo com o link
(ht34_ativ_grupo_img2). Quem falta as duas coisas recebe as duas. Público lido na hora (ativacao_api.segmentos).
Uso: python3 -I ativacao_unico_1512.py --teste | --envio   (lista de quem recebeu: ~/.local/share/ht34/unico_1512_<bulk>.csv)"""
import csv, json, os, sys, time
B = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, B); sys.dont_write_bytecode = True
import ativacao_api as A, cria_tpl_onboarding as O
X = os.path.expanduser('~/.local/share/ht34/'); REG = X + 'unico_1512.json'
def nome(p): return (p['nome'] or '').strip().split(' ')[0].title() or 'tudo bem'
def msg_video(p): return {'from': A.FROM, 'to': p['tel'], 'content': {'templateName': O.NOME, 'language': 'pt_BR', 'templateData': {
    'body': {'placeholders': [nome(p)]}, 'header': {'type': 'VIDEO', 'mediaUrl': O.VIDEO}, 'buttons': [{'type': 'QUICK_REPLY', 'parameter': 'HT34ONB_JA_FIZ'}]}}}
def msg_grupo(p): return {'from': A.FROM, 'to': p['tel'], 'content': {'templateName': 'ht34_ativ_grupo_img2', 'language': 'pt_BR', 'templateData': {
    'body': {'placeholders': [nome(p)]}, 'header': {'type': 'IMAGE', 'mediaUrl': A.URLS[A.PUB['GRUPO'][4]]},
    'buttons': [{'type': 'URL', 'parameter': A.PUB['GRUPO'][2]}, {'type': 'QUICK_REPLY', 'parameter': 'HT34REC_SAIR'}]}}}
teste = '--teste' in sys.argv
rg = json.load(open(REG)) if os.path.exists(REG) else {}
if not teste and rg.get('envio'): sys.exit('já enviado: ' + json.dumps(rg))
ts = A.templates()
for n in (O.NOME, 'ht34_ativ_grupo_img2'):
    assert (ts[n]['status'], ts[n]['category']) == ('APPROVED', 'UTILITY'), n
if teste:
    T = [{'nome': n, 'tel': open(A.D + f).read().strip()} for n, f in (('Marcos', 'teste_1203'), ('Arthur', 'teste_arthur'))]; CK, GR = T, T
else:
    S = A.segmentos(False); CK = S['CHECKIN'] + S['TUDO']; GR = S['GRUPO'] + S['TUDO']
out = {}
for rot, lista, fm in (('video-checkin', CK, msg_video), ('grupo', GR, msg_grupo)):
    bulk = f'ht34-unico-1512-{rot}' + ('-teste-' + time.strftime('%H%M%S') if teste else '')
    if not lista: out[rot] = {'bulk': bulk, 'alvo': 0}; continue
    s, r = A.ib('POST', '/whatsapp/1/message/template', {'bulkId': bulk, 'messages': [fm(p) for p in lista]})
    ok = sum(m['status']['groupName'] in ('PENDING', 'DELIVERED') for m in r.get('messages', [])) if s == 200 else 0
    out[rot] = {'bulk': bulk, 'alvo': len(lista), 'aceitos': ok, 'http': s}
    if not teste:
        with open(X + f'unico_1512_{bulk}.csv', 'w', newline='') as f:
            csv.writer(f).writerows([['nome', 'telefone', 'base', 'recebeu', 'quando', 'tema']] + [[p['nome'], p['tel'], p.get('base', ''), 'aceito', time.strftime('%d/%m/%Y %H:%M'), rot] for p in lista])
if not teste: json.dump({'envio': time.strftime('%H:%M:%S'), **out}, open(REG, 'w'))
print(json.dumps(out))
