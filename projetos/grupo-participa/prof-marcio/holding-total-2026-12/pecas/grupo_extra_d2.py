"""tipo: script · atualizado: 2026-12-19
Reforço da manhã do Dia 2 nos grupos (ordem do Marcos 19/12 ~2h35: "igual fizemos hoje, de 10 em 10 minutos de manhã, às 8, 8h30, uma enquete
também, GIFs personalizados, sem repetir muito o de ontem"). 16 GIFs + 1 GIF com enquete, um modelo novo por peça (fonte/evento-gif/cenas_d2.js +
extra_d2.json), encaixados entre as peças que já existiam (08:03, 09:27, 10:21, 11:21, 12:09). HT34 #2 e Turma Método Perfeito, pelo 0541, sem
menção a todos. Fatos só da régua/cronograma (evento_regua.py). Registro: ~/.local/share/ht34/grupo_extra_d2.json
Uso: --links | --midia | --previa | --agendar | --cancelar-lista (só mostra os IDs)"""
import json, os, subprocess, sys, time, urllib.request, urllib.error
B = os.path.dirname(os.path.abspath(__file__)); X = os.path.expanduser('~/.local/share/ht34/'); REG = X + 'grupo_extra_d2.json'; MIDJ = X + 'extra_d2_midia.json'
K = open(os.path.expanduser('~/.config/sendflow/api_key')).read().strip(); H = {'Authorization': 'Bearer ' + K, 'Content-Type': 'application/json', 'User-Agent': 'curl/8.7.1', 'Accept': '*/*'}
CONT_REL, CONT_GID, C0541 = 'JdyS5RoWxQk57twFG9Im', '120363409772085182', 'KQXPt5wwslHavxEWlJJ7'
ALVOS = [('6SO66LlVdd6j00IH2EYT', '120363432737707730', 'HT34 #2'), ('qPm2UwYZiGE75hU5iN48', '120363436862173118', 'Método Perfeito')]
OBVIO = 'https://holdingtotal.obv.io/login'
AC = 'Primeiro acesso: e-mail da sua compra e senha *12345678*.'
POLL = {'name': 'Qual é a sua maior dúvida até aqui?', 'values': ['Quem é o cliente da holding', 'Como passar os bens sem ITBI', 'As cláusulas que protegem a família', 'Como cobrar pela holding', 'Outra: vou escrever no chat'], 'selectableCount': 1}
E = '\n\n👉 Entre agora: {L}\n' + AC
P = [  # (cod, hora, slug, texto)
 ('g-d2-x01', '08:33', 'ht34-sala-aberta-hoje-g', 'A sala do segundo dia já está aberta. Pode entrar com calma, testar o som e pegar o seu café.\n\nÀs 9h30 a gente abre com a sessão extra de dúvidas, ao vivo.' + E),
 ('g-d2-x02', '08:45', 'ht34-qual-a-sua-duvida-g', 'Antes de a sessão de dúvidas começar, eu quero saber: o que ainda não ficou claro para você?\n\nVote na enquete aqui embaixo. Depois, leve a sua pergunta para o chat da transmissão, às 9h30.\n\n👉 Entre na sala: {L}'),
 ('g-d2-x03', '08:57', 'ht34-leve-a-sua-pergunta-g', 'Pegue a folha de ontem e olhe o lado das "Dúvidas". Escolha a pergunta mais importante e escreva em uma frase.\n\nPergunta bem escrita tem resposta melhor. Leve a sua para a sessão das 9h30.' + E),
 ('g-d2-x04', '09:09', 'ht34-quem-fala-hoje-g', 'Hoje eu trouxe gente que vive isso todos os dias.\n\nA Dra. Elaine Montenegro fala dos pulos do gato, o Pedro Nery fala de investimentos e a Priscila Ziliani fala de holding rural. À tarde, o Vitor Negrão entra na contabilidade e o Luis Rocha mostra o patrimônio fora do país.' + E),
 ('g-d2-x05', '09:18', 'ht34-esta-quase-na-hora-g', 'Está quase na hora. Às 9h30 começa a sessão extra de dúvidas do segundo dia, ao vivo.\n\nQuem entra agora já começa com a turma.' + E),
 ('g-d2-x06', '09:39', 'ht34-a-sua-duvida-ao-vivo-g', 'A sessão extra de dúvidas está ao vivo, com a Dra. Elaine e o Osvaldo Catena.\n\nA dúvida que você guarda hoje é a que trava você na frente do cliente amanhã. Escreva a sua no chat da transmissão.' + E),
 ('g-d2-x07', '09:57', 'ht34-a-sua-manha-g', 'Às 10h começa o conteúdo de hoje, e a manhã está cheia: os pulos do gato, holding para quem tem investimentos e holding rural.\n\nSão os casos que chegam no seu escritório e que pouca gente sabe resolver.' + E),
 ('g-d2-x08', '10:09', 'ht34-chegou-agora-g', 'Chegou agora? Tudo bem, dá tempo de acompanhar. O segundo dia da Imersão está ao vivo e a manhã está só começando.' + E),
 ('g-d2-x09', '10:33', 'ht34-toda-familia-tem-um-caso-g', 'Toda família tem um caso: o filho de outra união, o filho menor, o casamento em comunhão universal.\n\nÉ nessa hora que o cliente olha para você e espera uma resposta. Os pulos do gato desta manhã, com a Dra. Elaine, são sobre isso.' + E),
 ('g-d2-x10', '10:45', 'ht34-os-casos-que-assustam-g', 'Comunhão universal, filhos menores, divórcio, interditados. São os casos que mais assustam quem está começando.\n\nQual deles já apareceu para você? Escreva no chat da transmissão.' + E),
 ('g-d2-x11', '10:57', 'ht34-entrar-e-simples-g', 'Ainda não conseguiu entrar? É simples: toque no link, coloque o e-mail da sua compra e a senha *12345678* no primeiro acesso.\n\n👉 Entre agora: {L}\n\nSe travar, a minha equipe de suporte te ajuda: https://hm.nivelouro.com.br/secretaria-g'),
 ('g-d2-x12', '11:09', 'ht34-a-turma-esta-ao-vivo-g', 'A turma está ao vivo agora. Quem já está na sala: escreva no chat o que você mais anotou hoje.\n\nQuem ainda não entrou: venha, a manhã continua.' + E),
 ('g-d2-x13', '11:33', 'ht34-investimento-e-heranca-g', 'Investimento também é herança. Quando a família perde alguém, as aplicações entram no inventário junto com os imóveis.\n\nNesta parte da manhã, o Pedro Nery mostra a holding para quem tem investimentos.' + E),
 ('g-d2-x14', '11:45', 'ht34-nao-e-so-imovel-g', 'Holding não é só para quem tem imóvel. Tem muita família com o patrimônio em aplicações, e quase ninguém conversa com ela sobre sucessão.\n\nPense em alguém assim que você conhece e acompanhe ao vivo.' + E),
 ('g-d2-x15', '11:57', 'ht34-a-seguir-holding-rural-g', 'A seguir, holding rural, com a Priscila Ziliani.\n\nSe você atende produtor, ou mora perto de quem vive da terra, não perca esta parte.' + E),
 ('g-d2-x16', '12:21', 'ht34-a-terra-e-a-familia-g', 'No campo, a sucessão mal feita divide a terra e a família ao mesmo tempo.\n\nA holding rural existe para a terra continuar inteira e a família continuar junta. Acompanhe ao vivo.' + E),
 ('g-d2-x17', '12:33', 'ht34-reta-final-da-manha-g', 'Reta final da manhã do segundo dia, ainda ao vivo.\n\nÀ tarde tem a contabilidade da holding e o tema que todo mundo me pergunta: como ter clientes.' + E),
]
def texto(p, mp): 
    t = p[3].replace('{L}', 'https://o.holdingtotal.com.br/' + p[2]) + '\n\nProf. Marcio'
    return t.replace('e-mail da sua compra', 'e-mail da sua compra do Método Perfeito') if mp else t
