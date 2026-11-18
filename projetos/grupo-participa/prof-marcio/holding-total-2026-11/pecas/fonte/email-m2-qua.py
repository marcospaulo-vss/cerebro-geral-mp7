"""HT33, Meteórico 2: e-mails de quarta 18/11 (QUA10, QUA18, QUA21) para a base toda, ordem dele (18/11 ~16h,
"aqui estão os links, envie os e-mails"). Texto do painel (copy/meteorico-m2/m2-email.md) palavra por palavra,
versão aluno (03, 04, 09) e lead (demais). Botões no link o.holdingtotal.com.br/m2-email-NN de cada lista (venda, com o vídeo).
Mesmas listas da M2-EMAIL-2 (716 a 726). sdate em horário de Brasília (API v1).
Uso:
  python3 -I email-m2-qua.py excluir                      # tira os compradores do HT33 das listas 716-726 (refazer antes de cada envio)
  python3 -I email-m2-qua.py PECA <rascunho | AAAA-MM-DD HH:MM> [email-teste]   # PECA = QUA10 | QUA18 | QUA21"""
import json, os, re, subprocess, sys, urllib.parse, urllib.request
H = os.path.expanduser
U = open(H('~/.config/activecampaign/base_url')).read().strip(); K = open(H('~/.config/activecampaign/api_key')).read().strip()
LISTAS = {'716': '03', '717': '04', '718': '09', '719': '02', '720': '05', '721': '06', '722': '07', '723': '08', '724': '10', '725': '11', '726': '12'}
ALUNO = {'03', '04', '09'}
VENDAS = '1nYpo_1PhYRgKQgdE5eAXD02sgixjq8wIt39cSg5TKbM'
PONTE = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../../../../automacao/planilha-local/planilha.py'))
NOME = '%IF !empty($FIRSTNAME)%%FIRSTNAME%%ELSE%Olá%/IF%'
IMG_VIDEO = 'https://gist.githubusercontent.com/marcospaulo-vss/aa50813bc4a2fa1e52bae49a6da26a44/raw/750aa2c31d616dee7af5a96d462f6c645dd31016/ht33_m2_api_video.jpg'
B_VIDEO, B_VENDA = 'Assistir ao vídeo', 'Garantir o meu lugar'

