"""tipo: script · atualizado: 2026-12-15
Todo envio aprovado vira documento: para cada linha ENVIADO ou AGENDADO das abas GRUPO, API e E-MAIL que ainda
não tem Google Doc na coluna COPY, cria um doc no padrão (título, ficha, prévia com a arte, copy) na pasta de
mensageria do evento e troca a célula COPY pelo link "abrir copy". O que estava escrito na COPY (ex.: "artefato do
Arthur", "Slack 11h32") vai para a ficha do doc como ORIGEM, nada se perde.
Copy: grupo e API = coluna TEXTO DA MENSAGEM (o texto que foi agendado); e-mail = assunto + corpo lido no
ActiveCampaign pela campanha da coluna ID NA FERRAMENTA (AC 1234).
Nada aqui envia mensagem. Sem dado de lead.

Uso: python3 -I docs_das_pecas.py <planilha_id> <pasta_drive_id> "<rótulo do evento>" [--listar] [--abas GRUPO,API]
Registro: <pasta deste script>/registro/<planilha_id>.tsv (aba, linha, doc), para não criar duas vezes.
"""
import html, json, os, re, sys, time, urllib.request

D = os.path.dirname(os.path.abspath(__file__))
SID, PASTA, ROTULO = sys.argv[1], sys.argv[2], sys.argv[3]
LISTAR = '--listar' in sys.argv
ABAS = sys.argv[sys.argv.index('--abas') + 1].split(',') if '--abas' in sys.argv else ['GRUPO', 'API', 'E-MAIL']
CANAL = {'GRUPO': 'Grupo · SendFlow', 'API': 'API · WhatsApp (Infobip)', 'E-MAIL': 'E-mail · ActiveCampaign'}
REG = os.path.join(D, 'registro', SID + '.tsv')


def ponte(p, drive=False):
    url, chave = open(os.path.expanduser('~/.config/planilha/' + ('ponte.bak' if drive else 'ponte'))).read().split()[:2]
    for t in range(4):
        try:
            r = json.load(urllib.request.urlopen(urllib.request.Request(url, data=json.dumps({'chave': chave, **p}).encode(),
                                                                        headers={'Content-Type': 'application/json'}), timeout=300))
            if r.get('ok'): return r.get('r')
            raise RuntimeError(json.dumps(r, ensure_ascii=False)[:300])
        except Exception as e:
            if t == 3: raise
            print('  tentando de novo:', str(e)[:120], flush=True); time.sleep(10 * (t + 1))


def ac(caminho):
    b = open(os.path.expanduser('~/.config/activecampaign/base_url')).read().strip().rstrip('/')
    k = open(os.path.expanduser('~/.config/activecampaign/api_key')).read().strip()
    return json.load(urllib.request.urlopen(urllib.request.Request(b + '/api/3/' + caminho, headers={'Api-Token': k}), timeout=60))


def corpo_email(idt):
    m = re.search(r'(\d{3,})', idt or '')
    if not m: return None, None
    try:
        msgs = ac(f'campaigns/{m.group(1)}/campaignMessages').get('campaignMessages') or []
        if not msgs: return None, None
        x = ac(f"messages/{msgs[0]['message']}")['message']
        txt = re.sub(r'<(script|style)[^>]*>.*?</\1>', '', x.get('html') or '', flags=re.S | re.I)
        txt = re.sub(r'<br\s*/?>|</p>|</div>|</h\d>|</li>', '\n', txt, flags=re.I)
        txt = html.unescape(re.sub(r'<[^>]+>', '', txt))
        txt = re.sub(r'\n\s*\n+', '\n\n', re.sub(r'[ \t]+', ' ', txt)).strip()
        return x.get('subject'), txt
    except Exception as e:
        print('  AC:', e); return None, None


def e(s): return html.escape(str(s or ''))