def req(m, u, b=None):
    q = urllib.request.Request('https://sendflow.pro/sendapi/' + u, data=json.dumps(b).encode() if b is not None else None, headers=H, method=m)
    try: return json.loads(urllib.request.urlopen(q, timeout=90).read())
    except urllib.error.HTTPError as e:
        t = e.read().decode()[:300]
        if 'api-key-blocked' in t or e.code in (428, 429): sys.exit(f'PAROU: {e.code} {t}')   # regra 8.4: parar no primeiro 429/428
        return {'erro': e.code, 'txt': t}
def sobe(cod):
    M = json.load(open(MIDJ)) if os.path.exists(MIDJ) else {}
    if cod in M: return M[cod]
    d = req('POST', 'media/upload-url', {'fileName': f'ht34_{cod}.mp4', 'contentType': 'video/mp4'}); up = d.get('uploadUrl') or (d.get('data') or {}).get('uploadUrl')
    if not up: sys.exit(f'PAROU upload {cod}: {d}')
    o = json.loads(subprocess.run(['curl', '-s', '-X', 'PUT', '-H', 'Content-Type: application/octet-stream', '--data-binary', '@' + os.path.join(B, 'artes/gif-evento', cod + '.mp4'), up], capture_output=True, text=True).stdout)
    M[cod] = o['data']['url']; json.dump(M, open(MIDJ, 'w'), indent=1); time.sleep(8); return M[cod]
