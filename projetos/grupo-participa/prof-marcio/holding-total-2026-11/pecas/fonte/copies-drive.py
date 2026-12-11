"""Copies do HT33 → Drive (um Google Doc por peça, em pastas e subpastas) e link na coluna COPY da planilha.

Fonte da verdade: copy/<canal>/*.md. Cada `## COD · título` é uma peça, com os campos `- chave: valor`
e o texto num bloco ```copy. Campos usados aqui: fase (pasta de 1º nível), pasta (caminho dentro da fase,
separado por /), linha (aba!linha da planilha de mensageria, opcional).

Uso (da raiz do repo):
  python3 -I projetos/grupo-participa/prof-marcio/holding-total-2026-11/pecas/fonte/copies-drive.py            # cria o que falta
  python3 -I .../copies-drive.py --listar                                                                       # só mostra o plano
  python3 -I .../copies-drive.py --refazer COD [COD...]                                                         # cria versão nova desses docs
Versão antiga nunca vai para a lixeira: mova o doc antigo para a pasta APAGAR da 01.4.2 (conector do Drive, update_file parentId)
e anote em controle/apagar.md. Pasta APAGAR: 1qi8em0Yivol_7Aeh_ahlHvR5UvgRsjis.

Registro dos docs criados: copy/drive-docs.tsv (COD, id do doc, link, caminho). Doc que já está no registro não é recriado.
Pasta raiz: 01.4.2 - MENSAGERIA, em Eventos › Holding Total › 01 - PRÉ-EVENTO › 01.4 - DISPAROS.
Conta: a do Marcos Paulo, pela ponte Apps Script (~/.config/planilha/ponte.bak para Drive, ponte para planilha).
"""
import html, json, os, re, sys, urllib.request

BASE = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
RAIZ = '1an1zUkM46xWKF3cDjXf-usqfuXF9uiWQ'  # 01.4.2 - MENSAGERIA
PLANILHA = '1z8TQ50Kv2KgT8aH_fbNBwzWPfBSErAclUk2i6l37UZg'  # [holding-total-2026-11] MENSAGERIA
REG = os.path.join(BASE, 'copy', 'drive-docs.tsv')
CANAL = {'api': 'API · WhatsApp 7946', 'email': 'E-mail · ActiveCampaign', 'grupo': 'Grupo · SendFlow'}


def ponte(payload, drive=False):
    url, chave = open(os.path.expanduser('~/.config/planilha/' + ('ponte.bak' if drive else 'ponte'))).read().split()[:2]
    req = urllib.request.Request(url, data=json.dumps({'chave': chave, **payload}).encode(), headers={'Content-Type': 'application/json'})
    r = json.load(urllib.request.urlopen(req, timeout=300))
    if not r.get('ok'):
        raise RuntimeError(json.dumps(r, ensure_ascii=False)[:500])
    return r.get('r')


def pecas():
    for canal in sorted(os.listdir(os.path.join(BASE, 'copy'))):
        d = os.path.join(BASE, 'copy', canal)
        if not os.path.isdir(d):
            continue
        for f in sorted(os.listdir(d)):
            if not f.endswith('.md'):
                continue
            s = open(os.path.join(d, f)).read()
            for m in re.finditer(r'^## (\S+) · (.+?)\n(.*?)```copy\n(.*?)\n```', s, re.S | re.M):
                campos = dict(re.findall(r'^- ([^:\n]+): (.+)$', m.group(3), re.M))
                yield {'cod': m.group(1), 'titulo': m.group(2).strip(), 'campos': campos, 'texto': m.group(4),
                       'canal': canal, 'fonte': f'copy/{canal}/{f}'}


def doc_html(p):
    e = html.escape
    c = p['campos']
    ficha = ''.join(f'<tr><td style="padding:4px 10px;color:#555;white-space:nowrap"><b>{e(k.capitalize())}</b></td><td style="padding:4px 10px">{e(v)}</td></tr>'
                    for k, v in c.items() if k not in ('fase', 'pasta', 'linha'))
    corpo = '<br>'.join(e(x) for x in p['texto'].split('\n'))
    return (f'<html><body style="font-family:Arial">'
            f'<h1 style="font-size:20px">{e(p["cod"])} · {e(p["titulo"])}</h1>'
            f'<p style="color:#666">Holding Total (HT33) · {e(c.get("fase", ""))} · {e(CANAL.get(p["canal"], p["canal"]))}</p>'
            f'<h2 style="font-size:15px">Ficha</h2><table style="border-collapse:collapse;font-size:11pt">{ficha}</table>'
            f'<h2 style="font-size:15px">Copy</h2>'
            f'<div style="border:1px solid #ccc;padding:12px;font-size:11pt;line-height:1.5">{corpo}</div>'
            f'<p style="color:#999;font-size:9pt">Fonte: {e(p["fonte"])} no repositório cerebro-geral-mp7. Mudou a copy? Mude lá e rode copies-drive.py --refazer {e(p["cod"])}.</p>'
            f'</body></html>')


def main():
    args = sys.argv[1:]
    refazer = set(args[args.index('--refazer') + 1:]) if '--refazer' in args else set()
    reg = {}
    if os.path.exists(REG):
        for l in open(REG):
            x = l.rstrip('\n').split('\t')
            if len(x) >= 3 and x[0] != 'COD':
                reg[x[0]] = x
    lista = list(pecas())
    if '--listar' in args:
        for p in lista:
            print(p['cod'], '|', p['campos'].get('fase'), '/', p['campos'].get('pasta'), '|', 'já no Drive' if p['cod'] in reg else 'a criar')
        return
    pastas = {}

    def pasta(caminho):
        pai = RAIZ
        for i, nome in enumerate(caminho):
            k = '/'.join(caminho[:i + 1])
            if k not in pastas:
                pastas[k] = ponte({'op': 'pasta', 'id': pai, 'pai': pai, 'nome': nome}, drive=True)
            pai = pastas[k]
        return pai

    links = []
    for p in lista:
        c = p['campos']
        caminho = [c['fase']] + [x.strip() for x in c.get('pasta', '').split('/') if x.strip()]
        if p['cod'] in reg and p['cod'] not in refazer:
            url = reg[p['cod']][2]
        else:
            nome = f'{p["cod"]} · {p["titulo"]}'
            r = ponte({'op': 'doc_html', 'id': pasta(caminho), 'pasta': pasta(caminho), 'nome': nome, 'html': doc_html(p),
                       'substituir': False}, drive=True)
            url = r['webViewLink']
            reg[p['cod']] = [p['cod'], r['id'], url, ' / '.join(caminho)]
            print('doc', p['cod'], url, flush=True)
            with open(REG, 'w') as o:
                o.write('COD\tDOC\tLINK\tPASTA\n')
                for v in reg.values():
                    o.write('\t'.join(v) + '\n')
        if c.get('linha'):
            aba, lin = c['linha'].split('!')
            links.append({'range': f"'{aba}'!G{lin}", 'f': f'=HYPERLINK("{url}";"📄 {p["cod"]}")'})
    for l in links:
        ponte({'op': 'gravar', 'id': PLANILHA, 'intervalo': l['range'], 'valores': [[l['f']]]})
    print('docs no registro:', len(reg), '| links na coluna COPY:', len(links))


if __name__ == '__main__':
    main()
