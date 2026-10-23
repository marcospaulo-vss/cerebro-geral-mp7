"""Templates do 3 ao cubo (25 a 27/10) da recuperação de grupo do PB, no 2976 da Dra. Elaine.
Um template por dia serve aos dois públicos: o fim do link do botão é variável (MQL patrimonio-brasil, GERAL leLpKuo5JJnax63biG07).
Uso: python3 -I cria-tpl-3-ao-cubo.py [nome]   (sem nome cria os três)"""
import json, os, sys, urllib.request
IB, IK, FROM = os.environ['INFOBIP_BASE_URL'], os.environ['INFOBIP_API_KEY'], '5521977052976'
IMG = 'https://gist.githubusercontent.com/marcospaulo-vss/e09793edc0d59dcf45f504d949a8b8b7/raw/pb_rec_grupo_mql.jpg'
T = {
 'pb_2026_11_rec_3c_d1': 'Aviso de inscrição: {{1}}, sua inscrição no Seminário Patrimônio Brasil está confirmada para 09, 10 e 11/11, às 19h30. Identificamos que o seu acesso ao grupo de participantes ainda não foi concluído. É por esse grupo que saem o link das transmissões, os materiais de cada dia e os avisos de horário. Para concluir, use o botão abaixo.',
 'pb_2026_11_rec_3c_d2': 'Atualização do seu cadastro: {{1}}, a agenda do Seminário Patrimônio Brasil (09, 10 e 11/11, às 19h30) e os avisos de horário já estão sendo enviados no grupo de participantes. O seu acesso ao grupo segue pendente. Confira mais informações no botão abaixo.',
 'pb_2026_11_rec_3c_d3': 'Comunicado aos inscritos: {{1}}, consta uma pendência no seu cadastro do Seminário Patrimônio Brasil: o acesso ao grupo de participantes ainda não foi feito. Sem o grupo, você não recebe o link das transmissões de 09, 10 e 11/11. A entrada leva poucos segundos. Acesse pelo botão abaixo.',
}
for nome, txt in T.items():
    if len(sys.argv) > 1 and nome not in sys.argv[1:]: continue
    body = {'name': nome, 'language': 'pt_BR', 'category': 'UTILITY', 'structure': {
        'header': {'format': 'IMAGE', 'example': IMG}, 'body': {'text': txt, 'examples': ['Maria']},
        'footer': {'text': 'Para parar de receber, aperte Sair'},
        'buttons': [{'type': 'URL', 'text': 'Acessar o grupo', 'url': 'https://sndflw.com/i/{{1}}', 'example': 'https://sndflw.com/i/patrimonio-brasil'},
                    {'type': 'QUICK_REPLY', 'text': 'Sair'}], 'type': 'MEDIA'}}
    req = urllib.request.Request(f'{IB}/whatsapp/2/senders/{FROM}/templates', data=json.dumps(body).encode(), method='POST',
        headers={'Authorization': 'App ' + IK, 'Content-Type': 'application/json', 'Accept': 'application/json'})
    try:
        with urllib.request.urlopen(req, timeout=60) as r: d = json.loads(r.read()); print(nome, r.status, d.get('status'), d.get('category'))
    except urllib.error.HTTPError as e: print(nome, e.code, e.read().decode()[:500])