def msgs(p, mp=False):
    m = [{'type': 'videoMessage', 'message': {'video': {'url': sobe(p[0])}, 'caption': texto(p, mp), 'gifPlayback': True, 'mimetype': 'video/mp4'}}]
    return m + ([{'type': 'pollMessage', 'message': {'poll': POLL}}] if p[0] == 'g-d2-x02' else [])
def envia(rel, gid, ms, q=None):
    b = {'releaseId': rel, 'accountsFrom': 'accounts', 'accounts': [C0541], 'to': {'type': 'groups', 'ids': [gid]}, 'data': {'messages': ms}}
    if q: b['scheduledTo'] = q
    return req('POST', 'actions/send-messages', b)
a = sys.argv[1:]
if __name__ == '__main__':
    if '--texto' in a: print('\n\n----\n\n'.join(texto(p, False) for p in P))
    if '--links' in a:
        SK = open(os.path.expanduser('~/.config/switchy/api_key')).read().strip()
        for p in P:
            b = {'link': {'domain': 'o.holdingtotal.com.br', 'id': p[2], 'url': OBVIO, 'title': f'HT34 grupo · {p[0]}', 'tags': ['holding-total-2026-12', 'evento', 'grupo']}}
            q = urllib.request.Request('https://api.switchy.io/v1/links/create', data=json.dumps(b).encode(), headers={'Api-Authorization': SK, 'Content-Type': 'application/json', 'User-Agent': 'ht34-mensageria'}, method='POST')
            try: urllib.request.urlopen(q, timeout=60); print('link ok', p[2])
            except urllib.error.HTTPError as e: print('link', p[2], e.code, e.read()[:100])
            time.sleep(0.5)
    if '--midia' in a:
        for p in P: print(p[0], sobe(p[0])[-40:])
    if '--previa' in a:
        ms = [{'type': 'extendedTextMessage', 'message': {'text': '*PRÉVIA · manhã do Dia 2 (19/12)* · 17 peças novas, 08:33 a 12:33, HT34 #2 e Turma Método Perfeito, pelo 0541.'}}]
        for p in P:
            m = msgs(p); m[0]['message']['caption'] = f'[{p[1]} · {p[0]}]\n\n' + m[0]['message']['caption']; ms += m
        print('prévia', envia(CONT_REL, CONT_GID, ms))
    if '--agendar' in a:
        R = json.load(open(REG)) if os.path.exists(REG) else {}
        for p in P:
            for rel, gid, nome in ALVOS:
                k = p[0] + '|' + nome
                if k in R: continue
                x = envia(rel, gid, msgs(p, nome == 'Método Perfeito'), f'2026-12-19T{p[1]}:00-03:00'); i = x.get('id') or x.get('actionId')
                if not i: sys.exit(f'PAROU em {k}: {x}')
                R[k] = i; json.dump(R, open(REG, 'w'), indent=1, ensure_ascii=False); print(k, i, flush=True); time.sleep(12)
