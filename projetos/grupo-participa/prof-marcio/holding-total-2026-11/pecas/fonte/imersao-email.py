"""HT33, Imersão (20 a 22/11): e-mails da planilha [HT 33] DISPAROS para a lista 731 (tag holding-total-2026-11-imersao).
Texto do doc da coluna COPY palavra por palavra; único ajuste por ordem dele (19/11 17h30): link da secretaria → o.holdingtotal.com.br/suporte_ht.
Uso: python3 -I imersao-email.py PECA teste <email>   |   python3 -I imersao-email.py PECA agora | "AAAA-MM-DD HH:MM" (Brasília)"""
import html as H_, json, os, re, sys, time, urllib.parse, urllib.request
H = os.path.expanduser
U = open(H('~/.config/activecampaign/base_url')).read().strip(); K = open(H('~/.config/activecampaign/api_key')).read().strip()
LISTA = '731'
SUP = 'https://o.holdingtotal.com.br/suporte_ht'
PECAS = {
 'VESPERA': {
  'nome': 'Lembrete de é amanhã', 'assunto': 'Prepare-se para o Holding Total - Nosso Evento Transformador Começa Amanhã!', 'pre': 'Amanhã damos início ao Holding Total.',
  'blocos': [
   'Olá, %FIRSTNAME%!',
   'Aqui é o Marcio Carvalho de Sá, e quero te lembrar que amanhã damos início ao <b>Holding Total</b>! Estou muito empolgado para compartilhar com você tudo o que nossa equipe preparou, em uma experiência que certamente vai transformar a forma como você atua. Este é o momento para uma imersão total, e gostaria que você se preparasse para absorver ao máximo cada conhecimento que vamos explorar juntos.',
   ('H', '🗓️ Datas e Horários'),
   '<b>Dias:</b> 20, 21 e 22 de Novembro<br><b>Horário:</b> das 10h às 18h<br><b>Local:</b> Zoom (link disponível na sua área de membros)<br><b>Acesso:</b> Utilize seu e-mail cadastrado como login e a senha inicial é: 12345678 (caso não tenha alterado).',
   ('L', 'https://holdingtotal.obv.io/'),
   ('H', '📅 Programação Completa'),
   'Cada dia foi estruturado para uma jornada profunda nos temas essenciais da Holding Familiar, com estratégias práticas e exercícios que você poderá aplicar no seu escritório imediatamente.',
   '<b>Credenciamento:</b> a partir das 9h, quando a sala fica disponível - aproveite para conectar-se com antecedência e começar a interagir!',
   'Caso tenha dificuldade nos chame mandando uma mensagem pelo WhatsApp da secretaria no link abaixo',
   ('L', SUP),
   '<b>Início do Evento:</b> Pontualmente às 10h<br><b>Encerramento:</b> Em torno das 19h (com intervalos programados)',
   ('H', '💡 Como se Preparar para a Imersão:'),
   '<b>Reserve seu espaço:</b> Garanta um ambiente tranquilo e livre de distrações, para que você possa estar 100% focado.',
   '<b>Esteja abastecido(a):</b> Traga água e lanches para manter a energia. E se puder, já deixe a comida encomendada para o almoço – assim você não perderá nenhum detalhe!',
   '<b>Imersão total:</b> Este evento foi pensado para ser uma virada de chave na sua advocacia. Permita-se mergulhar fundo e aproveite essa oportunidade ao máximo.',
   ('H', '❓ Espaço para Dúvidas e Networking'),
   'Ao longo dos três dias, teremos momentos dedicados para tirar dúvidas e esclarecer cada ponto importante. Também vamos abrir espaço para <b>networking</b> com outros profissionais comprometidos como você. Esta é uma chance valiosa de expandir sua rede de contatos e aprender com as experiências de outros colegas.',
   'Estou ansioso para embarcar nessa jornada ao seu lado e para vê-lo(a) sair desse evento com uma nova visão e estratégias reais para a sua advocacia.',
   'Nos vemos amanhã!',
   'Um forte abraço,<br>Prof. Marcio Carvalho de Sá']},
}
# Ordem dele 19/11 18h50: check-in do Óbvio "no mesmo padrão" do grupo (hoje 20h, 21h30, 22h; amanhã 6h, 7h). Texto do lembrete de check-in do grupo.
CK = 'https://o.holdingtotal.com.br/faca-seu-checkin-e'
def _ck(nome, assunto, abre):
    return {'nome': nome, 'assunto': assunto, 'pre': 'Sem o check-in no Óbvio, o seu acesso não é liberado.', 'blocos': [
        'Olá, %FIRSTNAME%!', abre,
        '<b>Lembrete importante:</b> só vai conseguir acessar a imersão quem fizer o check-in no Óbvio. Sem o check-in, o seu acesso não é liberado.',
        ('H', 'Como fazer o check-in'),
        '1. Clique no link abaixo.<br>2. Entre com o mesmo e-mail que você usou na compra.<br>3. Na primeira vez, a senha é 12345678.<br>4. Confirme a sua presença.',
        ('L', CK), 'Se você já fez, está tudo certo.', 'Um forte abraço,<br>Prof. Marcio Carvalho de Sá']}
