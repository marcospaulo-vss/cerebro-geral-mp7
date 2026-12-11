"""tipo: script · atualizado: 2026-12-10
Depoimentos de clientes (cortes do Matheus Vasconcellos, Slack 10/12), texto do artefato do replay aprovado pelo Arthur. Vídeo com play (720x960).
16h21 Angela · 17h09 Tiago (pai) · 17h27 Neida · 18h03 Vanda · 18h39 Zoia (antes da live, link da live) · 22h42 Tiago (conselho, link /sv).
Mesmos públicos: grupos do Seminário (0541), 47 antigos Elaine (0541), 114 antigos Prof. Marcio (6247). Nenhum texto usa o nome do cliente.
  --links | --teste | --agendar     Registro ~/.local/share/sem-07/n4-dep.json; vídeos em ~/.local/share/sem-07/dep/urls.json"""
import json, os, sys, time, urllib.request
sys.dont_write_bytecode = True; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); sys.path.insert(0, H + '/..')
import envio as E
sys.argv = [sys.argv[0], 'x'] + sys.argv[1:]
REGF = E.LS + 'n4-dep.json'; R = json.load(open(REGF)) if os.path.exists(REGF) else {}
def salva(): json.dump(R, open(REGF, 'w'), indent=1)
VU = json.load(open(E.LS + 'dep/urls.json'))
YT = 'https://www.youtube.com/watch?v=KLq6m5bflKA'; SV = 'https://guardioesdolegado.com.br/sv/'
AV = '\n\n_Resultados individuais. Não são promessa de resultado._'
# (hora, vídeo, slug-base, oferta?, texto Elaine (atuais e antigos), texto Marcio)
D = [
 ('16:21', '03', 'mente-tranquila-n4', False,
  'Uma cliente nossa contou como se sente depois de organizar tudo: "agora que finalizou a minha mente está super tranquila e eu sei que se eu partir a qualquer momento, os meus filhos não vão ter dor de cabeça, não vão ter problema."\n\nÉ essa tranquilidade que eu quero para a sua família. Às 19h30, eu te mostro como: {}' + AV,
  'Uma cliente do escritório da Dra. Elaine contou como se sente depois de organizar tudo: "agora que finalizou a minha mente está super tranquila e eu sei que se eu partir a qualquer momento, os meus filhos não vão ter dor de cabeça, não vão ter problema."\n\nÉ essa tranquilidade que a Dra. Elaine quer para a sua família. Às 19h30, ela mostra como: {}' + AV),
 ('17:09', '01', 'pai-dorme-tranquilo-n4', False,
  'Um cliente nosso fala do pai, que organizou o patrimônio da família em vida: "Eu acho que meu pai hoje dorme mais tranquilo, sabendo que esse processo foi deixado desembaraçado. Eu acho que ele tinha muito medo de deixar a gente pra trás com problemas a serem resolvidos."\n\nHoje, às 19h30, vou abrir uma nova oportunidade para você assistir ao encontro em que eu mostro esse caminho.\n\n{}' + AV,
  'Um cliente do escritório da Dra. Elaine fala do pai, que organizou o patrimônio da família em vida: "Eu acho que meu pai hoje dorme mais tranquilo, sabendo que esse processo foi deixado desembaraçado. Eu acho que ele tinha muito medo de deixar a gente pra trás com problemas a serem resolvidos."\n\nHoje, às 19h30, a Dra. Elaine vai abrir uma nova oportunidade para assistir ao encontro em que mostra esse caminho.\n\n{}' + AV),
 ('17:27', '04', 'receio-e-alivio-n4', False,
  'Para quem tem receio de mexer no que levou a vida inteira para construir, ouça essa cliente: "A gente tem um certo receio, afinal de contas, é o meu patrimônio e a minha vida toda. Mas finalmente eu senti um grande alívio."\n\nEsse alívio vem de saber que está tudo no lugar. Às 19h30, eu te mostro o caminho: {}' + AV,
  'Para quem tem receio de mexer no que levou a vida inteira para construir, ouça essa cliente do escritório da Dra. Elaine: "A gente tem um certo receio, afinal de contas, é o meu patrimônio e a minha vida toda. Mas finalmente eu senti um grande alívio."\n\nEsse alívio vem de saber que está tudo no lugar. Às 19h30, a Dra. Elaine mostra o caminho: {}' + AV),
 ('18:03', '05', 'casinha-e-carro-n4', False,
  'Se você acha que o seu patrimônio é pequeno demais para isso, ouça o que essa cliente diz: "às vezes as pessoas pensam: só tem uma casinha, um carro, não importa", e ela conta por que concluiu que vale para patrimônio "grande, médio, pequeno".\n\nNão é o tamanho do patrimônio que decide, é o que acontece com ele depois. Às 19h30, eu te mostro: {}' + AV,
  'Se você acha que o seu patrimônio é pequeno demais para isso, ouça o que essa cliente do escritório da Dra. Elaine diz: "às vezes as pessoas pensam: só tem uma casinha, um carro, não importa", e ela conta por que concluiu que vale para patrimônio "grande, médio, pequeno".\n\nNão é o tamanho do patrimônio que decide, é o que acontece com ele depois. Às 19h30, a Dra. Elaine mostra: {}' + AV),
 ('18:39', '02', 'nove-anos-de-inventario-n4', False,
  'Se você acha que na sua família não vai ter briga, ouça essa cliente: "Éramos três herdeiras, com todas de acordo na divisão de bens. Nós levamos nove anos para concluir o inventário e no final, depois de nove anos, o juiz ainda quis colocar os bens em comunhão."\n\nHoje, às 19h30, vou abrir uma nova oportunidade para você assistir ao encontro em que eu mostro esse caminho.\n\n{}' + AV,
  'Se você acha que na sua família não vai ter briga, ouça essa cliente do escritório da Dra. Elaine: "Éramos três herdeiras, com todas de acordo na divisão de bens. Nós levamos nove anos para concluir o inventário e no final, depois de nove anos, o juiz ainda quis colocar os bens em comunhão."\n\nHoje, às 19h30, a Dra. Elaine vai abrir uma nova oportunidade para assistir ao encontro em que mostra esse caminho.\n\n{}' + AV),
 ('22:42', '06', 'conselho-a-um-amigo-n4', True,
  'Perguntamos a um cliente que conselho ele daria a um amigo que está adiando essa decisão, e a resposta foi esta: "Às vezes ele adia por um sentimento de custo, mas na verdade o que ele está perdendo, não fazendo, costuma ser muito maior."\n\nAté as 23h59 de hoje, a Sessão de Viabilidade sai por *R$ 1.497*.\n\n{}' + AV,
  'Um cliente do escritório da Dra. Elaine deixou um conselho para quem está adiando: "Às vezes ele adia por um sentimento de custo, mas na verdade o que ele está perdendo, não fazendo, costuma ser muito maior."\n\nAté as 23h59 de hoje, a Sessão de Viabilidade da Dra. Elaine sai por R$ 1.497: {}' + AV),
]
def m(v, t, s): return [{'type': 'videoMessage', 'message': {'video': {'url': VU[v]}, 'caption': t.format(E.L(s))}}]
a = sys.argv[2:]
if '--links' in a:
    WH = {'Api-Authorization': open(os.path.expanduser('~/.config/switchy/api_key')).read().strip(), 'Content-Type': 'application/json', 'User-Agent': 'mensageria'}
    for h, v, b, of, te, tm in D:
        for k in ('g', 'ga', 'gm'):
            s = f'{b}-{k}'; med = 'grupo' if k == 'g' else 'grupo-antigo'; base = SV + '?' if of else YT + '&'
            bd = {'link': {'domain': E.DOM, 'id': s, 'url': f'{base}utm_source=sendflow&utm_medium={med}&utm_campaign=sem-07-2026-12&utm_content={s}', 'title': f'sem-07 · dia 4 · depoimento · {s}', 'tags': ['sem-07-2026-12', 'cpl-4']}}
            try: urllib.request.urlopen(urllib.request.Request('https://api.switchy.io/v1/links/create', json.dumps(bd).encode(), WH), timeout=60).read(); print('ok', s)
            except Exception as e: print(s, e)
            time.sleep(.5)
