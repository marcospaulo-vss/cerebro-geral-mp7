"""tipo: script · atualizado: 2026-12-10
Link da transmissão do Dia 4 (KLq6m5bflKA, enviado pelo Marcos Paulo às 15h). Os textos dos grupos atuais G072–G078 tinham sido agendados sem link
("sai no próximo aviso"). Este script cria um link Switchy por peça (-g → YouTube), cancela as ações antigas (teste + envio) e reagenda com o link.
  --links | --reagendar      Registro: ~/.local/share/sem-07/n4-envio.json (chave grupo, campo antes = ações canceladas)"""
import json, os, sys, time, urllib.request, urllib.error
sys.dont_write_bytecode = True; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); sys.path.insert(0, H + '/..')
arg = sys.argv[1]; sys.argv = ['x']
import envio as E, pecas as P
YT = 'https://www.youtube.com/watch?v=KLq6m5bflKA'
SL = {'G072': 'assista-em-familia-n4-g', 'G073': 'daqui-a-pouco-hoje-n4-g', 'G074': 'a-sala-abriu-n4-g', 'G076': 'comecou-agora-n4-g', 'G077': 'ainda-da-tempo-hoje-n4-g', 'G078': 'patrimonio-pequeno-serve-n4-g'}
WK = open(os.path.expanduser('~/.config/switchy/api_key')).read().strip(); WH = {'Api-Authorization': WK, 'Content-Type': 'application/json', 'User-Agent': 'mensageria'}
if arg == '--links':
    for g, s in SL.items():
        b = {'link': {'domain': E.DOM, 'id': s, 'url': f'{YT}&utm_source=sendflow&utm_medium=grupo&utm_campaign=sem-07-2026-12&utm_content={s}', 'title': f'sem-07 · dia 4 · {g} · grupo', 'tags': ['sem-07-2026-12', 'cpl-4']}}
        try: urllib.request.urlopen(urllib.request.Request('https://api.switchy.io/v1/links/create', json.dumps(b).encode(), WH), timeout=60).read(); print('ok', s)
        except urllib.error.HTTPError as e: print(s, e.code, e.read().decode()[:120])
        time.sleep(.6)
elif arg == '--reagendar':
    R = E.R
    for g, s in SL.items():
        h = P.GRUPO[g][0]; x = R['grupo'].get(g, {})
        if x.get('live'): print(g, 'já'); continue
        if not E.futuro(h, 8): print(g, 'perto demais, ficou como estava'); continue
        velhas = [a for a in (x.get('teste'), x.get('envio')) if a]  # já canceladas pelo MCP às 15h06
        s = E.LIVE[g][1]; m = E.msgs(g); assert E.L(s) in m[0]['message']['caption'] and 'próximo aviso' not in m[0]['message']['caption'], g
        c = 'canceladas antes pelo MCP'
        t = E.envio(E.CONT, E.CONT_G, [{'type': 'extendedTextMessage', 'message': {'text': f'— TESTE {h} · grupos do Seminário · com link da live · sai em 5 min —'}}] + m, E.iso(h, 5), lento=False); time.sleep(4)
        n = E.envio(E.REL, E.GRUPOS, m, E.iso(h))
        R['grupo'][g] = {'hora': h, 'teste': t, 'envio': n, 'live': E.L(s), 'antes': velhas}; E.salva(); print(g, R['grupo'][g], c, flush=True); time.sleep(4)
