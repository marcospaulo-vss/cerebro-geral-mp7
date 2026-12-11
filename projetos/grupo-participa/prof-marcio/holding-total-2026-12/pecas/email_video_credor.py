"""tipo: script · atualizado: 2026-12-08
E-mail do vídeo "O que acontece se o credor vier atrás das quotas?" (email-yt-01), teste A/B por lote no ActiveCampaign.
Mesma base do Meteórico (11 listas do AC, bases 01–07 e 09–12 do Victor, só e-mail válido). Split nativo do AC:
A e B saem cada um para uma fatia (lote 1); depois da espera, o vencedor (mais aberturas) vai para o restante (lote 2).
Copy: ../copy/video-credor-quotas.md. Estado em ~/.local/share/ht34/email_video_credor.json (fora do git).
Uso: python3 -I email_video_credor.py --teste | --criar "AAAA-MM-DD HH:MM" | --ver"""
import html as Hh, json, os, sys, urllib.parse, urllib.request
C = os.path.expanduser('~/.config/activecampaign/'); U = open(C + 'base_url').read().strip().rstrip('/'); K = open(C + 'api_key').read().strip()
X = os.path.expanduser('~/.local/share/ht34/'); ST = X + 'email_video_credor.json'; S = json.load(open(ST)) if os.path.exists(ST) else {}
LISTAS = json.load(open(X + 'email_ac.json'))['listas']  # base -> id da lista
LINK = 'https://o.holdingtotal.com.br/credor-vier-atras-das-quotas-e'
THUMB = 'https://i.ytimg.com/vi/X7hRwAwIRls/maxresdefault.jpg'
PRE = 'As 4 portas que a cláusula não fecha (e que quase ninguém explica ao cliente).'
ASSUNTO = {'A': 'A quota doada com impenhorabilidade foi penhorada. Como?',
           'B': 'O que acontece se o credor vier atrás das quotas?'}
TESTE_PARA = ['marcospaulo@advmais.com', 'arthur@advmais.com']  # testes vão também para o Arthur (pedido do Marcos, 08/12)
LOTE, ESPERA = 15, 2  # % para A e para B no lote 1; horas até escolher o vencedor (aberturas)
P = ['%IF !empty($FIRSTNAME)%%FIRSTNAME%%ELSE%Olá%/IF%, imagine a cena.',
     'O seu cliente fez tudo certo: montou a holding, doou as quotas aos filhos e gravou a doação com cláusula de impenhorabilidade. Saiu do escritório tranquilo, achando que o patrimônio da família estava protegido.',
     'Anos depois, chega uma execução fiscal contra o filho. E a quota é penhorada assim mesmo.',
     'Não é erro do juiz. Está no artigo 184 do Código Tributário Nacional.',
     'A cláusula de impenhorabilidade parece um superpoder. Mas existem <b>quatro portas que ela não fecha</b>. E, se você monta holding para os seus clientes, precisa conhecer cada uma delas antes que o credor conheça.',
     'Gravei um vídeo novo no canal sobre isso. Em menos de 10 minutos, eu mostro:',
     'LISTA',
     'BOTAO',
     'Uma dessas portas pega muita gente boa: a que se abre quando o dinheiro da holding e o da família viram uma coisa só. Assista até o fim e confira se algum cliente seu está nessa situação hoje.',
     'Forte abraço,<br><b>Prof. Marcio Carvalho de Sá</b>',
     '<i>P.S.: No fim do vídeo eu deixo um material gratuito para você usar com o seu cliente: a cláusula de impenhorabilidade comentada, com os limites anotados ao lado de cada linha. O link está na descrição do vídeo.</i>']
ITENS = ['o que a cláusula realmente protege, e por que ela parece blindar tudo;',
         'as quatro portas que ficam abertas, com o artigo de lei de cada uma;',
         'por que proteção não é blindagem, e por que prometer blindagem ao cliente é andar para trás.']
