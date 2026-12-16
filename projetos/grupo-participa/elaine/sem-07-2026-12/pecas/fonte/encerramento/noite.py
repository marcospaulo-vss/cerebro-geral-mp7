"""tipo: script · atualizado: 2026-12-15
Noite do último encontro (15/12, YouTube 19h30), pedido do Marcos 15/12 16h3x: uma mensagem com GIF a cada ~10 min
até passar um pouco do início, nos grupos atuais (#2 #3 #4 #9, pelo 1223) e nos 47 antigos da Elaine (pelo 0541, por GID).
Conteúdo: o mesmo da noite 3 (transcricoes/resumo-noite3.md), sem 'holding', 'blindagem', preço ou replay.
Pitch (Sessão de Viabilidade) só com ordem dele: PITCH fica pronto e NÃO é agendado (EG20 e EG21 foram cancelados por isso).
  links     cria os links Switchy de cada peça (-g atuais, -ga antigos) para o YouTube U378wvfMwUM
  subir     sobe os GIFs (~/Downloads/sem-07-enc-gif/sem_07_enc_nXX.mp4) no SendFlow
  mostrar   prévia no Contingência pelo 1223
  agendar   teste no Contingência 5 min antes pelo mesmo número + envio (atuais 1223, antigos 0541)
  pitch     agenda as peças de PITCH dadas (ex.: pitch P01=20:57 P02=21:27), só com ordem dele
Registro ~/.local/share/sem-07/noite-envio.json (fora do git)."""
import json, os, sys, time, subprocess, urllib.request, urllib.error, datetime as dt
sys.dont_write_bytecode = True; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import pecas as EP
LS = os.path.expanduser('~/.local/share/sem-07/'); REG = LS + 'noite-envio.json'; R = json.load(open(REG)) if os.path.exists(REG) else {}
def salva(): json.dump(R, open(REG, 'w'), indent=1, ensure_ascii=False)
C1223, C0541 = 'peZRMKfq0y2dnscMCJ9Q', 'KQXPt5wwslHavxEWlJJ7'
REL = '5cA6PdsKDaji6deogBmc'; GRUPOS = ['120363413175419598', '120363434308584964', '120363412733832542', '120363431884080864']
CONT, CONT_G = 'JdyS5RoWxQk57twFG9Im', ['120363409772085182']
DOM = 'o.guardioesdolegado.com.br'; YT = 'https://www.youtube.com/watch?v=U378wvfMwUM'
L = lambda s, ant=False: f'https://{DOM}/{s}-{"ga" if ant else "g"}'
SVG = 'https://o.guardioesdolegado.com.br/sv-grupo'  # 15/12 17h2x: link com sck no padrão do Victor (sendflow|grupo|seminario-elaine-2026-12|ultimo-encontro-15-12|carrinho)
# código: (hora, slug, título, texto com {L}, gif)  · EG17/EG18/EG19 já saem nos atuais (pecas.py); aqui só a versão dos antigos
N = {
'N01': ('17:09', 'faca-a-conta-dos-20', 'A conta dos 20%', """Faça uma conta comigo antes das 19h30. 🧮

Some o valor de venda de tudo o que a sua família tem: imóveis, empresa, investimentos. Agora multiplique por 20%.

Esse é o custo *mínimo* de um inventário hoje. Sem organização, ele chega perto da metade do patrimônio.

Hoje, às 19h30, no nosso último encontro ao vivo, eu mostro como as famílias evitam essa conta de forma lícita. Ative o lembrete agora:

🔗 {L}"""),
'N02': ('17:18', 'o-caso-do-rafael-hoje', 'O caso do Rafael', """Vou te contar o caso do Rafael. 🏠

Os pais dele compraram um apartamento por 250 mil. Vinte anos depois, o imóvel valia 1,5 milhão. Era o único bem da família.

Sem dinheiro para as custas do inventário, ele vendeu às pressas, abaixo do preço. Perdeu mais de 600 mil. *Quase metade.*

Hoje, às 19h30, eu explico ao vivo o que teria evitado isso. Deixe o link salvo:

🔗 {L}"""),
'N03': ('17:27', 'familias-que-nao-pagaram', 'Famílias que não pagaram inventário', """Civita, Safra, Klein, Alencar, Ermírio de Moraes, Marinho.

O que essas famílias têm em comum? O patrimônio delas não ficou preso num inventário como acontece com a maioria. 💼

Não é sorte. É organização feita em vida, e esse caminho não é só para bilionários.

Hoje, às 19h30, eu mostro quem pode usar esse caminho. Entre pelo link e ative o lembrete:

🔗 {L}"""),
'N04': ('17:39', 'assista-com-quem-decide', 'Quem decide com você', """Quem decide com você sobre o futuro da sua família? 💛

Pode ser o marido, a esposa, um filho, um irmão. Essa decisão fica muito mais leve quando os dois ouvem a mesma coisa, ao mesmo tempo.

Encaminhe agora este link para essa pessoa e combinem de assistir juntos, hoje às 19h30:

🔗 {L}"""),
'N05': ('17:48', 'o-imposto-vai-subir', 'O imposto sobre herança', """Hoje o imposto sobre herança tem teto de 8%. Na reforma tributária, existe proposta para levar esse teto a até 21%. 📈

No Rio de Janeiro, a alíquota já está no máximo. E quem deixa para depois corre o risco de pagar a conta mais cara.

Hoje, às 19h30, eu explico o que muda e o que dá para fazer agora. Ative o lembrete:

🔗 {L}"""),
'N06': ('17:57', 'qual-familia-e-a-sua', 'Três tipos de família', """Em 20 anos de advocacia, eu vejo três tipos de família. 👨‍👩‍👧

A que não sabe que existe um caminho. A que sabe e deixa para depois. E a que resolve.

Hoje, às 19h30, no último encontro ao vivo, eu falo das três. Venha descobrir qual é a sua:

🔗 {L}"""),
'N07': ('18:09', 'traga-a-sua-pergunta', 'Traga a sua pergunta', """Hoje eu vou responder as perguntas de vocês ao vivo. ❓

Tenho um imóvel só, vale a pena? Somos casados e sem filhos, e agora? E a empresa da família? Os sobrinhos herdam?

Anote a sua dúvida agora e leve para o chat às 19h30:

🔗 {L}"""),
'N08': ('18:18', 'o-mais-importante-hoje', 'O mais importante, de novo', """Hoje eu volto ao conteúdo mais importante do Seminário, o da terceira noite. ✨

Quem não assistiu tem a chance de ver ao vivo. Quem assistiu vai entender ainda melhor e trazer as dúvidas que ficaram.

Às 19h30, no último encontro. Deixe a página aberta:

🔗 {L}"""),
'N09': ('18:39', 'a-conta-do-aluguel', 'A conta do aluguel', """Uma família com seis imóveis alugados pagava quase 72 mil por ano de imposto de renda sobre os aluguéis. 🏢

Depois de organizar o patrimônio, passou a gastar cerca de 40 mil por ano, já com a contabilidade. Mais de 30 mil de diferença, todo ano.

Daqui a pouco, às 19h30, eu mostro como. Entre pelo link:

🔗 {L}"""),
'N10': ('18:48', 'ficar-parado-e-escolha', 'Ficar parado também é uma escolha', """Eu sempre digo, com todo carinho: *ficar parado também é uma escolha.* 💛

Não decidir hoje é decidir que a sua família vai resolver isso depois, num inventário, sem você.

Faltam 40 minutos para o nosso último encontro ao vivo. Venha:

🔗 {L}"""),
'N11': ('18:57', 'meia-hora-para-comecar', 'Meia hora', """*Falta meia hora.* ⏳

Entre no link agora, deixe a página aberta e o lembrete ativo. Assim você não perde o começo, que é onde eu faço a conta mais importante da noite.

🔗 {L}"""),
'N12': ('19:09', 'estou-me-preparando', 'Faltam 20 minutos', """Faltam 20 minutos. Já estou me preparando aqui. ✨

Chame quem decide com você para sentar ao seu lado e assistir junto.

🔗 {L}"""),
'N13': ('19:39', 'ja-comecamos-ao-vivo', 'Já começamos', """🔴 *Já começamos.*

Estou ao vivo no último encontro do Seminário. Entre agora e escreva no chat de onde você está assistindo:

🔗 {L}"""),
'N14': ('19:48', 'sua-pergunta-no-chat', 'Sua pergunta no chat', """🔴 Estou ao vivo agora.

Mande a sua pergunta no chat: eu estou respondendo durante o encontro, e a sua pode ser a próxima.

🔗 {L}"""),
'N15': ('19:57', 'ainda-da-tempo-hoje', 'Ainda dá tempo', """🔴 *Ainda dá tempo.*

O último encontro está acontecendo agora. Entre, mesmo que seja do celular, e acompanhe comigo:

🔗 {L}"""),
'N16': ('20:09', 'o-encontro-continua', 'O encontro continua', """O encontro continua. 🔴

O chat está cheio de famílias assistindo juntas e mandando perguntas. Entre agora e venha com a sua:

🔗 {L}"""),
}
# versão dos antigos das peças do artefato que só estavam nos atuais (texto do pecas.py, link -ga)
for c, h, s in [('EG17', '18:27', 'uma-hora-para-o-encontro'), ('EG18', '19:18', 'comeca-em-10-minutos'), ('EG19', '19:30', 'estamos-ao-vivo-agora')]:
    N[c + 'A'] = (h, s, EP.GRUPO[c][3], EP.GRUPO[c][4].replace(EP.LIVE, '{L}'))