PECAS = {
 'QUA10': {
  'assunto': 'O que eu expliquei hoje às 9h', 'pre': 'O vídeo está aqui. O link fica aberto até as 22h.', 'img': IMG_VIDEO,
  'aluno_abre': f'{NOME}, você faz ou fez parte do Time Holding Brasil, então vou direto ao ponto.', 'lead_abre': f'{NOME},',
  'corpo': ['Nos últimos dois dias eu chamei você para um grupo de WhatsApp. Hoje, às 9h, eu expliquei lá dentro o que o STF decidiu sobre o ITBI na holding, os limites que ainda derrubam a imunidade e em qual célula o imóvel entra para não bater neles.',
            'É importante demais para ficar só no grupo. O vídeo está aqui:', ('BOTAO', B_VIDEO),
            'No final, eu faço um convite: o Holding Total, a minha imersão ao vivo, de sexta a domingo, 20 a 22/11, das 10h às 18h, pelo Zoom, com câmera aberta. Três dias para sair com o método completo de holding familiar.',
            'O link fica aberto até as 22h de hoje.'],
  'aluno_fecho': ['Você já conhece as três células. Na imersão, a decisão do STF entra no método que você já usa.'],
  'lead_fecho': ['Se você quer começar: numa decisão de outubro, ninguém tem dez anos de experiência. Quem começa agora começa junto, e com método.']},
 'QUA18': {
  'assunto': 'O advogado que dizia "é arriscado"', 'pre': 'Uma coisa que eu não falei de manhã. O link fecha às 22h.', 'img': None,
  'aluno_abre': f'{NOME}, você faz ou fez parte do Time Holding Brasil, então vou direto ao ponto.', 'lead_abre': f'{NOME},',
  'corpo': ['Tem uma coisa que eu não falei no vídeo de hoje cedo, e talvez seja a mais importante.',
            'Toda família com imóvel tem um advogado de confiança. Durante anos, quando ela perguntava sobre holding, ouvia dele: "no seu caso é arriscado". Principalmente quem tinha imóvel alugado.',
            'Em outubro, o STF tirou esse argumento da mesa. A imunidade do ITBI na integralização vale qualquer que seja a atividade da empresa. Essa família vai voltar a perguntar, e vai perguntar para quem souber responder. O advogado que continuar dizendo "é arriscado" vai ser preterido.',
            'Mas quem levanta a mão e improvisa também erra. A porta tem limites: o valor pelo qual o imóvel entra, a ordem das células, a diferença entre planejamento e simulação.',
            'A imunidade não é a holding. É a ordem certa das células.',
            'Hoje de manhã eu dei o mapa. No Holding Total, de 20 a 22/11, ao vivo, eu levo você pelo caminho. O link fica aberto até as 22h.'],
  'aluno_fecho': ['Você já conhece o método. Talvez já tenha dito "é arriscado" a algum cliente. Em janeiro, ele volta a perguntar.'],
  'lead_fecho': ['Se você quer começar, comece do lado de quem sabe responder.']},
 'QUA21': {
  'assunto': 'Falta 1 hora', 'pre': 'Às 22h, o link do Holding Total sai do ar.', 'img': None,
  'aluno_abre': f'{NOME}, você faz ou fez parte do Time Holding Brasil, então vou direto ao ponto.', 'lead_abre': f'{NOME},',
  'corpo': ['Falta 1 hora.',
            'Às 22h, o link do Holding Total sai do ar. São três dias comigo, ao vivo, de 20 a 22/11, das 10h às 18h, pelo Zoom, com câmera aberta, para sair com o método completo de holding familiar, já com a decisão do STF sobre o ITBI dentro dele.',
            # garantia trocada pela da copy da sala das 14h (ordem dele 18/11 17h: "agende o falta uma hora"; a do painel contradizia)
            'Se você assistiu ao vídeo e ficou na dúvida, a garantia resolve: são 7 dias de garantia, contados da data da compra. Quem garante hoje assiste aos três dias ainda dentro do prazo.'],
  'aluno_fecho': ['Você é da casa. Te espero lá.'],
  'lead_fecho': ['Quem começa agora começa junto. Te espero lá.']},
}
TD = '<tr><td style="padding:0 28px 18px;color:#222222;font-size:17px;line-height:1.6">{}</td></tr>'
BT = '<tr><td align="center" style="padding:8px 28px 18px"><a href="{l}" style="display:inline-block;background:#FB7D04;color:#FFFFFF;font-size:18px;font-weight:bold;text-decoration:none;padding:16px 36px;border-radius:999px">{t}</a></td></tr>'

def html(p, aluno, link):
    blocos = [p['aluno_abre'] if aluno else p['lead_abre']] + p['corpo'] + (p['aluno_fecho'] if aluno else p['lead_fecho']) + [('BOTAO', B_VENDA)]
    linhas = ''.join(BT.format(l=link, t=b[1]) if isinstance(b, tuple) else TD.format(b) for b in blocos)
    img = (f'<tr><td style="padding:0"><a href="{link}"><img src="{p["img"]}" width="600" alt="A porta do ITBI" style="display:block;width:100%;max-width:600px;height:auto;border:0;border-radius:8px 8px 0 0"></a></td></tr><tr><td style="height:28px"></td></tr>'
           if p['img'] else '<tr><td style="height:28px"></td></tr>')
    return f'''<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width"></head>
<body style="margin:0;background:#F4F2EE;font-family:Arial,Helvetica,sans-serif">
<div style="display:none;max-height:0;overflow:hidden">{p['pre']}</div>
<table width="100%" cellpadding="0" cellspacing="0" style="background:#F4F2EE"><tr><td align="center" style="padding:24px 12px">
<table width="600" cellpadding="0" cellspacing="0" style="max-width:600px;width:100%;background:#FFFFFF;border-radius:8px">
{img}{linhas}
<tr><td align="center" style="padding:0 28px 24px;color:#777777;font-size:13px;line-height:1.5">Se o botão não abrir, use este link:<br><a href="{link}" style="color:#C25F00">{link.replace('https://', '')}</a></td></tr>
<tr><td style="padding:0 28px 18px;color:#222222;font-size:17px;line-height:1.6">Forte abraço,<br>Prof. Marcio</td></tr>
<tr><td style="height:8px"></td></tr>
</table>
<table width="600" cellpadding="0" cellspacing="0" style="max-width:600px;width:100%"><tr><td align="center" style="padding:16px 24px;color:#888888;font-size:11px;line-height:1.5">Prof. Marcio Carvalho de Sá · %SENDER-INFO-SINGLELINE%<br><a href="%UNSUBSCRIBELINK%" style="color:#888888">Não quero mais receber estes e-mails</a></td></tr></table>
</td></tr></table></body></html>'''

