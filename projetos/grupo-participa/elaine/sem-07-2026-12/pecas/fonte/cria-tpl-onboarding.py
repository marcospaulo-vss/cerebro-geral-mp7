"""Templates de Utilidade do onboarding do Seminário 07/12 (Dra. Elaine), remetente 1864. Uso: python3 -I cria-tpl-onboarding.py <url-das-artes> [nome...]"""
import json, os, sys, urllib.request
IB, IK = os.environ['INFOBIP_BASE_URL'], os.environ['INFOBIP_API_KEY']
FROM = open(os.path.expanduser('~/.config/infobip/remetente_1864')).read().strip()
IMG = sys.argv[1] + '/sem_07_insc.jpg'
OI = 'Olá! Aqui é a Dra. Elaine Montenegro.\n\n'
G = ['Entrar no grupo', 'Sair']; D = ['Ver detalhes', 'Sair']
T = {
 'sem_07_2026_12_insc_u1': (IMG, G, OI + 'Aviso: a sua inscrição no meu Seminário de Estruturação Patrimonial da Família está registrada para os dias 7, 8 e 9 de dezembro, às 20h (horário de Brasília), pelo YouTube.\n\nO link de acesso é enviado somente no grupo oficial do WhatsApp. Toque em Entrar no grupo para receber o link.'),
 'sem_07_2026_12_insc_u2': (IMG, G, OI + 'Aviso: a sua inscrição no Seminário de Estruturação Patrimonial da Família está confirmada. O evento acontece nos dias 7, 8 e 9 de dezembro, às 20h (horário de Brasília).\n\nOs avisos e o acesso de cada dia são enviados no grupo oficial do WhatsApp. Toque em Entrar no grupo para receber o link.'),
 'sem_07_2026_12_insc_u3': (None, D, 'Inscrição registrada no Seminário de Estruturação Patrimonial da Família: 7, 8 e 9 de dezembro, às 20h (horário de Brasília), pelo YouTube.\n\nConfira mais informações abaixo.\n\nDra. Elaine Montenegro'),
 'sem_07_2026_12_insc_u4': (IMG, G, OI + 'Aviso: a sua inscrição no meu Seminário de Estruturação Patrimonial da Família está registrada para os dias 7, 8 e 9 de dezembro, às 19h30 (horário de Brasília), pelo YouTube.\n\nO link de acesso é enviado somente no grupo oficial do WhatsApp. Toque em Entrar no grupo para receber o link.'),
}
H = {'Authorization': 'App ' + IK, 'Content-Type': 'application/json', 'Accept': 'application/json'}
for nome, (img, bts, txt) in T.items():
    if sys.argv[2:] and nome not in sys.argv[2:]: continue
    st = {'body': {'text': txt}, 'footer': {'text': 'Para parar de receber mensagens, aperte Sair.'}, 'buttons': [{'type': 'QUICK_REPLY', 'text': b} for b in bts], 'type': 'MEDIA' if img else 'TEXT'}
    if img: st['header'] = {'format': 'IMAGE', 'example': img}
    req = urllib.request.Request(f'{IB}/whatsapp/2/senders/{FROM}/templates', data=json.dumps({'name': nome, 'language': 'pt_BR', 'category': 'UTILITY', 'structure': st}).encode(), method='POST', headers=H)
    try:
        with urllib.request.urlopen(req, timeout=60) as r: d = json.loads(r.read()); print(nome, r.status, d.get('status'), d.get('category'))
    except urllib.error.HTTPError as e: print(nome, e.code, e.read().decode()[:500])
