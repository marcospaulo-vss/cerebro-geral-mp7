"""E-mail de confirmação (automação 653, campanha 3979, mensagem 7431). Uso: python3 -I confirmacao.py [--subir]"""
import os, sys, json, re, html, urllib.request, urllib.parse
sys.dont_write_bytecode=True; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D); import visual_logo as V
U='https://sndflw.com/i/seminario-2026-12?utm_source=activecampaign&amp;utm_medium=email&amp;utm_campaign=sem-07-2026-12&amp;utm_content=confirmacao'; T='ENTRAR NO GRUPO DO SEMINÁRIO'
ag=V.tb(f'<tr><td style="border:1px solid #f3d3b6;background:#fff8f1;border-radius:14px;padding:18px 22px;color:#222222;font-size:17px;line-height:1.95;{V.FT}" bgcolor="#fff8f1"><strong style="color:{V.B};">Anote na sua agenda:</strong><br>📅 Segunda-feira, 7 de dezembro, às 19h30<br>📅 Terça-feira, 8 de dezembro, às 19h30<br>📅 Quarta-feira, 9 de dezembro, às 19h30<br>📍 YouTube (horário de Brasília)</td></tr>','margin:0 0 24px;border-collapse:separate;')
H=V.pagina('Inscrição confirmada','Os links do Seminário saem só no grupo oficial. Entre agora para não perder.',V.p('Olá, %FIRSTNAME%,')+V.p('Aqui é a Dra. Elaine Montenegro. A sua inscrição no <strong>Seminário de Estruturação Patrimonial da Família</strong> está confirmada. Que bom ter você comigo.')+V.p('<strong>Falta só 1 passo: entrar no grupo oficial do WhatsApp.</strong> É lá, e só lá, que eu envio o link de cada encontro.')+V.b1(U,T)+ag+V.p('Até lá, eu já começo a conversar com você: tem lives e vídeos curtos de aquecimento no meu canal do YouTube. São sobre o que eu mais vejo nas famílias: para quem vai o que você construiu, a conta que fica para os filhos e o que o testamento, a doação e o seguro não resolvem.')+V.p('Só eu e a minha equipe falamos no grupo. Não é grupo de conversa, é o seu canal de acesso ao Seminário.')+V.b3(U,T)+V.p('Eu sempre digo: o patrimônio não destrói as famílias. O que destrói é a falta de organização. Chame quem decide com você e separe papel e caneta. Te espero no dia 7.'),False,'email-00')
open(D+'/../../copy/email/html/confirmacao_v3.html','w').write(H)
if '--subir' in sys.argv:
    C=os.path.expanduser('~/.config/activecampaign/'); BU=open(C+'base_url').read().strip().rstrip('/'); K=open(C+'api_key').read().strip()
    def req(me,c,form=None):
        r=urllib.request.Request(BU+c,data=urllib.parse.urlencode(form).encode() if form else None,method=me,headers={'Api-Token':K})
        with urllib.request.urlopen(r,timeout=60) as x: return json.loads(x.read())
    g=req('GET','/api/3/messages/7431')['message']
    f={'id':'7431','format':'mime','subject':g['subject'],'fromemail':'apoio@advmais.com','fromname':'Elaine Montenegro','reply2':'apoio@advmais.com','priority':'3','charset':'utf-8','encoding':'quoted-printable','htmlconstructor':'editor','html':H,'textconstructor':'editor','text':g['text'],'p[733]':'733'}
    r=req('POST','/admin/api.php?api_action=message_edit&api_output=json',f); g=req('GET','/api/3/messages/7431')['message']
    print(r['result_code'],g['subject'],g['fromname'],g['fromemail'],'logo' if 'sem_07_logo_email' in g['html'] else 'CONFERIR',g['html'].count('seminario-2026-12'))