PECAS['CK20'] = _ck('Check-in 19/11 20h', 'Amanhã, às 10h: já fez o seu check-in?', 'Amanhã, às 10h, começamos o Holding Total.')
PECAS['CK2130'] = _ck('Check-in 19/11 21h30', 'Faltam poucas horas: confirme o seu check-in', 'Faltam poucas horas para a imersão. Amanhã, às 10h, começamos.')
PECAS['CK22'] = _ck('Check-in 19/11 22h', 'Último lembrete de hoje: o seu check-in', 'Último lembrete de hoje: amanhã, às 10h, começamos.')
PECAS['CK06'] = _ck('Check-in 20/11 6h', 'É hoje, às 10h: faça o seu check-in', 'Bom dia! É hoje: às 10h, começamos o Holding Total.')
PECAS['CK07'] = _ck('Check-in 20/11 7h', 'Hoje, às 10h: a sala abre às 9h', 'Hoje, às 10h, começamos. A sala abre às 9h.')

TD = '<tr><td style="padding:0 28px 16px;color:#222222;font-size:16px;line-height:1.6">{}</td></tr>'
TH = '<tr><td style="padding:8px 28px 10px;color:#111111;font-size:19px;font-weight:bold;line-height:1.4">{}</td></tr>'
TL = '<tr><td style="padding:0 28px 16px;font-size:16px;line-height:1.6"><a href="{0}" style="color:#C25F00">{0}</a></td></tr>'

def html(p):
    linhas = ''.join(TH.format(b[1]) if isinstance(b, tuple) and b[0] == 'H' else TL.format(b[1]) if isinstance(b, tuple) else TD.format(b) for b in p['blocos'])
    return f'''<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width"></head>
<body style="margin:0;background:#F4F2EE;font-family:Arial,Helvetica,sans-serif">
<div style="display:none;max-height:0;overflow:hidden">{p['pre']}</div>
<table width="100%" cellpadding="0" cellspacing="0" style="background:#F4F2EE"><tr><td align="center" style="padding:24px 12px">
<table width="600" cellpadding="0" cellspacing="0" style="max-width:600px;width:100%;background:#FFFFFF;border-radius:8px">
<tr><td style="height:28px"></td></tr>{linhas}<tr><td style="height:8px"></td></tr></table>
<table width="600" cellpadding="0" cellspacing="0" style="max-width:600px;width:100%"><tr><td align="center" style="padding:16px 24px;color:#888888;font-size:11px;line-height:1.5">Prof. Marcio Carvalho de Sá · %SENDER-INFO-SINGLELINE%<br><a href="%UNSUBSCRIBELINK%" style="color:#888888">Não quero mais receber estes e-mails</a></td></tr></table>
</td></tr></table></body></html>'''

def v1(action, data, metodo='POST'):
    q = urllib.parse.urlencode({'api_action': action, 'api_key': K, 'api_output': 'json', **({} if metodo == 'POST' else data)})
    req = urllib.request.Request(f'{U}/admin/api.php?{q}', data=urllib.parse.urlencode(data).encode() if metodo == 'POST' else None, method=metodo)
    return json.load(urllib.request.urlopen(req, timeout=120))

def v3(metodo, path, body=None):
    req = urllib.request.Request(f'{U}/api/3/{path}', data=json.dumps(body).encode() if body is not None else None, method=metodo,
                                 headers={'Api-Token': K, 'Content-Type': 'application/json'})
    return json.load(urllib.request.urlopen(req, timeout=120))

def mensagem(p):
    m = v1('message_add', {'format': 'html', 'subject': p['assunto'], 'preheader_text': p['pre'], 'fromemail': 'contato@advmais.com', 'fromname': 'Prof. Marcio Carvalho de Sá',
                           'reply2': 'contato@advmais.com', 'priority': '3', 'charset': 'utf-8', 'encoding': 'quoted-printable', 'htmlconstructor': 'editor',
                           'html': html(p), 'textconstructor': 'external', f'p[{LISTA}]': LISTA})
    v3('PUT', f"messages/{m['id']}", {'message': {'preheader_text': p['pre']}})
    return m['id']

if __name__ == '__main__':
    peca, modo, *resto = sys.argv[1:]
    p = PECAS[peca]
    ativos = v3('GET', f'contacts?listid={LISTA}&status=1&limit=1')['meta']['total']
    mid = mensagem(p)
    if modo == 'teste':
        c = v1('campaign_create', {'type': 'single', 'name': f"[holding-total-2026-11] E-MAIL · IMERSÃO · {p['nome']} · TESTE", 'status': '0', 'public': '0',
                                   'sdate': time.strftime('%Y-%m-%d %H:%M:00'), f'm[{mid}]': '100', f'p[{LISTA}]': LISTA})
        r = v1('campaign_send', {'email': resto[0], 'campaignid': c['id'], 'messageid': mid, 'type': 'mime', 'action': 'test'}, 'GET')
        print(json.dumps({'lista_ativos': ativos, 'campanha_rascunho': c.get('id'), 'mensagem': mid, 'teste': r.get('result_message')}, ensure_ascii=False)); sys.exit()
    sdate = time.strftime('%Y-%m-%d %H:%M:00', time.localtime(time.time() + 120)) if modo == 'agora' else modo + ':00'
    c = v1('campaign_create', {'type': 'single', 'name': f"[holding-total-2026-11] E-MAIL · IMERSÃO · {p['nome']}", 'status': '1', 'public': '1',
                               'tracklinks': 'all', 'trackreads': '1', 'htmlunsub': '1', 'sdate': sdate, f'm[{mid}]': '100', f'p[{LISTA}]': LISTA})
    print(json.dumps({'lista_ativos': ativos, 'campanha': c.get('id'), 'mensagem': mid, 'sdate': sdate, 'r': c.get('result_message')}, ensure_ascii=False))