def doc(aba, r, h, origem, n):
    g = lambda k: r[h[k]] if k in h and h[k] < len(r) else ''
    titulo = f"{ROTULO} · {aba} · {g('DATA')[:5]} {g('HORÁRIO')} · {g('PEÇA / CAMPANHA')}"[:180]
    texto = g('TEXTO DA MENSAGEM')
    assunto = g('ASSUNTO')
    if aba == 'E-MAIL':
        s, t = corpo_email(g('ID NA FERRAMENTA'))
        assunto = s or assunto; texto = t or texto
    ficha = [('Quando', f"{g('DATA')} às {g('HORÁRIO')}"), ('Canal', CANAL[aba]), ('Conta / formato', g('FORMATO / CONTA') or g('TEMPLATE / NÚMERO')),
             ('Para quem', g('PÚBLICO / LISTA')), ('Link', g('LINK')), ('Status', g('STATUS')), ('Enviados', g('ENVIADOS')),
             ('Entregues', g('ENTREGUES')), ('Código da peça', g('ID DA PEÇA') or g('CÓDIGO')), ('ID na ferramenta', g('ID NA FERRAMENTA')),
             ('Origem da copy (o que estava na planilha)', origem), ('Planilha', f'aba {aba}, linha {n}')]
    tab = ''.join(f'<tr><td style="padding:3px 10px;color:#555"><b>{e(k)}</b></td><td style="padding:3px 10px">{e(v)}</td></tr>' for k, v in ficha if str(v).strip())
    arte = g('LINK DA ARTE')
    if re.search(r'\.(jpe?g|png|gif|webp)(\?|$)', arte, re.I): previa = f'<p><img src="{e(arte)}" width="420"></p>'
    elif arte.startswith('http'): previa = f'<p>Arte (vídeo/GIF): <a href="{e(arte)}">{e(arte[:90])}</a></p>'
    else: previa = '<p style="color:#888">Sem arte registrada na planilha (mensagem só de texto).</p>'
    copia = '<br>'.join(e(x) for x in str(texto).split('\n')) if str(texto).strip() else '<i>O texto não ficou registrado na planilha. Ver a origem acima.</i>'
    if assunto: copia = f'<p><b>Assunto:</b> {e(assunto)}</p>' + copia
    return titulo, (f'<html><body style="font-family:Arial"><h1 style="font-size:18px">{e(titulo)}</h1>'
                    f'<p style="color:#666">Situação: {e(g("STATUS"))}. Tudo o que saiu ou está agendado foi aprovado; este documento guarda a versão final.</p>'
                    f'<h2 style="font-size:14px">Ficha</h2><table style="border-collapse:collapse;font-size:10pt">{tab}</table>'
                    f'<h2 style="font-size:14px">Prévia</h2>{previa}'
                    f'<h2 style="font-size:14px">Copy</h2><div style="border:1px solid #ccc;padding:12px;font-size:11pt;line-height:1.5">{copia}</div></body></html>')


def main():
    reg = {}
    if os.path.exists(REG):
        for l in open(REG):
            x = l.rstrip('\n').split('\t')
            if len(x) >= 3: reg[(x[0], int(x[1]))] = x[2]
    os.makedirs(os.path.dirname(REG), exist_ok=True)
    pastas = {}
    def pasta(*nomes):
        pai = PASTA
        for i, nome in enumerate(nomes):
            k = '/'.join(nomes[:i + 1])
            if k not in pastas: pastas[k] = ponte({'op': 'pasta', 'id': pai, 'pai': pai, 'nome': nome}, drive=True)
            pai = pastas[k]
        return pai
    total = 0
    for aba in ABAS:
        v = ponte({'op': 'ler', 'id': SID, 'intervalo': f"'{aba}'!A1:AL420"})
        f = ponte({'op': 'formulas', 'id': SID, 'intervalo': f"'{aba}'!G1:G420"})
        hi = next(i for i, l in enumerate(v) if 'STATUS' in l and 'ENVIADOS' in l)
        h = {}
        for j, n in enumerate(v[hi]):
            if n and n not in h: h[n] = j
        for i in range(hi + 1, len(v)):
            r = v[i]; n = i + 1; st = str(r[h['STATUS']])
            if not st.startswith(('ENVIADO', 'AGENDADO')) or not re.match(r'\d\d/\d\d/\d{4}', str(r[h['DATA']])): continue
            fg = str(f[i][0]) if i < len(f) and f[i] else ''
            if 'docs.google.com/document' in fg + str(r[h['COPY']]) or (aba, n) in reg: continue
            total += 1
            if LISTAR: print(aba, n, r[h['DATA']][:5], r[h['HORÁRIO']], str(r[h['PEÇA / CAMPANHA']])[:60]); continue
            titulo, corpo = doc(aba, r, h, r[h['COPY']], n)
            dia = str(r[h['DATA']])[:5].replace('/', '-')
            d = ponte({'op': 'doc_html', 'id': pasta('ENVIADOS E AGENDADOS', aba, dia), 'pasta': pasta('ENVIADOS E AGENDADOS', aba, dia),
                       'nome': titulo, 'html': corpo, 'substituir': False}, drive=True)
            url = d['webViewLink']
            ponte({'op': 'gravar', 'id': SID, 'intervalo': f"'{aba}'!G{n}", 'valores': [[f'=HYPERLINK("{url}";"abrir copy")']]})
            reg[(aba, n)] = url
            with open(REG, 'a') as o: o.write(f'{aba}\t{n}\t{url}\n')
            print('doc', aba, n, url, flush=True)
    print('total', total, 'listar' if LISTAR else 'criados')


if __name__ == '__main__':
    main()