THUMB_PLAY = 'https://storage.sendflow.pro/temp/sendapi-uploads/Aio89bRO1kRK04YffONkJaYGWe73/37978fe8-faa5-4b54-986c-42500d09a878/ht34_video_credor_thumb_play.jpg'
AVATAR = 'https://storage.sendflow.pro/temp/sendapi-uploads/Aio89bRO1kRK04YffONkJaYGWe73/e9021a3a-5850-4549-ae35-59de7390cd08/ht34_video_credor_avatar.png'
TITULO = 'O que acontece se o credor vier atrás das quotas?'
F = "font-family:Roboto,'Helvetica Neue',Arial,sans-serif"
def botao(grande=False):  # botão vermelho no estilo do YouTube, com o ícone de play
    p, fs = ('15px 34px', '17px') if grande else ('10px 18px', '14px')
    return (f'<a href="{LINK}" style="display:inline-block;background:#FF0000;color:#FFFFFF;{F};font-size:{fs};font-weight:500;text-decoration:none;padding:{p};border-radius:999px;white-space:nowrap">'
            '&#9654;&nbsp; Assistir no YouTube</a>')
def html():  # identidade do YouTube: fundo claro, Roboto, vermelho #FF0000, thumb com play, linha do canal
    td = f'<tr><td style="padding:0 24px 16px;color:#0F0F0F;{F};font-size:16px;line-height:1.6">%s</td></tr>'; corpo = []
    for p in P:
        if p == 'LISTA': corpo.append(td % ('<ul style="margin:0;padding-left:22px">' + ''.join(f'<li style="margin-bottom:6px">{i}</li>' for i in ITENS) + '</ul>'))
        elif p == 'BOTAO': corpo.append(f'<tr><td align="center" style="padding:8px 24px 24px">{botao(True)}</td></tr>')
        else: corpo.append(td % p)
    topo = (f'<tr><td style="padding:20px 24px 14px"><table cellpadding="0" cellspacing="0"><tr>'
            '<td style="width:30px;height:21px;background:#FF0000;border-radius:6px;text-align:center;color:#FFFFFF;font-size:11px;line-height:21px">&#9654;</td>'
            f'<td style="padding-left:10px;color:#0F0F0F;{F};font-size:15px;font-weight:700;letter-spacing:-.2px">Novo vídeo no canal</td></tr></table></td></tr>'
            f'<tr><td style="padding:0 24px"><a href="{LINK}"><img src="{THUMB_PLAY}" width="552" alt="{TITULO}" style="width:100%;max-width:552px;border-radius:12px;display:block;border:0"></a></td></tr>'
            f'<tr><td style="padding:14px 24px 4px;color:#0F0F0F;{F};font-size:20px;line-height:1.35;font-weight:700"><a href="{LINK}" style="color:#0F0F0F;text-decoration:none">{TITULO}</a></td></tr>'
            '<tr><td style="padding:10px 24px 20px"><table width="100%" cellpadding="0" cellspacing="0"><tr>'
            f'<td width="44" valign="middle"><img src="{AVATAR}" width="40" height="40" alt="" style="border-radius:50%;display:block"></td>'
            f'<td valign="middle" style="{F};padding-left:6px"><div style="color:#0F0F0F;font-size:14px;font-weight:600">Prof. Marcio Carvalho de Sá</div><div style="color:#606060;font-size:13px">Holding Familiar · 7:22 · novo</div></td>'
            f'<td align="right" valign="middle">{botao()}</td></tr></table></td></tr>'
            '<tr><td style="padding:0 24px 22px"><div style="height:1px;background:#E5E5E5;line-height:1px">&nbsp;</div></td></tr>')
    return ('<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width">'
            '<link href="https://fonts.googleapis.com/css2?family=Roboto:wght@400;500;700&display=swap" rel="stylesheet"></head>\n'
            f'<body style="margin:0;background:#F2F2F2;{F}">\n<div style="display:none;max-height:0;overflow:hidden">{Hh.escape(PRE, quote=False)}</div>\n'
            '<table width="100%" cellpadding="0" cellspacing="0" style="background:#F2F2F2"><tr><td align="center" style="padding:24px 12px">\n'
            '<table width="600" cellpadding="0" cellspacing="0" style="max-width:600px;width:100%;background:#FFFFFF;border-radius:14px">\n' + topo + ''.join(corpo) +
            '<tr><td style="height:6px"></td></tr>\n</table>\n<table width="600" cellpadding="0" cellspacing="0" style="max-width:600px;width:100%">'
            f'<tr><td align="center" style="padding:16px 24px;color:#909090;{F};font-size:11px;line-height:1.5">Prof. Marcio Carvalho de Sá · %SENDER-INFO-SINGLELINE%<br><a href="%UNSUBSCRIBELINK%" style="color:#909090">Não quero mais receber estes e-mails</a></td></tr></table>\n</td></tr></table></body></html>')
