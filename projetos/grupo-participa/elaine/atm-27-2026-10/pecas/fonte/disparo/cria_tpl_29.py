"""Templates da live de qui 29/10/2026, no remetente 1864 (Dra. Elaine), todos como UTILITY.
v29i / v29: primeiro envio do dia, com o vídeo dela no cabeçalho (inscritos → grupo; não inscritos → página).
t29: clone do t28_u1 (aprovado Utilidade) com a data de hoje, para falta 1 hora e ao vivo dos não inscritos.
Inscritos em falta 1 hora e ao vivo usam f1i28_u1 e l1i28_u1, que não citam data.
Uso: python3 -I cria_tpl_29.py [nome ...]"""
import json, os, sys, urllib.request
IB, IK = os.environ['INFOBIP_BASE_URL'], os.environ['INFOBIP_API_KEY']
FROM = '5521999871864'
G = 'https://gist.githubusercontent.com/marcospaulo-vss/f22793ba25f3bd9b0c353f39130e44ac/raw/'
DL = 'https://o.guardioesdolegado.com.br/{{1}}'
GRUPO, PAGINA = 'https://sndflw.com/i/sematmout2', 'https://o.guardioesdolegado.com.br/atm1-3x3-api-infobip'
EX_VIDEO = 'https://www.w3schools.com/html/mov_bbb.mp4'  # só para a análise da Meta; o vídeo real vai no envio (mediaUrl)
OI = 'Olá! Aqui é a Dra. Elaine Montenegro.\n\n'
VIDEO = 'No vídeo acima eu explico o número que saiu ontem e o que ele muda no seu patrimônio a partir de janeiro.'
T = {
 'sem_atm_27_2026_10_v29i_u1': ('VIDEO', EX_VIDEO, GRUPO,
   OI + 'Aviso para inscritos: hoje, quinta-feira, 29/10, às 19h30 (horário de Brasília), acontece a Reunião com os Guardiões do Legado, pelo Zoom. ' + VIDEO + '\n\nO link da sala é enviado no grupo dos inscritos.'),
 'sem_atm_27_2026_10_v29_u1': ('VIDEO', EX_VIDEO, PAGINA,
   OI + 'Aviso: hoje, quinta-feira, 29/10, às 19h30 (horário de Brasília), acontece a minha Reunião com os Guardiões do Legado, pelo Zoom. ' + VIDEO + '\n\nConfira mais informações abaixo.'),
 'sem_atm_27_2026_10_t29_u1': ('IMAGE', G + 'sem_atm_27_f1_29.jpg', PAGINA,
   OI + 'Atualização de agenda: hoje, quinta-feira, 29/10, às 19h30 (horário de Brasília), acontece a minha Reunião com os Guardiões do Legado, pelo Zoom. Pauta: o que muda no seu patrimônio a partir de janeiro e o que ainda dá tempo de fazer.\n\nConfira mais informações abaixo.'),
 # u2 (29/10 ~12h20): t29_u1 aprovado MARKETING e v29_u1 indo para MARKETING. Clones exatos dos UTILITY de 28/10, só com a data.
 'sem_atm_27_2026_10_t29_u2': ('IMAGE', G + 'sem_atm_27_f1_29.jpg', PAGINA,
   OI + 'Atualização de agenda: hoje, quinta-feira, 29/10, às 19h30 (horário de Brasília), acontece a minha Reunião com os Guardiões do Legado, pelo Zoom. Pauta: o caso do Rafael e o que as famílias organizadas fazem ainda em vida.\n\nConfira mais informações abaixo.'),
 'sem_atm_27_2026_10_v29_u2': ('VIDEO', EX_VIDEO, PAGINA,
   OI + 'Aviso: a minha Reunião com os Guardiões do Legado é hoje, quinta-feira, 29/10, às 19h30 (horário de Brasília), pelo Zoom.\n\nConfira mais informações abaixo.'),
 # v29i_u2 (29/10 ~12h45): o v29i_u1 foi aprovado MARKETING. Clone exato do h1i28_u1 (UTILITY) só com a data, cabeçalho de vídeo.
 'sem_atm_27_2026_10_v29i_u2': ('VIDEO', EX_VIDEO, GRUPO,
   OI + 'Aviso para inscritos: a Reunião com os Guardiões do Legado é hoje, quinta-feira, 29/10, às 19h30 (horário de Brasília), pelo Zoom. O link da sala é enviado no grupo dos inscritos.\n\nConfira mais informações abaixo.'),
 # f129_u1 (29/10 ~16h): falta 1 hora para NÃO inscritos, no molde do h28_u1 (UTILITY), cabeçalho = manchete do grupo (modelo C).
 'sem_atm_27_2026_10_f129_u1': ('IMAGE', G + 'sem_atm_27_gi20_manchete_c.jpg', PAGINA,
   OI + 'Aviso: a minha Reunião com os Guardiões do Legado começa em 1 hora, hoje, quinta-feira, 29/10, às 19h30 (horário de Brasília), pelo Zoom.\n\nConfira mais informações abaixo.'),
 # u (29/10 ~17h): mesmos textos aprovados, com botão de URL variável (Switchy por peça: api-2910-f1i, f20i, l1i → Zoom; f1, l1 → página).
 'sem_atm_27_2026_10_f1i29_u1': ('IMAGE', G + 'sem_atm_27_gi20_manchete_c.jpg', DL,
   OI + 'Aviso para inscritos: a Reunião com os Guardiões do Legado começa em 1 hora, hoje, às 19h30 (horário de Brasília).\n\nSepare papel e caneta e, se puder, chame quem decide com você. O acesso à sala está no botão abaixo.'),
 'sem_atm_27_2026_10_f20i29_u1': ('IMAGE', G + 'sem_atm_27_gi20_manchete_c.jpg', DL,
   OI + 'Aviso para inscritos: a Reunião com os Guardiões do Legado começa em 20 minutos, às 19h30 (horário de Brasília), pelo Zoom. O acesso à sala está no botão abaixo.'),
 'sem_atm_27_2026_10_l1i29_u1': ('IMAGE', G + 'sem_atm_27_gi20_manchete_c.jpg', DL,
   OI + 'Aviso para inscritos: a Reunião com os Guardiões do Legado está acontecendo agora, pelo Zoom. O acesso à sala está no botão abaixo.\n\nConfira mais informações abaixo.'),
 'sem_atm_27_2026_10_f129_u2': ('IMAGE', G + 'sem_atm_27_gi20_manchete_c.jpg', DL,
   OI + 'Aviso: a minha Reunião com os Guardiões do Legado começa em 1 hora, hoje, quinta-feira, 29/10, às 19h30 (horário de Brasília), pelo Zoom.\n\nConfira mais informações abaixo.'),
 'sem_atm_27_2026_10_l129_u1': ('IMAGE', G + 'sem_atm_27_gi20_manchete_c.jpg', DL,
   OI + 'Atualização de agenda: hoje, quinta-feira, 29/10, às 19h30 (horário de Brasília), acontece a minha Reunião com os Guardiões do Legado, pelo Zoom. Pauta: o caso do Rafael e o que as famílias organizadas fazem ainda em vida.\n\nConfira mais informações abaixo.'),
 # ao vivo para não inscritos sem o Rafael (pedido do Marcos Paulo 17h25: hoje a pauta é a porcentagem). Duas versões; sai a primeira aprovada como Utilidade.
 'sem_atm_27_2026_10_l129_u2': ('IMAGE', G + 'sem_atm_27_l1_29.jpg', DL,
   OI + 'Atualização de agenda: hoje, quinta-feira, 29/10, às 19h30 (horário de Brasília), acontece a minha Reunião com os Guardiões do Legado, pelo Zoom. Pauta: a alíquota de 11,3% aprovada para o novo imposto federal sobre consumo e o que ela muda no seu patrimônio.\n\nConfira mais informações abaixo.'),
 'sem_atm_27_2026_10_l129_u3': ('IMAGE', G + 'sem_atm_27_l1_29.jpg', DL,
   OI + 'Aviso: a minha Reunião com os Guardiões do Legado é hoje, quinta-feira, 29/10, às 19h30 (horário de Brasília), pelo Zoom. Tema: a alíquota de 11,3% do novo imposto federal sobre consumo.\n\nConfira mais informações abaixo.'),
}
H = {'Authorization': 'App ' + IK, 'Content-Type': 'application/json', 'Accept': 'application/json'}
for nome, (fmt, ex, url, txt) in T.items():
    if sys.argv[1:] and nome not in sys.argv[1:]: continue
    body = {'name': nome, 'language': 'pt_BR', 'category': 'UTILITY', 'structure': {
        'header': {'format': fmt, 'example': ex}, 'body': {'text': txt},
        'footer': {'text': 'Para parar de receber mensagens, aperte Sair.'},
        'buttons': [{'type': 'URL', 'text': 'Ver detalhes', 'url': url, **({'example': url.replace('{{1}}', 'api-2910-f1i')} if '{{1}}' in url else {})}, {'type': 'QUICK_REPLY', 'text': 'Sair'}], 'type': 'MEDIA'}}
    req = urllib.request.Request(f'{IB}/whatsapp/2/senders/{FROM}/templates', data=json.dumps(body).encode(), method='POST', headers=H)
    try:
        with urllib.request.urlopen(req, timeout=60) as r: d = json.loads(r.read()); print(nome, r.status, d.get('status'), d.get('category'))
    except urllib.error.HTTPError as e: print(nome, e.code, e.read().decode()[:400])