ANTIGOS_SO = {'EG17A', 'EG18A', 'EG19A'}
# PITCH: pronto, NÃO agenda sem ordem dele
PITCH = {
'P01': ('Pitch · a Sessão está aberta', f"""A Sessão de Viabilidade está aberta. 🔑

É nela que eu olho o caso da sua família e mostro, com números, o caminho certo para vocês. As agendas são em fevereiro, e você tem sete dias para cancelar.

Garanta a sua:
🔗 {SVG}"""),
# 15/12 20h5x: P02–P06 reescritos (Marcos: "muito crua, mais informações sobre a sessão, um motivo para acessar").
# Fatos de transcricoes/resumo-dia4.md e resumo-noite3.md: sala privada no Zoom com a equipe, diagnóstico item por item, resposta honesta,
# ligação em 2 dias úteis ou cancela, declaração de IR, Família Unida, imposto 8% → 21%, devolução se inviável, 23h59 e depois valor e agenda do site.
'P02': ('Pitch · o que acontece na Sessão', f"""Muita gente me perguntou hoje: *"Doutora, o que acontece na Sessão de Viabilidade?"* 🔑

É uma reunião individual, online, numa sala privada do Zoom, comigo e com a minha equipe. Eu olho o patrimônio da sua família item por item: o que vocês têm, em nome de quem está, quanto custaria um inventário hoje e para onde você quer levar esses bens.

No fim, eu digo com clareza qual é o caminho certo para vocês. Se a estrutura não fizer sentido para a sua família, eu digo isso também.

Garanta a sua Sessão pelo link:
🔗 {SVG}"""),
'P03': ('Pitch · como funciona depois', f"""Depois que você garante a Sessão de Viabilidade, o caminho é simples: 📋

1️⃣ Em até 2 dias úteis a minha equipe liga para marcar o dia e o horário.
2️⃣ Você separa a declaração do Imposto de Renda e chama quem decide com você em casa.
3️⃣ No dia, a gente se encontra no Zoom e eu faço o diagnóstico da sua família.

Se a equipe não ligar em 2 dias úteis, você pode cancelar sem precisar explicar nada.

Garanta a sua pelo link:
🔗 {SVG}"""),
'P04': ('Pitch · decidir em família', f"""Li muito no chat hoje: *"Preciso conversar com a minha família antes."* 💛

Por isso, quem garante a Sessão de Viabilidade hoje recebe o *Programa Família Unida*: vídeos que eu gravei para explicar ao seu cônjuge e aos seus filhos o que é o inventário, o que a gente vai construir e por que vale fazer agora.

Assim a conversa em casa não depende só de você.

🔗 {SVG}"""),
'P05': ('Pitch · o imposto vai subir', f"""O imposto sobre herança pode passar de 8% para até 21% com a reforma tributária. 📈

Quem faz a Sessão de Viabilidade agora planeja com as regras de hoje. E, se no diagnóstico eu concluir que a estrutura não é viável para a sua família, você recebe de volta o valor da Sessão.

A condição deste Seminário fecha hoje às 23h59.
🔗 {SVG}"""),
'P06': ('Pitch · última hora', f"""⏰ *Última hora.*

A Sessão de Viabilidade com a condição deste Seminário fecha às 23h59. Depois disso, volta o valor do site e a agenda normal.

Na Sessão eu olho o caso da sua família e mostro, com números, o caminho certo para vocês, antes de gastar com qualquer outra coisa.

Se você ficou de conversar em casa, a hora é agora:
🔗 {SVG}"""),
}
assert not [w for t in [v[3] for v in N.values()] + [v[1] for v in PITCH.values()] for w in EP.VETADAS if w in t.lower()], 'palavra vetada'
SK = open(os.path.expanduser('~/.config/sendflow/api_key')).read().strip()
def sf(p, b):
    for _ in range(4):
        r = urllib.request.Request('https://sendflow.pro/sendapi/' + p, json.dumps(b).encode(), {'Authorization': 'Bearer ' + SK, 'Content-Type': 'application/json', 'User-Agent': 'curl/8.7.1', 'Accept': '*/*'})
        try: return json.loads(urllib.request.urlopen(r, timeout=120).read())
        except urllib.error.HTTPError as e:
            t = e.read().decode()[:300]; print('ERRO', e.code, t, flush=True)
            if 'blocked' in t: sys.exit('chave bloqueada: parar')
            if 'rate' in t: time.sleep(40); continue
            return {}
    return {}
