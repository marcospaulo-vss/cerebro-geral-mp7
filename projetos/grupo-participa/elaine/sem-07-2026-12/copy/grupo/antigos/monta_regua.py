"""Monta regua-antigos.html: régua dos grupos antigos da Dra. Elaine (01 a 09/12), arte no padrão do Instagram do Seminário + legenda.
Sem vídeo e sem áudio: foto ou GIF como peça principal. Link único dos grupos antigos: o.guardioesdolegado.com.br/sem-ga.
Fotos de referencias/fotos (reduzidas na hora), logo e fonte do painel/marca. Rodar da raiz do repo: python3 -I .../monta_regua.py"""
import base64, json, os, re, subprocess, tempfile
R = os.path.dirname(os.path.abspath(__file__)); P = os.path.normpath(R + '/../../../')  # sem-07-2026-12
FOT = os.path.normpath(P + '/../referencias/fotos'); MARCA = P + '/painel/marca'
def b64(path, mime): return 'data:' + mime + ';base64,' + base64.b64encode(open(path, 'rb').read()).decode()
def foto(nome):
    out = tempfile.mkdtemp() + '/f.jpg'
    subprocess.run(['sips', '-Z', '760', '-s', 'format', 'jpeg', '-s', 'formatOptions', '68', f'{FOT}/{nome}.jpg', '--out', out], capture_output=True)
    return b64(out, 'image/jpeg')
def branco(svg):
    s = open(f'{MARCA}/{svg}').read(); s = re.sub(r'fill:\s*#[0-9a-fA-F]{6}', 'fill:#ffffff', s)
    return 'data:image/svg+xml;base64,' + base64.b64encode(s.encode()).decode()