def texto():
    import re
    t = '\n\n'.join(('\n'.join('- ' + i for i in ITENS) if p == 'LISTA' else ('Assistir no YouTube: ' + LINK if p == 'BOTAO' else p)) for p in P)
    return re.sub(r'<[^>]+>', '', t.replace('<br>', '\n')).replace('%IF !empty($FIRSTNAME)%%FIRSTNAME%%ELSE%Olá%/IF%', '%FIRSTNAME%')
def salva(): json.dump(S, open(ST, 'w'))
def v1(a, d): return json.load(urllib.request.urlopen(urllib.request.Request(f'{U}/admin/api.php?api_action={a}&api_output=json', data=urllib.parse.urlencode(d).encode(), headers={'Api-Token': K}), timeout=150))
def v3(r): return json.loads(urllib.request.urlopen(urllib.request.Request(U + '/api/3/' + r, headers={'Api-Token': K}), timeout=120).read())
def msg(v):
    k = 'msg_' + v
    if k in S: return S[k]
    d = {'format': 'html', 'subject': ASSUNTO[v], 'fromemail': 'contato@advmais.com', 'fromname': 'Prof. Marcio Carvalho de Sá', 'reply2': 'contato@advmais.com', 'priority': '3', 'charset': 'utf-8',
         'encoding': 'quoted-printable', 'htmlconstructor': 'editor', 'html': html(), 'textconstructor': 'editor', 'text': texto()}
    for l in LISTAS.values(): d[f'p[{l}]'] = l
    S[k] = v1('message_add', d)['id']; salva()
    req = urllib.request.Request(f'{U}/api/3/messages/{S[k]}', method='PUT', data=json.dumps({'message': {'preheader_text': PRE}}).encode(), headers={'Api-Token': K, 'Content-Type': 'application/json'}); urllib.request.urlopen(req, timeout=60)
    return S[k]
def base_camp(nome, sdate, status, ms):
    d = {'name': nome, 'sdate': sdate, 'status': status, 'public': '0', 'tracklinks': 'all', 'trackreads': '1', 'htmlunsub': '1'}
    for l in LISTAS.values(): d[f'p[{l}]'] = l
    return d, ms
if __name__ == '__main__':
    a = sys.argv
    if '--teste' in a:
        for v in 'AB':
            m = msg(v); l = list(LISTAS.values())[0]
            if 'teste_' + v not in S:
                S['teste_' + v] = v1('campaign_create', {'type': 'single', 'name': f'[holding-total-2026-12] E-MAIL · VÍDEO CREDOR · {v} · TESTE v2', 'status': '0', 'public': '0', 'tracklinks': 'all', 'trackreads': '1', 'htmlunsub': '1', 'sdate': '2026-12-31 23:59:00', f'p[{l}]': l, f'm[{m}]': '100'})['id']; salva()
            for e in (a[a.index('--para') + 1].split(',') if '--para' in a else TESTE_PARA):
                r = v1('campaign_send', {'email': e, 'campaignid': S['teste_' + v], 'messageid': m, 'type': 'mime', 'action': 'test'})
                print('teste', v, ASSUNTO[v], '->', e, r.get('result_message'))
    if '--criar' in a:
        q = a[a.index('--criar') + 1] + ':00'
        if 'camp' in S: print('já existe', S['camp']); sys.exit()
        d = {'type': 'split', 'name': '[holding-total-2026-12] E-MAIL · VÍDEO CREDOR E QUOTAS · A/B por lote (email-yt-01)', 'sdate': q, 'status': '1', 'public': '0',
             'tracklinks': 'all', 'trackreads': '1', 'htmlunsub': '1', 'split_type': 'read', 'split_offset': str(ESPERA), 'split_offset_type': 'hour',
             f"m[{msg('A')}]": str(LOTE), f"m[{msg('B')}]": str(LOTE)}
        for l in LISTAS.values(): d[f'p[{l}]'] = l
        r = v1('campaign_create', d); print(r); S['camp'] = r.get('id'); salva()
    if '--ver' in a and 'camp' in S:
        c = v3(f"campaigns/{S['camp']}")['campaign']; print({k: c.get(k) for k in ('id', 'type', 'status', 'sdate', 'split_type', 'split_winner_awaiting', 'split_offset', 'split_offset_type', 'send_amt', 'total_amt')})
