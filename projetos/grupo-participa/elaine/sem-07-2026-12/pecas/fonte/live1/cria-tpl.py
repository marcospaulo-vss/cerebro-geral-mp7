"""Submete à Meta (1864) os 6 templates da live 1 (u1 e reserva u2). Só com a aprovação do Marcos Paulo: sem --submeter, apenas mostra.
Botão com link variável: o destino é criado no Switchy quando o link da live existir. Uso: python3 -I cria-tpl.py [--submeter]"""
import json, os, sys, urllib.request
sys.dont_write_bytecode = True; D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D); sub = '--submeter' in sys.argv; sys.argv = ['x']; import pecas as P
IB, IK = os.environ['INFOBIP_BASE_URL'], os.environ['INFOBIP_API_KEY']; FROM = open(os.path.expanduser('~/.config/infobip/remetente_1864')).read().strip()
G = 'https://gist.githubusercontent.com/marcospaulo-vss/3312c56862fb4a2408f438a48d522eb0/raw/sem_07_live1_'; ART = {'api-15': 'hoje', 'api-16': '1hora', 'api-17': 'comecou'}
for c, (_, *ts) in P.API.items():
    for k, t in enumerate(ts, 1):
        assert '[' not in t, (c, 'falta informação no texto'); nome = f'sem_07_2026_12_live1_{ART[c]}_u{k}'
        st = {'header': {'format': 'IMAGE', 'example': G + ART[c] + '.jpg'}, 'body': {'text': t}, 'footer': {'text': 'Para parar de receber mensagens, aperte Sair.'}, 'type': 'MEDIA',
              'buttons': [{'type': 'URL', 'text': 'Abrir a live', 'url': P.BASE_URL + '{{1}}', 'example': P.BASE_URL + 'para-quem-vai-ap'}, {'type': 'QUICK_REPLY', 'text': 'Sair'}]}
        if not sub: print(nome, len(t)); continue
        r = urllib.request.Request(f'{IB}/whatsapp/2/senders/{FROM}/templates', data=json.dumps({'name': nome, 'language': 'pt_BR', 'category': 'UTILITY', 'structure': st}).encode(), method='POST', headers={'Authorization': 'App ' + IK, 'Content-Type': 'application/json', 'Accept': 'application/json'})
        try: d = json.load(urllib.request.urlopen(r, timeout=60)); print(nome, d.get('status'), d.get('category'))
        except urllib.error.HTTPError as e: print(nome, e.code, e.read().decode()[:400])
