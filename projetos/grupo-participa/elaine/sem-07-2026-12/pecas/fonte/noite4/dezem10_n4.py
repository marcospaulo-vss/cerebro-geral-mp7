"""tipo: script · atualizado: 2026-12-10
10 em 10 durante a transmissão do Dia 4 (replay 19h30, KLq6m5bflKA), ordem do Marcos 18h05 ("organiza até o de 10 em 10, o da Elaine também").
Só texto, entre as peças já agendadas (19:27, 19:57, 20:27, 20:57): 19:39, 19:48, 20:09, 20:18, 20:39, 20:48. Textos no tom das peças aprovadas do artefato do replay.
Públicos: grupos do Seminário (0541, -g), antigos da Elaine (0541, -ga), antigos do Prof. Marcio (1410, LHJP, -gm).
  --links | --teste | --agendar     Registro ~/.local/share/sem-07/n4-10em10.json"""
import json, os, sys, time, urllib.request
sys.dont_write_bytecode = True; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); sys.path.insert(0, H + '/..')
import envio as E
sys.argv = [sys.argv[0], 'x'] + sys.argv[1:]
import proposta as PR
REGF = E.LS + 'n4-10em10.json'; R = json.load(open(REGF)) if os.path.exists(REGF) else {}
def salva(): json.dump(R, open(REGF, 'w'), indent=1)
C1410, LHJP = '2a8oyMqu4Gd99qnPSEnw', 'LHJPvvC17tbOtjqc7za4'
D = [  # hora, slug, texto Elaine (atuais e antigos), texto Marcio
 ('19:39', 'ao-vivo-agora-n4', '*Estou ao vivo agora.* Se você não assistiu ontem, é agora que você vê o caminho para a sua família passar longe do inventário.\n\n👉 Entre agora: {}\n\n💬 Ao entrar, escreva CHEGUEI no chat.',
  'A Dra. Elaine está ao vivo agora, no último encontro do Seminário: {}'),
 ('19:48', 'traga-a-sua-duvida-n4', '*Traga a sua dúvida.* Hoje eu estou respondendo ao vivo as perguntas de quem está comigo na transmissão.\n\n👉 {}\n\n💬 Escreva a sua dúvida no chat, do jeito que ela vier.',
  'A Dra. Elaine está respondendo ao vivo as dúvidas sobre o patrimônio da família. Ainda dá tempo de entrar: {}'),
 ('20:09', 'chame-quem-decide-n4', '*Chame quem decide com você.* Se o seu marido, a sua esposa ou os seus filhos ainda não viram, coloque a transmissão para eles agora.\n\n👉 {}',
  'O encontro da Dra. Elaine continua no ar. Se tem alguém da família que decide com você, assistam juntos: {}'),
 ('20:18', 'ainda-estou-ao-vivo-n4', '*Ainda estou ao vivo.* A parte em que eu mostro como saber se a solução cabe na sua família ainda vai chegar.\n\n👉 Entre agora: {}',
  'A Dra. Elaine ainda está ao vivo, e a parte mais importante do encontro ainda vai chegar: {}'),
 ('20:39', 'parte-mais-importante-n4', '*Estamos na parte mais importante de hoje.* É aqui que o que eu mostrei vira um passo concreto para a sua família.\n\n👉 {}',
  'O encontro da Dra. Elaine está na parte mais importante agora: {}'),
 ('20:48', 'minutos-finais-n4', '*Estamos chegando ao fim.* Se você não conseguiu entrar até agora, entre nos minutos finais.\n\n👉 {}',
  'O encontro da Dra. Elaine está nos minutos finais. Ainda dá tempo de entrar: {}'),
]
LK = R.setdefault('links', {})
def lk(s): return E.L(s) if LK.get(s) else 'https://youtube.com/live/KLq6m5bflKA'
def m(t, s): return [{'type': 'extendedTextMessage', 'message': {'text': t.format(lk(s))}}]
a = sys.argv[2:]
if '--links' in a:
    WH = {'Api-Authorization': open(os.path.expanduser('~/.config/switchy/api_key')).read().strip(), 'Content-Type': 'application/json', 'User-Agent': 'mensageria'}
    for h, b, te, tm in D:
        for k in ('g', 'ga', 'gm'):
            s = f'{b}-{k}'
            if LK.get(s): continue
            bd = {'link': {'domain': E.DOM, 'id': s, 'url': f'https://www.youtube.com/watch?v=KLq6m5bflKA&utm_source=sendflow&utm_medium={"grupo" if k == "g" else "grupo-antigo"}&utm_campaign=sem-07-2026-12&utm_content={s}', 'title': f'sem-07 · dia 4 · 10 em 10 · {s}', 'tags': ['sem-07-2026-12', 'cpl-4']}}
            try: urllib.request.urlopen(urllib.request.Request('https://api.switchy.io/v1/links/create', json.dumps(bd).encode(), WH), timeout=60).read(); LK[s] = 1; print('ok', s)
            except Exception as e: print(s, e)
            salva(); time.sleep(.4)
if '--teste' in a:
    t = [{'type': 'extendedTextMessage', 'message': {'text': '*TESTE · Seminário Dia 4 · 10 em 10 durante a transmissão* (19:39, 19:48, 20:09, 20:18, 20:39, 20:48)\nCada horário: texto dos grupos do Seminário e antigos da Elaine (0541) e, embaixo, o dos antigos do Prof. Marcio (1410).'}}]
    for h, b, te, tm in D: t += [{'type': 'extendedTextMessage', 'message': {'text': f'— {h} · Seminário e antigos da Elaine —\n\n' + te.format(lk(b + '-g')) + f'\n\n— {h} · antigos do Prof. Marcio —\n\n' + tm.format(lk(b + '-gm'))}}]
    R['teste'] = E.envio(E.CONT, E.CONT_G, t, lento=False); salva(); print('teste', R['teste'])
if '--agendar' in a:
    pl = PR.plano_elaine()
    for h, b, te, tm in D:
        if not E.futuro(h, 2): print(h, 'perto demais'); continue
        if f'{b}-sem' not in R: R[f'{b}-sem'] = E.envio(E.REL, E.GRUPOS, m(te, b + '-g'), E.iso(h)); salva(); print(h, 'sem', R[f'{b}-sem'], flush=True); time.sleep(4)
        for rel, gids in pl.items():
            k = f'{b}-ela-{rel}'
            if k in R: continue
            bd = {'releaseId': rel, 'accountsFrom': 'accounts', 'accounts': [E.C0541], 'to': {'type': 'groups', 'ids': gids}, 'data': {'messages': m(te, b + '-ga')}, 'scheduledTo': E.iso(h),
                  'options': {'shippingSpeed': 'custom', 'customShippingSpeed': {'min': 15, 'max': 30}, 'customChunkSize': 20, 'customChunkIntervalRange': {'min': 1, 'max': 2}}}
            R[k] = E.sf('actions/send-messages', bd).get('id'); salva(); print(h, k[-25:], R[k], flush=True); time.sleep(4)
        k = f'{b}-mar-1410'
        if k not in R:
            bd = {'releaseId': LHJP, 'accountsFrom': 'accounts', 'accounts': [C1410], 'to': {'type': 'release', 'ids': [LHJP]}, 'data': {'messages': m(tm, b + '-gm')}, 'scheduledTo': E.iso(h),
                  'options': {'shippingSpeed': 'custom', 'customShippingSpeed': {'min': 30, 'max': 50}}}
            R[k] = E.sf('actions/send-messages', bd).get('id'); salva(); print(h, k, R[k], flush=True); time.sleep(4)
