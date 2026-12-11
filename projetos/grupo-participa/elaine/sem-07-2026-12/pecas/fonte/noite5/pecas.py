"""tipo: script · atualizado: 2026-12-11
Dia 5 (11/12): encontro no Zoom às 17h para tirar dúvidas com a Dra. Elaine. Pedido do Marcos Paulo (11/12 10h4x): "um encontro no Zoom para tirar
dúvidas; a pessoa fala diretamente com a doutora; instale o Zoom, deixe tudo certo, em breve vamos disponibilizar o link".
Canais: grupo atual (0541), grupos antigos da Elaine (0541, por GID), API (1864, inscritos) e e-mail (lista 732). GIF em toda peça de grupo.
Prévia de tudo no Contingência em ordem + teste 5 min antes de cada envio. Sem link do Zoom ainda: links do Switchy apontam para o grupo do
Seminário até ele mandar o link (depois PUT no destino). Horários no múltiplo de 3 anterior. Sem preço, sem pitch, sem "aula" e sem o termo que ele vetou em 11/12 11h2x (o "f. a f."). 11/12 13h1x: ele pediu que as peças chamem para dúvidas e perguntas sobre TUDO (todo o conteúdo, o caso da pessoa), não só "sobre o Seminário"; Z02 a Z06 refeitas. 13h3x: link do Zoom chegou; Switchy aponta para o Zoom e o Z03 já leva o link."""
GRUPO_LINK = 'https://sndflw.com/i/seminario-2026-12'
DOM = 'o.guardioesdolegado.com.br'; L = lambda s: f'https://{DOM}/{s}'
# ID: (hora, texto, slug do link no grupo atual ou None, vai aos antigos?)
GRUPO = {
'Z01': ('11:57', "*Hoje, às 17h, eu quero te encontrar no Zoom.*\n"
 "É um encontro para tirar as suas dúvidas sobre o Seminário. Lá você fala direto comigo, faz a sua pergunta e ouve a resposta na hora.\n\n"
 "📲 Instale o Zoom agora no celular ou no computador e deixe tudo pronto. O link de acesso sai aqui no grupo mais perto do horário.\n\n"
 "✍️ Anote a sua dúvida agora, para não esquecer.", None, True),
'Z03': ('15:57', "*Falta 1 hora para o nosso encontro no Zoom.*\n"
 "Às 17h eu respondo ao vivo as suas dúvidas e perguntas sobre tudo: o que eu mostrei no Seminário, o seu caso, a sua família, a holding, o inventário. Nenhuma pergunta é pequena demais.\n\n"
 "🔗 Link do encontro: {L}\nSe ainda não instalou o Zoom, instale agora e teste o som.\n\n"
 "✍️ Anote todas as suas perguntas.", 'zoom-falta-1-hora-g', True),
'Z04': ('16:27', "*Daqui a 30 minutos eu te espero no Zoom.*\n"
 "Às 17h começa o nosso encontro para responder as suas dúvidas e perguntas sobre todo o conteúdo do Seminário e sobre o seu caso.\n\n"
 "👉 Entre pelo link: {L}\n\n"
 "Entre alguns minutos antes e traga todas as suas perguntas.", 'zoom-daqui-a-pouco-g', False),
'Z05': ('16:57', "*A sala do Zoom está aberta. Entre agora.*\n"
 "Às 17h eu começo a responder as suas dúvidas e perguntas. Pode perguntar sobre tudo: o que eu ensinei nas noites do Seminário, o seu caso, a sua família.\n\n"
 "👉 Entre agora pelo link: {L}\n\n"
 "💬 Ao entrar, escreva no chat do Zoom a sua cidade e a sua pergunta.", 'zoom-sala-aberta-g', True),
'Z06': ('17:09', "*Ainda dá tempo de entrar no encontro.*\n"
 "Eu estou ao vivo no Zoom agora, respondendo as dúvidas e perguntas sobre todo o conteúdo do Seminário.\n\n"
 "👉 Entre agora pelo link: {L}\n\n"
 "💬 Entre e faça a sua pergunta no chat, sobre qualquer assunto.", 'zoom-ainda-da-tempo-g', False),
}
ENQ = {'Z02': ('14:27', "*Qual dúvida você vai levar para o nosso encontro das 17h?*\nPode ser sobre qualquer coisa: o que eu mostrei no Seminário, o seu caso, a sua família, a holding, o inventário. Vote aqui embaixo e leve a sua pergunta ao Zoom. 👇",
 'Sobre o que é a sua dúvida?', ['O que eu vi nas noites do Seminário', 'O meu caso e o da minha família', 'Holding, inventário ou testamento', 'Por onde eu começo', 'Outra pergunta: vou levar ao Zoom'])}
