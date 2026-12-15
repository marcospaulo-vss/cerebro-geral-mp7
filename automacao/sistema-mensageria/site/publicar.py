"""Publica o sistema de mensageria na Hostinger do Marcos Paulo (site estático). É o único endereço em uso desde 15/12:
https://mensageria.grupoparticipa.app.br (e o antigo ideal-orangered-meerkat-89.hostingersite.com, até o novo responder).
A página é lida do fluxo da tela no n8n pela API (o endereço público da tela no n8n foi desligado em 15/12).
Os dados e as ações continuam nos webhooks do n8n (aceitam chamada de outro domínio).
Chave da API da Hostinger só em ~/.config/hostinger/api_token; nunca neste repositório.
Uso: python3 -I publicar.py --gerar   (só monta e confere, sem enviar)
     python3 -I publicar.py --enviar  (monta, confere e publica nos dois endereços)"""
import io, json, os, re, sys, urllib.request
D = os.path.dirname(os.path.abspath(__file__)); SAIDA = os.path.expanduser('~/.local/share/painel-site'); C = os.path.expanduser('~/.config/hostinger/')
modo = sys.argv[1] if len(sys.argv) > 1 else '--gerar'; assert modo in ('--gerar', '--enviar'), __doc__
# a página vem do nó "Tela" do fluxo "[sem-07-2026-12] PAINEL · tela" (lido pela API do n8n, com o fluxo desligado): é ali que
# sobe_painel.py e patch_ativacao.py gravam; o tela.html do repositório está atrás (falta a aba Ativação do HT34)
NK = open(os.path.expanduser('~/.config/n8n/api_key')).read().strip(); WF = 'hO1I6Xqv8kzLMVyL'
wf = json.load(urllib.request.urlopen(urllib.request.Request('https://n8n.grupoparticipa.app.br/api/v1/workflows/' + WF, headers={'X-N8N-API-KEY': NK}), timeout=90))
html = next(n for n in wf['nodes'] if n['name'] == 'Tela')['parameters']['responseBody']
# conferências: página inteira, endereços absolutos, nada de chave, telefone ou e-mail dentro
assert '</html>' in html and "RAIZ='https://n8n.grupoparticipa.app.br/webhook/painel-seminario'" in html, 'página incompleta ou endereço do n8n mudou'
assert '%%' not in re.sub(r'data:[^"\')]+', '', html), 'sobrou marcador sem preencher'
for nome, rx in (('chave', r'(api[_-]?key|service_role|Bearer\s+[A-Za-z0-9._-]{20,}|X-N8N-API-KEY)'), ('telefone', r'\b55\d{2}9\d{8}\b'), ('e-mail', r'[\w.+-]+@(?!advmais\.com)[\w-]+\.[\w.]+')):
    achado = re.findall(rx, re.sub(r'data:[^"\')]+', '', html), re.I)
    assert not achado, f'parei: a página tem {nome} ({achado[:2]})'
os.makedirs(SAIDA, exist_ok=True); open(SAIDA + '/index.html', 'w').write(html)
print('montado', SAIDA + '/index.html', f'{len(html.encode()) // 1024} KB')
if modo == '--gerar': sys.exit()
# publicação pela API da Hostinger: zip -> upload (TUS) -> deploy (o deploy troca o site inteiro; este site só tem o painel)
import zipfile
SITES, CONTA = ('mensageria.grupoparticipa.app.br', 'ideal-orangered-meerkat-89.hostingersite.com'), 'u542688653'
K = open(C + 'api_token').read().strip(); API = 'https://developers.hostinger.com/api/hosting/v1'
def req(m, u, b=None, h=None):
    r = urllib.request.Request(u, data=b, method=m, headers=h or {'Authorization': 'Bearer ' + K, 'Content-Type': 'application/json', 'Accept': 'application/json', 'User-Agent': 'mensageria'})
    x = urllib.request.urlopen(r, timeout=120); return x.status, x.read()
buf = io.BytesIO()
with zipfile.ZipFile(buf, 'w', zipfile.ZIP_DEFLATED) as z: z.writestr('index.html', html); z.writestr('.htaccess', open(D + '/.htaccess').read())
zipb = buf.getvalue()
for SITE in SITES:
    up = json.loads(req('POST', API + '/files/upload-urls', json.dumps({'username': CONTA, 'domain': SITE}).encode())[1])
    th = {'X-Auth': up['auth_key'], 'X-Auth-Rest': up['rest_auth_key'], 'Tus-Resumable': '1.0.0', 'User-Agent': 'mensageria'}
    req('POST', up['url'] + '/site.zip?override=true', b'', {**th, 'Upload-Length': str(len(zipb)), 'Upload-Offset': '0'})
    req('PATCH', up['url'] + '/site.zip?override=true', zipb, {**th, 'Content-Type': 'application/offset+octet-stream', 'Upload-Offset': '0'})
    print('deploy:', req('POST', f'{API}/accounts/{CONTA}/websites/{SITE}/deploy', json.dumps({'archive_path': 'site.zip'}).encode())[1].decode())
    import time
    for _ in range(12):
        time.sleep(10)
        try: pg = urllib.request.urlopen(urllib.request.Request(f'https://{SITE}/', headers={'User-Agent': 'mensageria'}), timeout=60).read().decode()
        except Exception: pg = ''
        if pg == html: print('no ar e igual:', f'https://{SITE}/'); break
    else: print('ATENÇÃO:', SITE, 'ainda não mostra a página nova (DNS ou deploy em andamento); conferir')
