"""tipo: script · atualizado: 2026-12-10
Vídeo-convite da Dra. Elaine (45 s, recapitular e tirar dúvidas às 19h30), 16h03, texto do artefato do replay (aprovado pelo Arthur).
Grupos do Seminário (0541), 47 antigos da Elaine (0541 por GID), 114 antigos do Prof. Marcio (6247). Link próprio por canal → live.
  --links | --teste | --agendar     Registro ~/.local/share/sem-07/n4-recado.json"""
import json, os, sys, time, urllib.request
sys.dont_write_bytecode = True; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); sys.path.insert(0, H + '/..')
import envio as E
sys.argv = [sys.argv[0], 'x'] + sys.argv[1:]  # proposta.py lê argv[1]
REGF = E.LS + 'n4-recado.json'; R = json.load(open(REGF)) if os.path.exists(REGF) else {}
def salva(): json.dump(R, open(REGF, 'w'), indent=1)
VID = 'https://storage.sendflow.pro/temp/sendapi-uploads/Aio89bRO1kRK04YffONkJaYGWe73/2a03bb39-e980-44d4-8820-082d87e85dfe/sem07_n4_recado_elaine.mp4'
YT = 'https://www.youtube.com/watch?v=KLq6m5bflKA'; HORA = '16:03'
S = {'g': 'recado-da-elaine-n4-g', 'ga': 'recado-da-elaine-n4-ga', 'gm': 'recado-da-elaine-n4-gm'}
ELA = 'Guardião do legado, ficou alguma dúvida sobre o que eu mostrei nos últimos dias? Hoje, às 19h30, eu vou recapitular tudo e responder as dúvidas que surgirem. Dê o play e já anote a sua: {}'
MAR = '*Aviso aos participantes deste grupo*\n\nA Dra. Elaine Montenegro fez este recado em vídeo: hoje, às 19h30, ela vai recapitular o Seminário de Estruturação Patrimonial da Família e responder as dúvidas de quem participar: {}'
def m(t, k): return [{'type': 'videoMessage', 'message': {'video': {'url': VID}, 'caption': t.format(E.L(S[k]))}}]
a = sys.argv[2:]
if '--links' in a:
    WH = {'Api-Authorization': open(os.path.expanduser('~/.config/switchy/api_key')).read().strip(), 'Content-Type': 'application/json', 'User-Agent': 'mensageria'}
    for k, s in S.items():
        med = 'grupo' if k == 'g' else 'grupo-antigo'
        b = {'link': {'domain': E.DOM, 'id': s, 'url': f'{YT}&utm_source=sendflow&utm_medium={med}&utm_campaign=sem-07-2026-12&utm_content={s}', 'title': f'sem-07 · dia 4 · recado Elaine · {s}', 'tags': ['sem-07-2026-12', 'cpl-4']}}
        try: urllib.request.urlopen(urllib.request.Request('https://api.switchy.io/v1/links/create', json.dumps(b).encode(), WH), timeout=60).read(); print('ok', E.L(s))
        except Exception as e: print(s, e)
        time.sleep(.6)
if '--teste' in a:
    t = [{'type': 'extendedTextMessage', 'message': {'text': '*TESTE · vídeo da Elaine · 16h03*\n1) grupos do Seminário e antigos da Elaine  2) antigos do Prof. Marcio'}}] + m(ELA, 'g') + m(MAR, 'gm')
    R['teste'] = E.envio(E.CONT, E.CONT_G, t, lento=False); salva(); print('teste', R['teste'])
if '--agendar' in a:
    import proposta as PR
    if 'sem' not in R: R['sem'] = E.envio(E.REL, E.GRUPOS, m(ELA, 'g'), E.iso(HORA)); salva(); print('sem', R['sem']); time.sleep(4)
    for rel, gids in PR.plano_elaine().items():
        k = 'ela-' + rel
        if k in R: continue
        bd = {'releaseId': rel, 'accountsFrom': 'accounts', 'accounts': [E.C0541], 'to': {'type': 'groups', 'ids': gids}, 'data': {'messages': m(ELA, 'ga')}, 'scheduledTo': E.iso(HORA),
              'options': {'shippingSpeed': 'custom', 'customShippingSpeed': {'min': 15, 'max': 30}, 'customChunkSize': 20, 'customChunkIntervalRange': {'min': 1, 'max': 2}}}
        R[k] = {'grupos': len(gids), 'acao': E.sf('actions/send-messages', bd).get('id')}; salva(); print(k, R[k]); time.sleep(4)
    for rel in ['Aza66b4GAbVYCmkUn36d', 'LHJPvvC17tbOtjqc7za4']:
        k = 'mar-' + rel
        if k in R: continue
        bd = {'releaseId': rel, 'accountsFrom': 'accounts', 'accounts': ['vVoude95IiyDikOvb9fI'], 'to': {'type': 'release', 'ids': [rel]}, 'data': {'messages': m(MAR, 'gm')}, 'scheduledTo': E.iso(HORA),
              'options': {'shippingSpeed': 'custom', 'customShippingSpeed': {'min': 30, 'max': 50}}}
        R[k] = {'acao': E.sf('actions/send-messages', bd).get('id')}; salva(); print(k, R[k]); time.sleep(5)
