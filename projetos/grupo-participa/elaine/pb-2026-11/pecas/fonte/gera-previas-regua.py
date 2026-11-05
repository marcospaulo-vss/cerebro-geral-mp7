"""Prévias da régua de 05 a 15/11 (API, grupo e e-mail) e HTML final de cada e-mail, a partir das copies em cpl/.
Sai <saida>/previas.json (entrada do gera-previa.js) e cpl/<fase>/email/html/<codigo>.html (pronto para o ActiveCampaign).
Arte que ainda não existe entra como quadro "A GERAR", só na prévia; no HTML final vira comentário.
Uso: python3 -I gera-previas-regua.py <pasta-do-projeto> <manifesto.json> <saida>"""
import html as H, json, os, re, sys, unicodedata
raiz, man, saida = sys.argv[1:]
F = "font-family:Arial,Helvetica,sans-serif;"
IMG = os.path.join(raiz, 'copy/api/imagens')
os.makedirs(saida, exist_ok=True)

def citacao(md):
    return '\n'.join(l[1:].lstrip() if l != '>' else '' for l in md.split('\n') if l.startswith('>')).strip()
def campo(md, nome):
    m = re.search(r'\*\*' + nome + r':\*\*\s*(.+)', md); return m.group(1).strip() if m else ''
def ficha(md, nome):
    m = re.search(r'^\| ' + nome + r' \| (.*) \|$', md, re.M); return m.group(1).strip() if m else ''
def hora(h):
    m = re.match(r'^(\d{1,2})h(\d\d)?$', h or ''); return f'{int(m.group(1)):02d}:{m.group(2) or "00"}' if m else ''

quadros = {}
def arte(valor):
    """devolve (caminho da imagem na prévia, nome publicado, rótulo, existe)"""
    v = (valor or '').strip()
    if not v or v == '—': return None, None, '', False
    m = re.match(r'`([^`]+)`(.*)', v)
    if m and 'a gerar' not in m.group(2):
        return os.path.join(IMG, m.group(1)), m.group(1), m.group(1), True
    rotulo = m.group(1) if m else v.strip('[]')
    chave = 'ph_' + re.sub(r'\W+', '_', unicodedata.normalize('NFKD', rotulo.lower().replace('.jpg', '')).encode('ascii', 'ignore').decode()).strip('_')
    quadros[chave] = dict(id=chave, tipo='quadro', rotulo=rotulo, titulo='ARTE A GERAR' if m else 'A RECEBER')
    return os.path.join(saida, chave + '.jpg'), chave + '.jpg', rotulo, False

def inl(s):
    return re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', H.escape(s, quote=False)).replace('\n', '<br>')