if '--teste' in a:
    t = [{'type': 'extendedTextMessage', 'message': {'text': '*TESTE · depoimentos · Dia 4*\nVersão Elaine (atuais e antigos) e, depois do traço, a do Prof. Marcio.'}}]
    for h, v, b, of, te, tm in D:
        t += [{'type': 'extendedTextMessage', 'message': {'text': f'— {h} —'}}] + m(v, te, b + '-g') + m(v, tm, b + '-gm')
    R['teste'] = E.envio(E.CONT, E.CONT_G, t, lento=False); salva(); print('teste', R['teste'])
if '--agendar' in a:
    import proposta as PR
    pl = PR.plano_elaine()
    for h, v, b, of, te, tm in D:
        if not E.futuro(h, 4): print(h, 'perto demais'); continue
        if f'{b}-sem' not in R: R[f'{b}-sem'] = E.envio(E.REL, E.GRUPOS, m(v, te, b + '-g'), E.iso(h)); salva(); print(b, 'sem', R[f'{b}-sem'], flush=True); time.sleep(4)
        for rel, gids in pl.items():
            k = f'{b}-ela-{rel}'
            if k in R: continue
            bd = {'releaseId': rel, 'accountsFrom': 'accounts', 'accounts': [E.C0541], 'to': {'type': 'groups', 'ids': gids}, 'data': {'messages': m(v, te, b + '-ga')}, 'scheduledTo': E.iso(h),
                  'options': {'shippingSpeed': 'custom', 'customShippingSpeed': {'min': 15, 'max': 30}, 'customChunkSize': 20, 'customChunkIntervalRange': {'min': 1, 'max': 2}}}
            R[k] = E.sf('actions/send-messages', bd).get('id'); salva(); print(k, R[k], flush=True); time.sleep(4)
        for rel in ['Aza66b4GAbVYCmkUn36d', 'LHJPvvC17tbOtjqc7za4']:
            k = f'{b}-mar-{rel}'
            if k in R: continue
            bd = {'releaseId': rel, 'accountsFrom': 'accounts', 'accounts': ['vVoude95IiyDikOvb9fI'], 'to': {'type': 'release', 'ids': [rel]}, 'data': {'messages': m(v, tm, b + '-gm')}, 'scheduledTo': E.iso(h),
                  'options': {'shippingSpeed': 'custom', 'customShippingSpeed': {'min': 30, 'max': 50}}}
            R[k] = E.sf('actions/send-messages', bd).get('id'); salva(); print(k, R[k], flush=True); time.sleep(5)