# antigos: a linha do link troca por convite ao grupo do Seminário (Z01, Z03) ou pelo link -ga (Z05)
ANT_SLUG = {'Z01': 'zoom-hoje-ga', 'Z03': 'zoom-falta-1-hora-ga', 'Z05': 'zoom-sala-aberta-ga'}
def texto(i, antigo=False):
    h, t, slug, _ = GRUPO[i]
    if antigo:
        if slug: return t.replace('{L}', L(ANT_SLUG[i]))
        linha = [x for x in t.split('\n') if x.startswith(('📲', '🔗'))][0]
        novo = ('📲 Instale o Zoom agora no celular ou no computador. ' if linha.startswith('📲') else '🔗 ') + 'O link de acesso sai no grupo do Seminário. Para receber, entre no grupo: ' + L(ANT_SLUG[i])
        return t.replace(linha, novo)
    return t.replace('{L}', L(slug)) if slug else t
# API (1864, inscritos): template, slug do botão
API = {'A051': ('11:57', 'sem_07_2026_12_zoom_hoje', 'zoom-hoje-ap', 'Z01'), 'A052': ('16:27', 'sem_07_2026_12_zoom_pouco', 'zoom-daqui-a-pouco-ap', 'Z04'),
       'A053': ('16:57', 'sem_07_2026_12_zoom_comecou', 'zoom-sala-aberta-ap', 'Z05')}
# E-mail (lista 732): hora, assunto, pré-cabeçalho, parágrafos, slug, botão
EMAIL = {
'E055': ('11:57', 'Hoje, às 17h, eu quero te encontrar no Zoom', 'Um encontro para tirar as suas dúvidas.', [
  '<b>Hoje, às 17h, eu quero te encontrar no Zoom.</b> É um encontro para tirar as suas dúvidas sobre o Seminário.',
  'Lá você fala direto comigo, faz a sua pergunta e ouve a resposta na hora.',
  'Instale o Zoom agora no celular ou no computador e deixe tudo pronto. O link de acesso sai no grupo do Seminário mais perto do horário.',
  'Anote a sua dúvida agora, para não esquecer.'], 'zoom-hoje-e', 'ENTRAR NO GRUPO'),
'E056': ('16:27', 'Daqui a 30 minutos, no Zoom', 'O nosso encontro para tirar as suas dúvidas começa às 17h.', [
  '<b>Daqui a 30 minutos eu te espero no Zoom.</b> Às 17h começa o nosso encontro para tirar as suas dúvidas.',
  'Entre alguns minutos antes, com o Zoom já instalado e a sua dúvida anotada.'], 'zoom-daqui-a-pouco-e', 'ENTRAR NO ZOOM'),
'E057': ('16:57', 'A sala do Zoom está aberta', 'Entre agora e traga a sua dúvida.', [
  '<b>A sala do Zoom está aberta.</b> O nosso encontro para tirar as suas dúvidas começa às 17h, e eu quero ver você lá.',
  'Ao entrar, escreva no chat do Zoom a sua cidade e a sua dúvida.'], 'zoom-sala-aberta-e', 'ENTRAR NO ZOOM'),
}
SLUGS = sorted({v[2] for v in GRUPO.values() if v[2]} | set(ANT_SLUG.values()) | {v[2] for v in API.values()} | {v[4] for v in EMAIL.values()})
if __name__ == '__main__':
    for i in GRUPO: print(i, GRUPO[i][0], texto(i)[:60].replace('\n', ' '))
    print(SLUGS)
    for t in [texto(i) for i in GRUPO] + [texto(i, True) for i in ANT_SLUG] + [' '.join(v[3]) for v in EMAIL.values()]:
        assert 'frente a ' + 'frente' not in t.lower() and ' aula' not in t.lower() and 'replay' not in t.lower() and 'meu seminário' not in t.lower()