def email(md, p, img_prev):
    assunto, pre, texto = campo(md, 'Assunto'), campo(md, 'Pré-cabeçalho'), citacao(md)
    link = p['botao'].replace('`', '').split(' · ')[0].strip() or '#'
    selo = ficha(md, 'Dia').upper()
    blocos = [b.strip() for b in re.split(r'\n\s*\n', texto) if b.strip()]
    corpo = ''
    for i, b in enumerate(blocos):
        bt = re.fullmatch(r'\*\*\[(.+?)\]\*\*', b)
        if bt:
            corpo += (f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="margin:8px 0 26px 0;"><tr><td align="center" bgcolor="#EF7D00" style="border-radius:12px;background:#EF7D00;">'
                      f'<a href="{H.escape(link)}" style="display:block;padding:20px 18px;color:#FFFFFF;font-size:19px;font-weight:700;letter-spacing:1px;text-decoration:none;{F}">{H.escape(bt.group(1)).upper()} &rarr;</a></td></tr></table>\n')
        elif i == len(blocos) - 1 and b.startswith('Time Patrimônio'):
            corpo += f'<p style="margin:0 0 24px 0;color:#121110;font-size:18px;font-weight:700;font-family:Georgia,\'Times New Roman\',serif;">{H.escape(b)}</p>\n'
        else:
            corpo += f'<p style="margin:0 0 18px 0;color:#2B2629;font-size:17px;line-height:1.7;{F}">{inl(b)}</p>\n'
    def miolo(img):
        return f'''<table role="presentation" width="600" cellpadding="0" cellspacing="0" border="0" style="width:600px;max-width:600px;background:#FFFDFA;border-radius:16px;overflow:hidden;">
<tr><td style="background:#121110;padding:20px 40px;"><p style="margin:0;color:#FFFFFF;font-size:22px;font-family:Georgia,'Times New Roman',serif;">Patrimônio <i>Brasil</i><span style="color:#EF7D00;">.</span></p>
<p style="margin:4px 0 0 0;color:#EF7D00;font-size:11px;font-weight:700;letter-spacing:3px;{F}">SEMINÁRIO PATRIMÔNIO BRASIL</p></td></tr>
{img}<tr><td style="padding:30px 40px 8px 40px;">
<p style="margin:0 0 6px 0;color:#EF7D00;font-size:13px;font-weight:700;letter-spacing:2px;{F}">{H.escape(selo)}</p>
<h1 style="margin:0 0 24px 0;color:#121110;font-size:28px;line-height:1.25;font-weight:700;font-family:Georgia,'Times New Roman',serif;">{H.escape(assunto)}</h1>
{corpo}</td></tr>
<tr><td align="center" style="padding:18px 40px 28px 40px;border-top:1px solid #EFE8DF;">
<p style="margin:0 0 6px 0;color:#8C8279;font-size:12px;line-height:1.6;{F}">%SENDER-INFO-SINGLELINE%</p>
<p style="margin:0;color:#8C8279;font-size:12px;line-height:1.6;{F}">Você recebe este e-mail porque se inscreveu no Seminário Patrimônio Brasil. <a href="%UNSUBSCRIBELINK%" style="color:#8C8279;text-decoration:underline;">Não quero mais receber</a>.</p>
</td></tr></table>'''
    a_prev, _, rotulo, existe = img_prev
    final_img = (f'<!-- ARTE A ENTRAR AQUI: {H.escape(rotulo)} -->\n' if rotulo else '')
    prev_img = (f'<tr><td><img src="file://{a_prev}" width="600" style="display:block;width:100%"></td></tr>\n' if a_prev else '')
    final = f'''<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{H.escape(assunto)}</title></head>
<body style="margin:0;padding:0;background-color:#EFE8DF;">
<div style="display:none;font-size:1px;color:#EFE8DF;line-height:1px;max-height:0;max-width:0;opacity:0;overflow:hidden;">{H.escape(pre)}</div>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="background-color:#EFE8DF;"><tr><td align="center" style="padding:24px 12px;">
{miolo(final_img)}
</td></tr></table>
</body></html>'''
    amostra = miolo(prev_img).replace('%FIRSTNAME%', 'Maria').replace('%SENDER-INFO-SINGLELINE%', 'Patrimônio Brasil').replace('%UNSUBSCRIBELINK%', '#')
    return final, dict(assunto=assunto.replace('%FIRSTNAME%', 'Maria'), pre=pre.replace('%FIRSTNAME%', 'Maria'), corpo=amostra)

prev, faltam = [], []
for p in json.load(open(man)):
    canal, cod = p['canal'], p['codigo']
    if canal not in ('API', 'Grupo', 'E-mail'): continue
    md = open(os.path.join(raiz, p['arquivo'])).read()
    a = arte(p['arte'])
    d = dict(id='previa_v3_' + cod.lower(), hora=hora(p['hora']), remetente='Patrimônio Brasil', img=a[0], codigo=cod, arte_pub=a[1], arte_rotulo=a[2], arte_existe=a[3])
    if a[0] and a[3] and not os.path.exists(a[0]): faltam.append(a[0])
    if canal == 'API':
        blocos = [b.strip() for b in re.split(r'\n\s*\n', citacao(md)) if b.strip()]
        botoes, rodape = [], ''
        if blocos and re.fullmatch(r'(\[[^\]]+\]\s*)+', blocos[-1]):
            botoes = [{'t': t, 'tipo': 'reply' if t == 'Sair' else 'url'} for t in re.findall(r'\[([^\]]+)\]', blocos.pop())]
        if blocos and blocos[-1].startswith('*Para parar'): rodape = blocos.pop().strip('*')
        texto = '\n\n'.join(blocos).replace('{{1}}', 'Maria')
        assert '{{' not in texto, cod
        d.update(tipo='api', texto=texto, rodape=rodape, botoes=botoes)
    elif canal == 'Grupo':
        d.update(tipo='grupo', grupo='Patrimônio Brasil', texto=citacao(md))
    else:
        final, x = email(md, p, a)
        pasta = os.path.join(os.path.dirname(os.path.join(raiz, p['arquivo'])), 'html'); os.makedirs(pasta, exist_ok=True)
        open(os.path.join(pasta, cod.lower() + '.html'), 'w').write(final)
        d.update(tipo='emailhtml', html_arq=os.path.relpath(os.path.join(pasta, cod.lower() + '.html'), raiz), **x)
    prev.append(d)
json.dump(list(quadros.values()) + prev, open(os.path.join(saida, 'previas.json'), 'w'), ensure_ascii=False, indent=1)
print(len(prev), 'prévias,', len(quadros), 'quadros de arte; artes não encontradas:', faltam)
