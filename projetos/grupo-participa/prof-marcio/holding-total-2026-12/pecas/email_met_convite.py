"""tipo: script · atualizado: 2026-12-08
E-mail de convite do Meteórico da base (Onda 3 HT34, ClickUp 17tya5159ty), copy do artefato do Arthur "Mensageria Onda 3 HT34".
Três versões: A (alunos THB, listas 03 e 04), MP (compradores do Método Perfeito, lista 01, com a isenção) e B (ex-alunos THB, lista 09).
Link do grupo rastreado por canal: sndflw.com/l/holding-2027-e. Sem citar Holding Total (regra da tarefa até sexta 9h).
Estado em ~/.local/share/ht34/email_met.json (fora do git).
Uso: python3 -I email_met_convite.py --teste | --agendar "AAAA-MM-DD HH:MM" (horário de Brasília) | --ver"""
import json, os, re, sys, urllib.parse, urllib.request
C = os.path.expanduser('~/.config/activecampaign/'); U = open(C + 'base_url').read().strip().rstrip('/'); K = open(C + 'api_key').read().strip()
ST = os.path.expanduser('~/.local/share/ht34/email_met.json'); S = json.load(open(ST)) if os.path.exists(ST) else {}
LINK = 'https://sndflw.com/l/holding-2027-e'
TESTE_PARA = ['marcospaulo@advmais.com', 'arthur@advmais.com']
NOME = '%IF !empty($FIRSTNAME)%%FIRSTNAME%%ELSE%Olá%/IF%'
F = "font-family:Arial,Helvetica,sans-serif"
LISTA_GRUPO = lambda x: ('• três vídeos, cortes da palestra que eu dei no encontro de agosto: ' + x + ';<br>'
    '• uma página de conteúdo para você assistir com calma (o link está na descrição do grupo);<br>'
    '• na sexta, 11/12, às 9h, um vídeo meu explicando ' + ('em detalhe ' if 'primeira' in x else '') + 'o que mudou no modelo, e um convite que ' + ('eu preparei só para quem está no grupo.' if 'primeira' in x else 'é só para quem está no grupo.'))
INTRO_A = ['Agora que o ano está acabando, tem um assunto muito importante, e ele é seu.',
  '%s, e quem está comigo precisa estar por dentro disso para começar o ano do jeito certo: as mudanças que aconteceram no modelo de três células.',
  'Eu falo disso desde agosto, quando levei o assunto ao encontro presencial do Time Holding Brasil, em São Paulo, com membros dos maiores escritórios de holding familiar do país. Reforcei muito nos últimos meses. Mesmo assim, sei que nem todo mundo conseguiu acompanhar com calma.',
  'E não tem como começar 2027 atuando com holding sem entender o que está acontecendo. O cliente que chega em janeiro vai pedir uma estrutura feita para as regras de agora.',
  'Por isso eu abri um grupo fechado de WhatsApp só para alunos e ex-alunos. Lá dentro:',
  LISTA_GRUPO('a primeira já está lá quando você entra, a segunda chega na quarta e a terceira na quinta, às 7h30'),
  'A porta do grupo fecha na sexta às 8h30. Depois disso, não entra mais ninguém.', 'BOTAO']
V = {
 'A': {'listas': ['750', '751'], 'assunto': 'As três células mudaram. Você precisa estar por dentro antes de 2027',
       'pre': 'Abri um grupo fechado só para alunos. Conteúdo todo dia e, na sexta às 9h, o que mudou.',
       'p': [x.replace('%s', 'Você está no Time Holding Brasil') for x in INTRO_A]},
 'MP': {'listas': ['748'], 'assunto': 'As três células mudaram. Você precisa estar por dentro antes de 2027',
       'pre': 'Abri um grupo fechado só para alunos. Conteúdo todo dia e, na sexta às 9h, o que mudou.',
       'p': [x.replace('%s', 'Você foi meu aluno no Método Perfeito') for x in INTRO_A] + ['Você que é do Método Perfeito já tem a sua isenção, como eu prometi. No grupo, na sexta, você confirma a sua vaga.']},
 'B': {'listas': ['755'], 'assunto': 'O modelo de três células que você aprendeu mudou',
       'pre': 'Um grupo fechado só para ex-alunos, com conteúdo até sexta. A porta fecha sexta 8h30.',
       'p': ['Faz um tempo que a gente não conversa, e eu estou te escrevendo por um motivo específico.',
             'Você passou pelo Time Holding Brasil. Aprendeu comigo o modelo de três células. E esse modelo passou por mudanças em 2026.',
             'Eu levei essas mudanças ao encontro presencial do Time Holding Brasil em agosto, em São Paulo. Elas nasceram do que a gente viu nos últimos meses nas holdings feitas pelo país, e eu venho reforçando isso desde então com quem está no time. Quem saiu antes de agosto não ouviu.',
             'Agora que o ano está acabando, isso importa mais. Não tem como começar 2027 atuando com holding, ou querendo voltar a atuar, com um desenho que já precisa de ajuste.',
             'Então eu abri um grupo fechado de WhatsApp só para alunos e ex-alunos. Lá dentro:',
             LISTA_GRUPO('a nova era da holding familiar (já está lá), o que mudou no comportamento do fisco (quarta) e uma pergunta sobre a doação de quotas que quase ninguém está fazendo (quinta)'),
             'A porta fecha na sexta às 8h30.', 'BOTAO',
             'Se você está atuando com holding, vale para conferir o que já entregou. Se parou, vale para voltar com o desenho atual.']}}