MID = LS + 'enc-midia.json'; M = json.load(open(MID)) if os.path.exists(MID) else {}
GIF = os.path.expanduser('~/Downloads/sem-07-enc-gif/')
def gif(c): return M.get(f'sem_07_enc_{c.lower()}.mp4') if not c.startswith('EG') else M.get(f'sem_07_enc_{c[:4].lower()}.mp4')
def texto(c, ant): return N[c][3].replace('{L}', L(N[c][1], ant))
def msg(c, ant, rot=None):
    t = texto(c, ant) if not rot else rot + '\n\n' + texto(c, ant); g = gif(c)
    return {'type': 'videoMessage', 'message': {'video': {'url': g}, 'gifPlayback': True, 'caption': t}} if g else {'type': 'extendedTextMessage', 'message': {'text': t}}
def iso(h, menos=0): return (dt.datetime.strptime('2026-12-15 ' + h, '%Y-%m-%d %H:%M') - dt.timedelta(minutes=menos)).strftime('%Y-%m-%dT%H:%M:00-03:00')
def futuro(h, folga=6): return dt.datetime.strptime('2026-12-15 ' + h, '%Y-%m-%d %H:%M') - dt.datetime.now() > dt.timedelta(minutes=folga)
def envio(rel, conta, gids, ms, q, rapido=False):
    o = {'shippingSpeed': 'custom', 'customShippingSpeed': {'min': 3, 'max': 6}} if rapido else {'shippingSpeed': 'custom', 'customShippingSpeed': {'min': 15, 'max': 30}, 'customChunkSize': 20, 'customChunkIntervalRange': {'min': 1, 'max': 2}}
    b = {'releaseId': rel, 'accountsFrom': 'accounts', 'accounts': [conta], 'to': {'type': 'groups', 'ids': gids}, 'data': {'messages': ms}, 'options': o, 'scheduledTo': q}
    return sf('actions/send-messages', b).get('id')
