"""Templates das lives de aquecimento do PB (Lives 2 a 4), no 2976, com os nomes de quem está na live como variável
(orientação da Ana Vieira, 28/10: citar só quem participa, sem dizer se a Dra. Elaine está ou não).
live_hoje e live_1hora: no grupo, botão para a live. live_aovivo: todos, botão para a live.
live_grupo_hoje e live_grupo_1hora: inscritos fora do grupo, botão para o grupo do público (VIP patrimonio-brasil, GERAL leLpKuo5JJnax63biG07).
Uso: python3 -I cria-tpl-lives.py [nome ...]   (remetente lido de ~/.config/infobip/remetente_2976)"""
import json, os, sys, urllib.request
IB, IK = os.environ['INFOBIP_BASE_URL'], os.environ['INFOBIP_API_KEY']
FROM = open(os.path.expanduser('~/.config/infobip/remetente_2976')).read().strip()
so = sys.argv[1:]
EX_IMG = 'https://gist.githubusercontent.com/marcospaulo-vss/e09793edc0d59dcf45f504d949a8b8b7/raw/pb_rec_grupo_esp.jpg'
NOMES, TEMA2 = 'Deyse Engel Brandt, Anthony Sodré e Renan Martins', 'Como falar de herança com a família sem virar briga?'
YT = ('https://www.youtube.com/watch?v={{1}}', 'https://www.youtube.com/watch?v=c_mM1GfBEcg')
GR = ('https://sndflw.com/i/{{1}}', 'https://sndflw.com/i/patrimonio-brasil')
T = {
 'pb_2026_11_live_hoje': ('Lembrete da sua inscrição: {{1}}, hoje, {{2}}, às 19h30 (horário de Brasília), nós estaremos ao vivo no YouTube na live do Seminário Patrimônio Brasil, com {{3}}.\n\nTema: "{{4}}".\n\nO acesso à transmissão está no botão abaixo.',
                          ['Maria', 'quarta, 28/10', NOMES, TEMA2], 'Assistir à live', YT),
 'pb_2026_11_live_1hora': ('Lembrete da sua inscrição: {{1}}, falta 1 hora. Às 19h30 (horário de Brasília), nós estaremos ao vivo no YouTube com {{2}}, na live do Seminário Patrimônio Brasil.\n\nTema: "{{3}}".\n\nO acesso à transmissão está no botão abaixo.',
                           ['Maria', NOMES, TEMA2], 'Assistir à live', YT),
 'pb_2026_11_live_aovivo': ('Atualização da sua inscrição: {{1}}, a live do Seminário Patrimônio Brasil com {{2}} começou agora, ao vivo no YouTube.\n\nTema: "{{3}}".\n\nEntre pelo botão abaixo.',
                            ['Maria', NOMES, TEMA2], 'Entrar na live', YT),
 'pb_2026_11_live_grupo_hoje': ('Lembrete da sua inscrição: {{1}}, hoje, {{2}}, às 19h30 (horário de Brasília), tem live do Seminário Patrimônio Brasil com {{3}}.\n\nO seu acesso ao grupo de participantes ainda está pendente. É no grupo que os participantes recebem os avisos e os materiais de cada encontro, até as aulas de 09, 10 e 11/11.\n\nToque no botão abaixo para concluir o seu acesso.',
                                ['Maria', 'quarta, 28/10', NOMES], 'Concluir meu acesso', GR),
 'pb_2026_11_live_grupo_1hora': ('Lembrete da sua inscrição: {{1}}, falta 1 hora para a live do Seminário Patrimônio Brasil com {{2}}, às 19h30 (horário de Brasília).\n\nO seu acesso ao grupo de participantes ainda não foi concluído. Faltam poucos dias para as aulas de 09, 10 e 11/11, e é pelo grupo que os participantes recebem os avisos e os materiais de cada encontro.\n\nToque no botão abaixo para concluir o seu acesso.',
                                 ['Maria', NOMES], 'Concluir meu acesso', GR),
}
H = {'Authorization': 'App ' + IK, 'Content-Type': 'application/json', 'Accept': 'application/json'}
for nome, (txt, ex, botao, (url, url_ex)) in T.items():
    if so and nome not in so: continue
    body = {'name': nome, 'language': 'pt_BR', 'category': 'UTILITY', 'structure': {
        'header': {'format': 'IMAGE', 'example': EX_IMG}, 'body': {'text': txt, 'examples': ex},
        'footer': {'text': 'Para parar de receber, aperte Sair'},
        'buttons': [{'type': 'URL', 'text': botao, 'url': url, 'example': url_ex}, {'type': 'QUICK_REPLY', 'text': 'Sair'}], 'type': 'MEDIA'}}
    req = urllib.request.Request(f'{IB}/whatsapp/2/senders/{FROM}/templates', data=json.dumps(body).encode(), method='POST', headers=H)
    try:
        with urllib.request.urlopen(req, timeout=60) as r: d = json.loads(r.read()); print(nome, r.status, d.get('status'), d.get('category'))
    except urllib.error.HTTPError as e: print(nome, e.code, e.read().decode()[:500])