def v1(action, data, metodo='POST'):
    q = urllib.parse.urlencode({'api_action': action, 'api_key': K, 'api_output': 'json', **({} if metodo == 'POST' else data)})
    req = urllib.request.Request(f'{U}/admin/api.php?{q}', data=urllib.parse.urlencode(data).encode() if metodo == 'POST' else None, method=metodo)
    return json.load(urllib.request.urlopen(req))

def v3(metodo, path, body=None):
    req = urllib.request.Request(f'{U}/api/3/{path}', data=json.dumps(body).encode() if body is not None else None, method=metodo,
                                 headers={'Api-Token': K, 'Content-Type': 'application/json'})
    return json.load(urllib.request.urlopen(req))

def excluir():
    cv = json.loads(subprocess.run(['python3', '-I', PONTE, 'ler', VENDAS, "'Vendas Aprovadas'!A1:AE1000"], capture_output=True, text=True).stdout)['r']
    ci = {n: i for i, n in enumerate(cv[0])}
    emails = set()
    for x in cv[1:]:
        x = x + [''] * (len(cv[0]) - len(x))
        if any(x) and str(x[ci['Cancelou?']]).strip().upper() != 'SIM' and '@' in str(x[ci['Email']]):
            emails.add(str(x[ci['Email']]).strip().lower())
    tirados = 0
    for e in sorted(emails):
        cs = v3('GET', 'contacts?' + urllib.parse.urlencode({'email': e, 'include': 'contactLists'}))
        for cl in cs.get('contactLists', []):
            if cl['list'] in LISTAS and str(cl['status']) == '1':
                v3('POST', 'contactLists', {'contactList': {'list': cl['list'], 'contact': cl['contact'], 'status': 2}}); tirados += 1
    print(json.dumps({'compradores_com_email': len(emails), 'inscricoes_tiradas': tirados}))

if __name__ == '__main__':
    if sys.argv[1] == 'excluir': excluir(); sys.exit()
    peca, sdate, *teste = sys.argv[1:]
    p = PECAS[peca]; out = []
    for lid, nn in LISTAS.items():
        link = f'https://o.holdingtotal.com.br/m2-email-{nn}'
        aluno = nn in ALUNO
        d = {'format': 'html', 'subject': p['assunto'], 'preheader_text': p['pre'], 'fromemail': 'contato@advmais.com', 'fromname': 'Prof. Marcio Carvalho de Sá',
             'reply2': 'contato@advmais.com', 'priority': '3', 'charset': 'utf-8', 'encoding': 'quoted-printable', 'htmlconstructor': 'editor',
             'html': html(p, aluno, link), 'textconstructor': 'external', f'p[{lid}]': lid}
        m = v1('message_add', d)
        if not m.get('id'): print('msg falhou', nn, m); continue
        v3('PUT', f"messages/{m['id']}", {'message': {'preheader_text': p['pre']}})
        c = {'type': 'single', 'name': f"[holding-total-2026-11] E-MAIL · M2-EMAIL-{peca} · {'ALUNO' if aluno else 'LEAD'} · lista {nn} · qua 18/11",
             'status': '0' if sdate == 'rascunho' else '1', 'public': '1', 'tracklinks': 'all', 'trackreads': '1', 'htmlunsub': '1',
             'sdate': '2026-11-18 00:00:00' if sdate == 'rascunho' else sdate + ':00', f"m[{m['id']}]": '100', f'p[{lid}]': lid}
        r = v1('campaign_create', c)
        res = {'lista': nn, 'campanha': r.get('id'), 'mensagem': m['id'], 'r': r.get('result_message')}
        if teste and r.get('id') and nn in ('09', '07'):
            res['teste'] = v1('campaign_send', {'email': teste[0], 'campaignid': r['id'], 'messageid': m['id'], 'type': 'mime', 'action': 'test'}, 'GET').get('result_message')
        print(json.dumps(res, ensure_ascii=False), flush=True); out.append(res)
    json.dump(out, open(H(f'~/ht-agenda/ht33-m2-email-{peca.lower()}.json'), 'w'))