def antigos():
    MP = json.load(open(os.path.expanduser('~/.local/share/sem07-mql/grupos_mapa.json'))); adm = {g['gid']: g['admins'] for v in MP.values() for g in v}; pl = {}
    for x in json.load(open(LS + 'artes-grupos/plano.json')):
        if x['pub'] == 'elaine':
            for g in x['gids']:
                if '0541' in adm.get(g, []): pl.setdefault(x['release'], []).append(g)
    return pl
a = sys.argv[1:]; SO = [x for x in a if x[:1] in 'NE' and x[1:2].isdigit() or x.startswith('EG')]
ok = lambda c: not SO or c in SO
if 'links' in a:
    KS = open(os.path.expanduser('~/.config/switchy/api_key')).read().strip()
    for c, (h, s, tit, t) in N.items():
        for ant in ((True,) if c in ANTIGOS_SO else (False, True)):
            sl = s + ('-ga' if ant else '-g'); u = f'{YT}&utm_source=sendflow&utm_medium={"grupo-antigo" if ant else "grupo"}&utm_campaign=sem-07-2026-12&utm_content={sl}'
            r = urllib.request.Request('https://api.switchy.io/v1/links/create', json.dumps({'link': {'domain': DOM, 'id': sl, 'url': u, 'title': f'sem-07 · último encontro · {c} · {"antigos" if ant else "atuais"}', 'tags': ['sem-07-2026-12', 'ultimo-encontro']}}).encode(), {'Api-Authorization': KS, 'Content-Type': 'application/json'})
            try: urllib.request.urlopen(r, timeout=30); print('ok', sl)
            except urllib.error.HTTPError as e: print('ERRO', sl, e.code, e.read().decode()[:150])
            time.sleep(.4)
