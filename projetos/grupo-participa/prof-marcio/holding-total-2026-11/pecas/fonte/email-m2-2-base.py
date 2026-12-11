"""HT33, Meteórico 2: M2-EMAIL-2 (ter 17/11 19h30) para a base toda (ordem dele, 17/11 ~16h).
Texto colado por ele (versão aluno do painel), palavra por palavra; arte Migalhas; botão para o grupo do meteórico
pelo link email-NN de cada lista (planilha de links trackeados). Mesmas listas da M2-EMAIL-1 (716 a 726).
Assunto e pré-cabeçalho do painel (M2-EMAIL-2). sdate em horário de Brasília (API v1).
Uso: python3 -I email-m2-2-base.py <rascunho | AAAA-MM-DD HH:MM> [email-teste]"""
import json, os, sys, urllib.parse, urllib.request
H = os.path.expanduser
U = open(H('~/.config/activecampaign/base_url')).read().strip(); K = open(H('~/.config/activecampaign/api_key')).read().strip()
LISTAS = {'716': '03', '717': '04', '718': '09', '719': '02', '720': '05', '721': '06', '722': '07', '723': '08', '724': '10', '725': '11', '726': '12'}
ALUNO = {'03', '04', '09'}
ASSUNTO = 'A porta que o STF abriu para a holding'
PRE = 'Amanhã, às 9h. A entrada no grupo fecha às 8h30.'
IMG = 'https://gist.githubusercontent.com/marcospaulo-vss/aa50813bc4a2fa1e52bae49a6da26a44/raw/6090e704e79430e5e30eb16ca8dc70d90115f505/ht33_m2_api1_migalhas.jpg'
P = ('%IF !empty($FIRSTNAME)%%FIRSTNAME%%ELSE%Olá%/IF%, você faz ou fez parte do Time Holding Brasil, então vou direto ao ponto.',
     'Em outubro, o STF confirmou que a imunidade do ITBI, na hora de levar o imóvel para a holding, vale qualquer que seja a atividade da empresa. Inclusive para a holding que aluga imóvel.',
     'A família que ouvia "no seu caso é arriscado" agora tem uma porta aberta. Mas essa porta tem limites, e quem não conhece os limites erra.',
     'Se você já atua com holding: seu cliente vai ligar perguntando.<br>Se você quer começar: numa decisão de outubro, ninguém tem dez anos de experiência.',
     'Você já conhece as três células. Amanhã, quarta, às 9h, eu mostro no meu grupo de WhatsApp onde estão os limites e em qual delas o imóvel entra. Quem estiver lá às 9h assiste primeiro e recebe o plano de 7 dias para o primeiro cliente de holding, disponível só para quem estiver no grupo.',
     'A entrada no grupo fecha amanhã às 8h30.')
TD = '<tr><td style="padding:0 28px 18px;color:#222222;font-size:17px;line-height:1.6">{}</td></tr>'

def html(link):
    return f'''<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width"></head>
<body style="margin:0;background:#F4F2EE;font-family:Arial,Helvetica,sans-serif">
<div style="display:none;max-height:0;overflow:hidden">{PRE}</div>
<table width="100%" cellpadding="0" cellspacing="0" style="background:#F4F2EE"><tr><td align="center" style="padding:24px 12px">
<table width="600" cellpadding="0" cellspacing="0" style="max-width:600px;width:100%;background:#FFFFFF;border-radius:8px">
<tr><td style="padding:0"><a href="{link}"><img src="{IMG}" width="600" alt="O STF abriu a porta do ITBI na holding" style="display:block;width:100%;max-width:600px;height:auto;border:0;border-radius:8px 8px 0 0"></a></td></tr>
<tr><td style="height:28px"></td></tr>
{''.join(TD.format(p) for p in P)}
<tr><td align="center" style="padding:8px 28px 14px"><a href="{link}" style="display:inline-block;background:#FB7D04;color:#FFFFFF;font-size:18px;font-weight:bold;text-decoration:none;padding:16px 36px;border-radius:999px">Quero entrar no grupo</a></td></tr>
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

if __name__ == '__main__':
    sdate, *teste = sys.argv[1:]
    out = []
    for lid, nn in LISTAS.items():
        link = f'https://o.holdingtotal.com.br/email-{nn}'
        d = {'format': 'html', 'subject': ASSUNTO, 'preheader_text': PRE, 'fromemail': 'contato@advmais.com', 'fromname': 'Prof. Marcio Carvalho de Sá',
             'reply2': 'contato@advmais.com', 'priority': '3', 'charset': 'utf-8', 'encoding': 'quoted-printable', 'htmlconstructor': 'editor',
             'html': html(link), 'textconstructor': 'external', f'p[{lid}]': lid}
        m = v1('message_add', d)
        if not m.get('id'): print('msg falhou', nn, m); continue
        urllib.request.urlopen(urllib.request.Request(f"{U}/api/3/messages/{m['id']}", data=json.dumps({'message': {'preheader_text': PRE}}).encode(),
                                                      method='PUT', headers={'Api-Token': K, 'Content-Type': 'application/json'}))
        tipo = 'ALUNO' if nn in ALUNO else 'LEAD'
        c = {'type': 'single', 'name': f'[holding-total-2026-11] E-MAIL · M2-EMAIL-2-BASE · {tipo} · lista {nn} · ter 17/11 19h30', 'status': '0' if sdate == 'rascunho' else '1',
             'public': '1', 'tracklinks': 'all', 'trackreads': '1', 'htmlunsub': '1', 'sdate': '2026-11-17 00:00:00' if sdate == 'rascunho' else sdate + ':00',
             f"m[{m['id']}]": '100', f'p[{lid}]': lid}
        r = v1('campaign_create', c)
        res = {'lista': nn, 'campanha': r.get('id'), 'mensagem': m['id'], 'r': r.get('result_message')}
        if teste and r.get('id') and nn in ('09', '07'):
            t = v1('campaign_send', {'email': teste[0], 'campaignid': r['id'], 'messageid': m['id'], 'type': 'mime', 'action': 'test'}, 'GET')
            res['teste'] = t.get('result_message')
        print(json.dumps(res, ensure_ascii=False), flush=True); out.append(res)
    json.dump(out, open(H('~/ht-agenda/ht33-m2-email2-base.json'), 'w'))
