"""Publica o painel de mensageria na Hostinger do Marcos Paulo (site estático).
A página é a mesma que o n8n serve: este script baixa a versão no ar, confere e envia por FTP com TLS.
Os dados e o login continuam no n8n (os webhooks aceitam chamada de outro domínio).
Acesso FTP só em ~/.config/hostinger/ (ftp_host, ftp_usuario, ftp_senha, ftp_pasta); nunca neste repositório.
Uso: python3 -I publicar.py --gerar   (só monta e confere, sem enviar)
     python3 -I publicar.py --enviar  (monta, confere e publica)"""
import ftplib, io, os, re, sys, urllib.request
ORIGEM = 'https://n8n.grupoparticipa.app.br/webhook/painel-seminario'
D = os.path.dirname(os.path.abspath(__file__)); SAIDA = os.path.expanduser('~/.local/share/painel-site'); C = os.path.expanduser('~/.config/hostinger/')
modo = sys.argv[1] if len(sys.argv) > 1 else '--gerar'; assert modo in ('--gerar', '--enviar'), __doc__
html = urllib.request.urlopen(urllib.request.Request(ORIGEM, headers={'User-Agent': 'mensageria'}), timeout=90).read().decode()
# conferências: página inteira, endereços absolutos, nada de chave, telefone ou e-mail dentro
assert '</html>' in html and "RAIZ='https://n8n.grupoparticipa.app.br/webhook/painel-seminario'" in html, 'página incompleta ou endereço do n8n mudou'
assert '%%' not in re.sub(r'data:[^"\')]+', '', html), 'sobrou marcador sem preencher'
for nome, rx in (('chave', r'(api[_-]?key|service_role|Bearer\s+[A-Za-z0-9._-]{20,}|X-N8N-API-KEY)'), ('telefone', r'\b55\d{2}9\d{8}\b'), ('e-mail', r'[\w.+-]+@(?!advmais\.com)[\w-]+\.[\w.]+')):
    achado = re.findall(rx, re.sub(r'data:[^"\')]+', '', html), re.I)
    assert not achado, f'parei: a página tem {nome} ({achado[:2]})'
os.makedirs(SAIDA, exist_ok=True); open(SAIDA + '/index.html', 'w').write(html)
print('montado', SAIDA + '/index.html', f'{len(html.encode()) // 1024} KB')
if modo == '--gerar': sys.exit()
ler = lambda n: open(C + n).read().strip()
ftp = ftplib.FTP_TLS(ler('ftp_host'), timeout=60); ftp.login(ler('ftp_usuario'), ler('ftp_senha')); ftp.prot_p(); ftp.cwd(ler('ftp_pasta'))
for nome, dados in (('.htaccess', open(D + '/.htaccess', 'rb').read()), ('index.html.novo', html.encode())):
    ftp.storbinary('STOR ' + nome, io.BytesIO(dados))
ftp.rename('index.html.novo', 'index.html')  # troca de uma vez: ninguém vê página pela metade
print('publicado:', sorted(ftp.nlst())); ftp.quit()
