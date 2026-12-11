"""tipo: script · atualizado: 2026-12-11
Dia 5 (11/12): mensagens de 10 em 10 minutos nos grupos atuais durante o encontro no Zoom (pedido do Marcos 11/12 ~17h).
Depois do Z06 (17:09): 17:18, 17:27, 17:39, 17:48, 17:57 (múltiplo de 3 anterior). GIF do Z05/Z06 alternado, link Switchy próprio por peça
apontando para o Zoom (URL do Zoom fora do git, em ~/.local/share/sem-07/zoom_url.txt). Só grupos atuais (0541); antigos não.
  links     cria os links no Switchy
  mostrar   manda as peças em ordem no Contingência
  agendar   agenda teste 5 min antes no Contingência + envio nos 4 grupos atuais
Registro em ~/.local/share/sem-07/n5-envio.json, chave 'aovivo10'."""
import json, os, sys, time, subprocess
sys.dont_write_bytecode = True; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import envio as E
E.C0541 = 'peZRMKfq0y2dnscMCJ9Q'  # 17h03: o 0541 caiu; tudo pelo 1223 (o 2536 que ele pediu está banido no SendFlow)
ZOOM = open(os.path.expanduser('~/.local/share/sem-07/zoom_url.txt')).read().strip()
L = lambda s: f'https://o.guardioesdolegado.com.br/{s}'
PECAS = [
 ('Z08', '17:18', 'z05', 'zoom-ao-vivo-agora-g', "*Eu estou ao vivo no Zoom agora.*\n"
  "Estou respondendo, uma por uma, as dúvidas sobre tudo o que eu mostrei no Seminário e sobre o caso de cada pessoa.\n\n"
  "👉 Entre agora pelo link: {L}\n\n💬 Escreva a sua pergunta no chat do Zoom."),
 ('Z09', '17:27', 'z06', 'zoom-chegou-agora-g', "*Chegou agora? Ainda dá tempo de entrar.*\n"
  "O encontro está acontecendo neste momento e a sala segue aberta para você.\n\n"
  "👉 Entre pelo link: {L}\n\n💬 Deixe no chat a sua cidade e a sua dúvida."),
 ('Z10', '17:39', 'z05', 'zoom-sua-pergunta-g', "*A sua pergunta pode ser a próxima que eu respondo.*\n"
  "Holding, inventário, testamento, a sua família: pode perguntar sobre qualquer assunto.\n\n"
  "👉 Entre agora: {L}\n\n💬 Escreva a pergunta no chat assim que entrar."),
 ('Z11', '17:48', 'z06', 'zoom-uma-por-uma-g', "*Eu continuo no Zoom, respondendo as perguntas.*\n"
  "Se ficou alguma dúvida das noites do Seminário, este é o momento de tirar.\n\n"
  "👉 Entre pelo link: {L}\n\n💬 A sua pergunta vai no chat."),
 ('Z12', '17:57', 'z05', 'zoom-entre-agora-g', "*Ainda estou ao vivo no Zoom.*\n"
  "Se você ainda não entrou, entre agora e traga a sua dúvida. Eu quero te ouvir.\n\n"
  "👉 Entre pelo link: {L}\n\n💬 Escreva no chat a sua pergunta."),
]
def msg(gif, txt, slug): return [{'type': 'videoMessage', 'message': {'video': {'url': E.M[f'sem_07_n5_{gif}.mp4']}, 'gifPlayback': True, 'caption': txt.replace('{L}', L(slug))}}]
a = sys.argv[1:]
if 'links' in a:
    K = open(os.path.expanduser('~/.config/switchy/api_key')).read().strip()
    for i, h, g, slug, t in PECAS:
        b = json.dumps({'link': {'url': ZOOM, 'domain': 'o.guardioesdolegado.com.br', 'id': slug, 'title': f'sem-07 · dia 5 zoom · {slug}'}})
        r = subprocess.run(['curl', '-s', '-X', 'POST', 'https://api.switchy.io/v1/links/create', '-H', 'Api-Authorization: ' + K, '-H', 'Content-Type: application/json', '-d', b], capture_output=True, text=True).stdout
        print(i, slug, ('"id":"' + slug + '"') in r.replace(' ', '') or r[:150])
if 'mostrar' in a:  # não usar 'previa': o envio.py também lê sys.argv ao importar
    m = [{'type': 'extendedTextMessage', 'message': {'text': '— PRÉVIA · Dia 5 · mensagens de 10 em 10 min durante o Zoom (grupos atuais) —'}}]
    for i, h, g, slug, t in PECAS:
        x = msg(g, t, slug)[0]; x['message']['caption'] = f'[PRÉVIA · {i} · {h} · grupos atuais]\n\n' + x['message']['caption']; m.append(x)
    print('previa', E.envio(E.CONT, E.CONT_G, m, opt={'shippingSpeed': 'custom', 'customShippingSpeed': {'min': 5, 'max': 8}}))
if 'agendar' in a:
    r = E.R.setdefault('aovivo10', {})
    for i, h, g, slug, t in PECAS:
        if i in r: print(i, 'já'); continue
        if not E.futuro(h): print(i, h, 'perto demais, pulei'); continue
        te = E.envio(E.CONT, E.CONT_G, [{'type': 'extendedTextMessage', 'message': {'text': f'— TESTE {i} · {h} · sai em 5 min nos grupos do Seminário —'}}] + msg(g, t, slug), E.iso(h, 5), lento=False); time.sleep(3)
        en = E.envio(E.REL, E.GRUPOS, msg(g, t, slug), E.iso(h)); time.sleep(3)
        r[i] = {'hora': h, 'teste': te, 'envio': en}; E.salva(); print(i, h, r[i], flush=True)