F = {k: foto(k) for k in ('elaine_escritorio_escuro', 'elaine_sala_blazer_azul', 'elaine_estudio_sorriso_1')}
SIMB, LOGO = branco('sem-simbolo.svg'), branco('sem-horizontal.svg')
N4, N7 = b64(f'{MARCA}/neuetra-400.woff2', 'font/woff2'), b64(f'{MARCA}/neuetra-700.woff2', 'font/woff2')
LINK = 'o.guardioesdolegado.com.br/sem-ga'
# arte: tipo foto | ingresso | laranja | gif-conta | gif-amanha | cartaz
M = [
 dict(d='01/12', s='terça', h='17h00', c='GA1', fmt='Foto (cartaz do evento)', tema='Reencontro com o grupo', arte=dict(t='evento', f='elaine_estudio_sorriso_1'),
  fon='Reabertura do grupo, que estava parado: só lembra quem fala e apresenta o Seminário (datas e chamada do post de lançamento no Instagram; "enquanto a decisão ainda é sua" do post da conta conjunta).',
  txt='*Faz um tempo que eu não passo por aqui.*\n\nAqui é a Dra. Elaine Montenegro. Voltei para te contar do meu Seminário de Estruturação Patrimonial da Família: 07, 08 e 09 de dezembro, às 19h30, no YouTube.\n👉 {L}\n\nSão três noites para você entender, com calma e sem juridiquês, o que acontece com o patrimônio da sua família e como deixar tudo organizado enquanto a decisão ainda é sua.'),
 dict(d='02/12', s='quarta', h='11h00', c='GA2', fmt='Foto (ingresso)', tema='Live 3 · hoje 19h30', arte=dict(t='ingresso', f='elaine_sala_blazer_azul', n='03', l1='Já fiz testamento, doação ou seguro de vida:', l2='estou livre do inventário?', dia='02/12', dw='QUARTA-FEIRA'),
  fon='Roteiro da live 3 (02/12): "A frase mais perigosa que eu escuto no escritório é: isso eu já resolvi". Data na aba LIVES: a confirmar.',
  txt='*"Isso eu já resolvi." É a frase mais perigosa que eu escuto no escritório.*\n\nHoje, às 19h30, live gratuita no meu YouTube. Quem se inscreve no Seminário recebe o acesso:\n👉 {L}\n\nTestamento, imóvel no nome dos filhos, seguro de vida, previdência: muita gente que acha que fez tudo certo vai deixar a família passando pelo inventário do mesmo jeito. Hoje eu mostro ferramenta por ferramenta.'),
 dict(d='03/12', s='quinta', h='11h00', c='GA3', fmt='Foto', tema='A conversa antes da virada', arte=dict(t='foto', f='elaine_sala_blazer_azul', fr='No Natal, a família vai estar reunida.', g='E ninguém vai falar do patrimônio.'),
  fon='Roteiro do vídeo 3 (03/12): "Quem paga não é quem ficou calado" e "todo mundo vai descobrir isso no mesmo dia. No pior dia".',
  txt='*Quem paga pelo silêncio não é quem ficou calado.*\n\nNa segunda, 07/12, começa o meu Seminário de Estruturação Patrimonial da Família. Garanta a sua vaga:\n👉 {L}\n\nUm filho acha que a casa fica com ele. O outro quer vender e dividir. A esposa acha que tudo vai ser dela. Todo mundo descobre a verdade no mesmo dia. No pior dia.'),
 dict(d='04/12', s='sexta', h='11h00', c='GA4', fmt='Foto (cartaz laranja)', tema='Faltam 3 · as três noites', arte=dict(t='laranja', f='elaine_escritorio_escuro'),
  fon='Aba LIVES: temas dos encontros de 07, 08 e 09/12, 19h30, no YouTube.',
  txt='*Três noites para a sua família não passar pelo inventário.*\n\n07, 08 e 09/12, às 19h30, no YouTube. Garanta a sua vaga:\n👉 {L}\n\n1. Será que a sua família precisa de estruturação patrimonial?\n2. Como evitar o inventário e proteger o patrimônio da sua família\n3. A ferramenta que protege o seu patrimônio de vez'),
 dict(d='05/12', s='sábado', h='10h00', c='GA5', fmt='GIF', tema='Faltam 2 · o número no papel', arte=dict(t='gif-conta'),
  fon='Roteiro do 1º encontro: "a pessoa sai com um número anotado no papel, o custo do inventário da família dela".',
  txt='*Quanto vai custar o inventário da sua família?*\n\nNa primeira noite do meu Seminário, segunda, 07/12, às 19h30, você sai com esse número anotado no papel. Garanta a sua vaga:\n👉 {L}\n\nA maioria das famílias nunca fez essa conta. Separe papel e caneta.'),
 dict(d='06/12', s='domingo', h='18h00', c='GA6', fmt='GIF', tema='Faltam 1 · chame quem decide', arte=dict(t='gif-amanha', f='elaine_estudio_sorriso_1'),
  fon='Combinados dos encontros: "Chame quem decide com você para assistir junto".',
  txt='*Amanhã, às 19h30, começa o meu Seminário.*\n\nChame quem decide com você para assistir junto: marido, esposa, filhos. Ainda dá tempo de garantir a sua vaga:\n👉 {L}\n\nSão três noites sobre o que acontece com o patrimônio da sua família e como evitar o inventário.'),
 dict(d='07/12', s='segunda', h='11h00', c='GA7', fmt='Foto (cartaz)', tema='1ª noite · hoje', arte=dict(t='cartaz', f='elaine_sala_blazer_azul', n='1ª NOITE'),
  fon='Aba LIVES (1º encontro) e combinados: "Assista pela TV ou pelo computador: tem tela, exemplo e número".',
  txt='*Hoje, às 19h30: será que a sua família precisa de estruturação patrimonial?*\n\nÉ a primeira noite do meu Seminário. A inscrição ainda está aberta:\n👉 {L}\n\nAssista pela TV ou pelo computador: tem tela, exemplo e número.'),
 dict(d='08/12', s='terça', h='11h00', c='GA8', fmt='Foto', tema='2ª noite · hoje', arte=dict(t='foto', f='elaine_escritorio_escuro', fr='Hoje, 19h30, 2ª noite:', g='evitar o inventário sem perder o controle de nada.'),
  fon='Roteiro do 2º encontro: "dá para evitar o inventário sem perder o controle de nada".',
  txt='*Hoje eu mostro como evitar o inventário sem perder o controle de nada.*\n\nSegunda noite do meu Seminário, às 19h30. Se você não estava ontem, ainda dá tempo de entrar:\n👉 {L}'),
 dict(d='09/12', s='quarta', h='11h00', c='GA9', fmt='Foto (cartaz laranja)', tema='3ª noite · hoje', arte=dict(t='laranja-final', f='elaine_sala_blazer_azul'),
  fon='Roteiro do 3º encontro: "a terceira noite. A mais importante das três". Sem oferta e sem preço na mensagem.',
  txt='*Hoje é a noite mais importante das três.*\n\nÀs 19h30 eu mostro a ferramenta que protege o patrimônio da sua família de vez, e como começar. Garanta a sua vaga:\n👉 {L}'),
]
for m in M: m['txt'] = m['txt'].replace('{L}', LINK)
html = open(R + '/regua-modelo.html').read()
for k, v in (('%%N4%%', N4), ('%%N7%%', N7), ('%%SIMB%%', SIMB), ('%%LOGO%%', LOGO), ('%%FOTOS%%', json.dumps(F)), ('%%MSGS%%', json.dumps(M, ensure_ascii=False)), ('%%LINK%%', LINK)):
    html = html.replace(k, v)
assert '%%' not in html
open(R + '/regua-antigos.html', 'w').write(html); print('ok', len(html) // 1024, 'KB')
