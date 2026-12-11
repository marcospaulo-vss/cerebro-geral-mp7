"""tipo: script · atualizado: 2026-12-02
E5 (02/12, 18h): carta curta do Marcio aos não confirmados, com outro ângulo e outro visual (texto simples, sem o bloco do E1).
Ângulo: os colegas confirmaram desde ontem (dado do AC: 79 → 218 pré-inscritos entre 01/12 18h e 02/12 10h30).
Temas e datas: os do E1. Cria o link do Switchy ja-passamos-de-200-e e grava email_e5.html. Não envia nada.
Uso: python3 -I gera_e5_02_12.py [--link]"""
import json, os, sys, urllib.request
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, D)
from cria_pecas_30_11 import utm, DOM, TAG
SLUG = 'ja-passamos-de-200-e'
if '--link' in sys.argv:
    K = open(os.path.expanduser('~/.config/switchy/api_key')).read().strip()
    b = {'link': {'domain': DOM, 'id': SLUG, 'url': utm('activecampaign', 'email', 'convite-5', 'nao-confirmados'), 'title': 'Congresso · email E5 convite', 'tags': [TAG]}}
    r = urllib.request.Request('https://api.switchy.io/v1/links/create', data=json.dumps(b).encode(), method='POST',
                               headers={'Api-Authorization': K, 'Content-Type': 'application/json', 'User-Agent': 'mensageria'})
    print('link', urllib.request.urlopen(r, timeout=60).status)
P = 'margin:0 0 16px 0;font-family:Arial,Helvetica,sans-serif;font-size:16px;line-height:25px;color:#1D1D1B'
PAR = [
    'Ol&aacute;, %FIRSTNAME%.',
    'Desde ontem &agrave; noite, mais de 140 colegas do Aurum, da Platina e da Implementa&ccedil;&atilde;o Assistida confirmaram presen&ccedil;a no 1&ordm; Congresso Online de Estrutura&ccedil;&atilde;o Patrimonial e de Neg&oacute;cios. J&aacute; passamos de 200 confirmados.',
    'S&atilde;o tr&ecirc;s dias ao vivo, pelo Zoom: sexta 11, s&aacute;bado 12 e domingo 13 de dezembro. Nos pain&eacute;is: Sess&atilde;o de Viabilidade, IA, Fiscaliza&ccedil;&atilde;o e Imunidade do ITBI.',
    'A sua confirma&ccedil;&atilde;o ainda n&atilde;o chegou. Como voc&ecirc; faz parte do programa, a taxa de inscri&ccedil;&atilde;o tem isen&ccedil;&atilde;o para quem confirmar at&eacute; 10/12.',
]
BOT = (f'<a href="https://{DOM}/{SLUG}" target="_blank" style="display:inline-block;background:#d45a05;color:#ffffff;'
       'font-family:Arial,Helvetica,sans-serif;font-size:16px;font-weight:700;line-height:18px;text-decoration:none;'
       'padding:16px 30px;border-radius:8px">Confirmar minha presen&ccedil;a</a>')
html = ('<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
        '<title>J&aacute; passamos de 200 confirmados</title></head><body style="margin:0;padding:0;background:#f6f4f1">'
        '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:#f6f4f1"><tr><td align="center" style="padding:24px 12px">'
        '<table role="presentation" width="600" cellpadding="0" cellspacing="0" style="width:100%;max-width:600px;background:#ffffff;border-radius:10px">'
        '<tr><td style="padding:32px">'
        + ''.join(f'<p style="{P}">{t}</p>' for t in PAR)
        + f'<p style="margin:8px 0 24px 0">{BOT}</p>'
        + f'<p style="{P};margin:0">Prof. Marcio Carvalho de S&aacute;</p>'
        '</td></tr></table>'
        '<p style="margin:16px 0 0 0;font-family:Arial,Helvetica,sans-serif;font-size:12px;line-height:18px;color:#8a8580">'
        'Voc&ecirc; recebe este e-mail porque faz parte de um programa do Time Holding Brasil. '
        '<a href="%UNSUBSCRIBELINK%" style="color:#8a8580">Descadastrar</a></p>'
        '</td></tr></table></body></html>')
open(os.path.join(D, 'email_e5.html'), 'w').write(html)
print('e5', len(html), html.count(SLUG), 'link(s)')