if 'subir' in a:
    for f in sorted(os.listdir(GIF)):
        if not (f.startswith(('sem_07_enc_n', 'sem_07_enc_p')) and f.endswith('.mp4')) or f in M: continue
        x = sf('media/upload-url', {'fileName': f, 'contentType': 'video/mp4'}); u = x['uploadUrl']
        M[f] = json.loads(subprocess.run(['curl', '-s', '-X', 'PUT', '-H', 'Content-Type: application/octet-stream', '--data-binary', '@' + GIF + f, u], capture_output=True, text=True).stdout)['data']['url']
        json.dump(M, open(MID, 'w'), indent=1); print(f, flush=True); time.sleep(6)
if 'mostrar' in a:
    ms = [{'type': 'extendedTextMessage', 'message': {'text': '— PRÉVIA · Seminário · noite do último encontro (15/12) · uma peça a cada ~10 min · atuais 1223 e 47 antigos 0541 —'}}]
    for c in sorted(N, key=lambda k: N[k][0]):
        if ok(c): ms.append(msg(c, c in ANTIGOS_SO, f'[PRÉVIA · {c} · {N[c][0]} · {"só antigos" if c in ANTIGOS_SO else "atuais e antigos"} · {N[c][2]}]'))
    for c, (tit, t) in PITCH.items(): ms.append({'type': 'extendedTextMessage', 'message': {'text': f'[PRÉVIA · {c} · {tit} · SÓ SAI COM ORDEM DO MARCOS]\n\n{t}'}})
    print('previa', envio(CONT, C1223, CONT_G, ms, iso(dt.datetime.now().strftime('%H:%M'), -1), True))
if 'agendar' in a:
    pl = antigos(); print('antigos', sum(map(len, pl.values())), 'grupos em', len(pl), 'campanhas')
    for c in sorted(N, key=lambda k: N[k][0]):
        h = N[c][0]
        if not ok(c): continue
        if not futuro(h): print(c, h, 'perto demais, pulei'); continue
        if not gif(c): print(c, 'sem GIF, pulei'); continue
        r = R.setdefault(c, {'hora': h})
        if c not in ANTIGOS_SO:
            if 'teste' not in r: r['teste'] = envio(CONT, C1223, CONT_G, [{'type': 'extendedTextMessage', 'message': {'text': f'— TESTE {c} · {h} · sai em 5 min nos grupos do Seminário (1223) —'}}, msg(c, False)], iso(h, 5), True); salva(); time.sleep(5)
            if 'envio' not in r: r['envio'] = envio(REL, C1223, GRUPOS, [msg(c, False)], iso(h)); salva(); time.sleep(5)
        if 'teste_ant' not in r: r['teste_ant'] = envio(CONT, C0541, CONT_G, [{'type': 'extendedTextMessage', 'message': {'text': f'— TESTE {c} · {h} · sai em 5 min nos 47 antigos (0541) —'}}, msg(c, True)], iso(h, 5), True); salva(); time.sleep(5)
        for rel, gids in pl.items():
            k = 'ant_' + rel
            if k not in r: r[k] = envio(rel, C0541, gids, [msg(c, True)], iso(h)); salva(); time.sleep(5)
        print(c, h, {k: v for k, v in r.items()}, flush=True)
if 'pitch' in a:
    for x in a:
        if '=' not in x: continue
        c, h = x.split('='); r = R.setdefault('pitch', {}).setdefault(c, {'hora': h})
        g = gif(c)  # 15/12 21h: pitch com GIF (sem_07_enc_pNN.mp4) quando houver
        m = [{'type': 'videoMessage', 'message': {'video': {'url': g}, 'gifPlayback': True, 'caption': PITCH[c][1]}} if g else {'type': 'extendedTextMessage', 'message': {'text': PITCH[c][1]}}]
        if 'teste' not in r: r['teste'] = envio(CONT, C1223, CONT_G, [{'type': 'extendedTextMessage', 'message': {'text': f'— TESTE {c} · {h} · pitch —'}}] + m, iso(h, 5), True); time.sleep(5)
        if 'envio' not in r: r['envio'] = envio(REL, C1223, GRUPOS, m, iso(h)); salva(); print(c, r, flush=True); time.sleep(5)
