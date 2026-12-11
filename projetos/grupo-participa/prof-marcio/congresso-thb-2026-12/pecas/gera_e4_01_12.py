"""tipo: script · atualizado: 2026-12-01
E4 (01/12, 18h): pergunta direta do Marcio aos não confirmados, com a arte do Congresso e os 4 temas do E1.
Cria o link do Switchy voce-vem-ao-congresso-e e grava email_e4.html. Não envia nada.
Uso: python3 -I gera_e4_01_12.py [--link]"""
import json, os, re, sys, urllib.request, urllib.parse
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, D)
from cria_pecas_30_11 import utm, IMG, DOM, TAG
from gera_emails_30_11 import troca, P1, P2, TIT, E1_LINK_RE
SLUG = 'voce-vem-ao-congresso-e'
if '--link' in sys.argv:
    K = open(os.path.expanduser('~/.config/switchy/api_key')).read().strip()
    b = {'link': {'domain': DOM, 'id': SLUG, 'url': utm('activecampaign', 'email', 'convite-4', 'nao-confirmados'), 'title': 'Congresso · email E4 convite', 'tags': [TAG]}}
    r = urllib.request.Request('https://api.switchy.io/v1/links/create', data=json.dumps(b).encode(), method='POST',
                               headers={'Api-Authorization': K, 'Content-Type': 'application/json', 'User-Agent': 'mensageria'})
    print('link', urllib.request.urlopen(r, timeout=60).status)
e4 = open(os.path.join(D, 'email_e1_base.html')).read()
e4 = troca(e4, TIT, '<title>Voc&ecirc; vem ao Congresso?</title>')
ARTE = f'<img src="{IMG}" alt="1&ordm; Congresso Online de Estrutura&ccedil;&atilde;o Patrimonial e de Neg&oacute;cios" width="100%" style="display:block;width:100%;max-width:520px;height:auto;border-radius:8px;margin:0 0 20px 0">'
e4 = troca(e4, P1, ARTE + 'Uma pergunta direta: voc&ecirc; vem ao Congresso? S&atilde;o tr&ecirc;s dias ao vivo, pelo Zoom: sexta 11, s&aacute;bado 12 e domingo 13 de dezembro. At&eacute; agora, eu n&atilde;o recebi a sua confirma&ccedil;&atilde;o.')
e4 = troca(e4, P2, 'Por fazer parte do Aurum, da Platina ou da Implementa&ccedil;&atilde;o Assistida, voc&ecirc; tem isen&ccedil;&atilde;o da taxa de inscri&ccedil;&atilde;o. A isen&ccedil;&atilde;o vale para quem confirmar at&eacute; 10/12. O ingresso para o p&uacute;blico tem R$ 997 como valor de refer&ecirc;ncia.')
e4 = re.sub(E1_LINK_RE, f'https://{DOM}/{SLUG}', e4)
open(os.path.join(D, 'email_e4.html'), 'w').write(e4)
print('e4', len(e4), sorted(set(re.findall(r'https://o\.timeholdingbrasil\.com\.br/[a-z0-9-]+', e4))), 'resto E1:', len(re.findall(E1_LINK_RE, e4)))
