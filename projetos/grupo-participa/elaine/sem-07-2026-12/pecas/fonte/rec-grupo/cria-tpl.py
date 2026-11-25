"""Recuperação do grupo #1 (suspenso em 25/11 17h26). Submete os 2 templates à Meta (1864), Utilidade. Uso: python3 -I cria-tpl.py [--submeter|--ver]"""
import json, os, sys, urllib.request, urllib.error
IB, IK = os.environ['INFOBIP_BASE_URL'], os.environ['INFOBIP_API_KEY']; FROM = open(os.path.expanduser('~/.config/infobip/remetente_1864')).read().strip(); H = {'Authorization': 'App ' + IK, 'Content-Type': 'application/json', 'Accept': 'application/json'}
IMG = 'https://gist.githubusercontent.com/marcospaulo-vss/3312c56862fb4a2408f438a48d522eb0/raw/sem_07_grupo_novo.jpg'; B = 'https://o.guardioesdolegado.com.br/'
T = {'u1': 'Aqui é a Dra. Elaine Montenegro. O grupo do WhatsApp em que você entrou caiu e não recebe mais os meus avisos.\n\nO grupo novo já está aberto. Entre agora: fora dele, o link dos encontros não chega até você.\n\nDepois de entrar, abra a live de hoje, às 19h30, no YouTube.',
     'u2': 'Atualização sobre a sua participação: o grupo do WhatsApp do meu Seminário em que você estava caiu e foi trocado por um novo.\n\nPara continuar recebendo o link de acesso, confirme a sua entrada no grupo novo pelo primeiro botão.\n\nA live de hoje, às 19h30, está no segundo botão.\n\nDra. Elaine Montenegro'}
if __name__ == '__main__':
    if '--ver' in sys.argv:
        for t in json.load(urllib.request.urlopen(urllib.request.Request(f'{IB}/whatsapp/2/senders/{FROM}/templates', headers=H), timeout=60))['templates']:
            if t['name'].startswith('sem_07_2026_12_grupo_novo_u'): print(t['name'], t['status'], t['category'])
        sys.exit()
    for k, t in T.items():
        nome = f'sem_07_2026_12_grupo_novo_{k}'
        st = {'header': {'format': 'IMAGE', 'example': IMG}, 'body': {'text': t}, 'footer': {'text': 'Para parar de receber mensagens, aperte Sair.'}, 'type': 'MEDIA', 'buttons': [{'type': 'URL', 'text': 'Entrar no grupo novo', 'url': B + '{{1}}', 'example': B + 'grupo-novo-ap'}, {'type': 'URL', 'text': 'Abrir a live de hoje', 'url': B + '{{1}}', 'example': B + 'live-de-hoje-ap'}, {'type': 'QUICK_REPLY', 'text': 'Sair'}]}
        if '--submeter' not in sys.argv: print(nome, len(t)); continue
        try: d = json.load(urllib.request.urlopen(urllib.request.Request(f'{IB}/whatsapp/2/senders/{FROM}/templates', data=json.dumps({'name': nome, 'language': 'pt_BR', 'category': 'UTILITY', 'structure': st}).encode(), method='POST', headers=H), timeout=60)); print(nome, d.get('status'), d.get('category'))
        except urllib.error.HTTPError as e: print(nome, e.code, e.read().decode()[:400])
