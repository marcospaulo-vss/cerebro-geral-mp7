"""Templates da semana de aquecimento do PB (26/10 a 04/11), no 2976 da Dra. Elaine.
aq_agenda: primeiro toque, botão para o grupo (fim do link variável: MQL patrimonio-brasil, GERAL leLpKuo5JJnax63biG07).
aq_live: dias de live, botão para a live no YouTube (fim do link variável = id do vídeo).
Uso: python3 -I cria-tpl-aquecimento.py <remetente> [nome]   (remetente = número completo do 2976; sem nome cria os dois)"""
import json, os, sys, urllib.request
IB, IK = os.environ['INFOBIP_BASE_URL'], os.environ['INFOBIP_API_KEY']
FROM, *so = sys.argv[1:]
GIST = 'https://gist.githubusercontent.com/marcospaulo-vss/e09793edc0d59dcf45f504d949a8b8b7/raw/'
TEMA1 = 'Como a reeleição do presidente Lula vai afetar o patrimônio da sua família?'
T = {
 'pb_2026_11_aq_agenda': (GIST + 'pb_aq_agenda_escura_live1.jpg',
   'Atualização da sua inscrição: {{1}}, antes das aulas do Seminário Patrimônio Brasil, em 09, 10 e 11/11, acontecem 4 lives no YouTube, sempre às 19h30 (horário de Brasília). A primeira é hoje, 26/10, com o tema "' + TEMA1 + '". As datas e os temas de todas estão no botão abaixo.',
   ['Maria'], 'Quero assistir', 'https://sndflw.com/i/{{1}}', 'https://sndflw.com/i/patrimonio-brasil'),
 'pb_2026_11_aq_live': (GIST + 'pb_aq_live1_hoje.jpg',
   'Lembrete da sua inscrição: {{1}}, a transmissão de {{2}} do Seminário Patrimônio Brasil começa às 19h30 (horário de Brasília), ao vivo no YouTube. Tema: "{{3}}". O acesso está no botão abaixo.',
   ['Maria', 'hoje, segunda, 26/10', TEMA1], 'Assistir à live', 'https://www.youtube.com/watch?v={{1}}', 'https://www.youtube.com/watch?v=ZqeIRZK-GQI'),
}
for nome, (img, txt, ex, botao, url, url_ex) in T.items():
    if so and nome not in so: continue
    body = {'name': nome, 'language': 'pt_BR', 'category': 'UTILITY', 'structure': {
        'header': {'format': 'IMAGE', 'example': img}, 'body': {'text': txt, 'examples': ex},
        'footer': {'text': 'Para parar de receber, aperte Sair'},
        'buttons': [{'type': 'URL', 'text': botao, 'url': url, 'example': url_ex},
                    {'type': 'QUICK_REPLY', 'text': 'Sair'}], 'type': 'MEDIA'}}
    req = urllib.request.Request(f'{IB}/whatsapp/2/senders/{FROM}/templates', data=json.dumps(body).encode(), method='POST',
        headers={'Authorization': 'App ' + IK, 'Content-Type': 'application/json', 'Accept': 'application/json'})
    try:
        with urllib.request.urlopen(req, timeout=60) as r: d = json.loads(r.read()); print(nome, r.status, d.get('status'), d.get('category'))
    except urllib.error.HTTPError as e: print(nome, e.code, e.read().decode()[:500])