FIM = ['Holding Familiar é método, não é improviso.', 'Forte abraço,<br><b>Prof. Marcio</b>']
def html(v):
    td = f'<tr><td style="padding:0 28px 16px;color:#1a1a1a;{F};font-size:16px;line-height:1.6">%s</td></tr>'
    bt = (f'<tr><td align="center" style="padding:6px 28px 22px"><a href="{LINK}" style="display:inline-block;background:#25D366;color:#ffffff;{F};font-size:17px;font-weight:bold;'
          'text-decoration:none;padding:15px 34px;border-radius:999px">Entrar no grupo</a></td></tr>')
    corpo = ''.join(bt if p == 'BOTAO' else td % p for p in ['%IF !empty($FIRSTNAME)%Olá, %FIRSTNAME%.%ELSE%Olá.%/IF%'] + V[v]['p'] + FIM)
    return ('<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width"></head>'
            f'<body style="margin:0;background:#f4f4f4;{F}"><div style="display:none;max-height:0;overflow:hidden">{V[v]["pre"]}</div>'
            '<table width="100%" cellpadding="0" cellspacing="0" style="background:#f4f4f4"><tr><td align="center" style="padding:24px 12px">'
            '<table width="600" cellpadding="0" cellspacing="0" style="max-width:600px;width:100%;background:#ffffff;border-radius:10px"><tr><td style="height:22px"></td></tr>' + corpo +
            '</table><table width="600" cellpadding="0" cellspacing="0" style="max-width:600px;width:100%">'
            f'<tr><td align="center" style="padding:16px 24px;color:#909090;{F};font-size:11px;line-height:1.5">Prof. Marcio · Time Holding Brasil · %SENDER-INFO-SINGLELINE%<br><a href="%UNSUBSCRIBELINK%" style="color:#909090">Não quero mais receber estes e-mails</a></td></tr></table>'
            '</td></tr></table></body></html>')
def texto(v):
    t = '\n\n'.join('Entrar no grupo: ' + LINK if p == 'BOTAO' else p for p in ['Olá, %FIRSTNAME%.'] + V[v]['p'] + FIM)
    return re.sub(r'<[^>]+>', '', t.replace('<br>', '\n'))
def salva(): json.dump(S, open(ST, 'w'))
def v1(a, d): return json.load(urllib.request.urlopen(urllib.request.Request(f'{U}/admin/api.php?api_action={a}&api_output=json', data=urllib.parse.urlencode(d).encode(), headers={'Api-Token': K}), timeout=150))
def v3(r): return json.loads(urllib.request.urlopen(urllib.request.Request(U + '/api/3/' + r, headers={'Api-Token': K}), timeout=120).read())
def msg(v):
    k = 'msg_' + v
    if k in S: return S[k]
    d = {'format': 'html', 'subject': V[v]['assunto'], 'fromemail': 'contato@advmais.com', 'fromname': 'Prof. Marcio | Time Holding Brasil', 'reply2': 'contato@advmais.com',
         'priority': '3', 'charset': 'utf-8', 'encoding': 'quoted-printable', 'htmlconstructor': 'editor', 'html': html(v), 'textconstructor': 'editor', 'text': texto(v)}
    for l in V[v]['listas']: d[f'p[{l}]'] = l
    S[k] = v1('message_add', d)['id']; salva()
    urllib.request.urlopen(urllib.request.Request(f'{U}/api/3/messages/{S[k]}', method='PUT', data=json.dumps({'message': {'preheader_text': V[v]['pre']}}).encode(),
                           headers={'Api-Token': K, 'Content-Type': 'application/json'}), timeout=60)
    return S[k]
if __name__ == '__main__':
    a = sys.argv
    if '--html' in a:
        for v in V: open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fonte', 'met', f'email_{v}.html'), 'w').write(html(v))
    if '--teste' in a:
        for v in V:
            m = msg(v); l = V[v]['listas'][0]
            if 'teste_' + v not in S:
                S['teste_' + v] = v1('campaign_create', {'type': 'single', 'name': f'[holding-total-2026-12] E-MAIL · METEÓRICO DA BASE · CONVITE {v} · TESTE', 'status': '0', 'public': '0',
                                     'tracklinks': 'all', 'trackreads': '1', 'htmlunsub': '1', 'sdate': '2026-12-31 23:59:00', f'p[{l}]': l, f'm[{m}]': '100'})['id']; salva()
            for e in TESTE_PARA:
                r = v1('campaign_send', {'email': e, 'campaignid': S['teste_' + v], 'messageid': m, 'type': 'mime', 'action': 'test'})
                print('teste', v, '->', e, r.get('result_message'))
    if '--agendar' in a:
        q = a[a.index('--agendar') + 1] + ':00'
        for v in V:
            if 'camp_' + v in S: print('já existe', v, S['camp_' + v]); continue
            d = {'type': 'single', 'name': f'[holding-total-2026-12] E-MAIL · METEÓRICO DA BASE · CONVITE {v} (email-met-01{v.lower()})', 'sdate': q, 'status': '1', 'public': '0',
                 'tracklinks': 'all', 'trackreads': '1', 'htmlunsub': '1', f'm[{msg(v)}]': '100'}
            for l in V[v]['listas']: d[f'p[{l}]'] = l
            r = v1('campaign_create', d); S['camp_' + v] = r.get('id'); salva(); print(v, r.get('id'), r.get('result_message'))
    if '--ver' in a:
        for v in V:
            if 'camp_' + v in S:
                c = v3(f"campaigns/{S['camp_' + v]}")['campaign']; print(v, {k: c.get(k) for k in ('id', 'status', 'sdate', 'send_amt', 'total_amt')})
