"""Sobe as copies de API que ainda não têm documento (Live 4, recuperação "faltam 6 dias", vídeo da eleição, e-mails da recuperação) para o Drive do PB:
pasta do bloco em 01 · Aquecimento/API, um Google Doc por peça (ficha, prévia, arte, copy) e a subpasta Artes.
Os textos vêm do template aprovado na Infobip (tpls.json), nunca digitados à mão. Grava doc e arte em cpl/drive-ids.tsv.
Uso: python3 -I sobe-copies-api-drive.py <tpls.json> <pasta-temporária> --previas   (gera previas.json)
     python3 -I sobe-copies-api-drive.py <tpls.json> <pasta-temporária> --subir [artes antigas...]  (com PLANILHA_PONTE apontando para a ponte com Drive)"""
import html, json, os, re, subprocess, sys
tpls, tmp, modo = json.load(open(sys.argv[1])), sys.argv[2], sys.argv[3]
AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.normpath(os.path.join(AQUI, '../..'))
PONTE = os.path.normpath(os.path.join(AQUI, '../../../../../../automacao/planilha-local/planilha.py'))
GIST = 'https://gist.githubusercontent.com/marcospaulo-vss/e09793edc0d59dcf45f504d949a8b8b7/raw/'
AQ_API = '1SHYsP_wYb50lmSK7N4nWDqG5AfVq7ojQ'  # MENSAGERIA COMPLETA · versão atual / 01 · Aquecimento / API
L4, REC, VID = 'Live 4 · qua 04-11', 'Recuperação · faltam 6 dias · 03-11', 'Vídeo da eleição · 30 e 31-10'
AQ_EMAIL = '1dBcD2H8HFFDqABgwkUU5mYlbIH4VNy7t'  # 01 · Aquecimento / E-mail
CAT = {'UTILITY': 'Utilidade', 'MARKETING': 'Marketing'}; ST = {'APPROVED': 'aprovado', 'PENDING': 'em análise', 'REJECTED': 'reprovado'}
RODAPE = 'Para parar mensagens, digite SAIR.'
# linha da aba API, bloco, código, peça, data e hora, público, template, arte
P = [(47, L4, 'L4-1', 'É hoje · no grupo → live', '04/11, agora', 'No grupo', 'pb_2026_11_l4b_hoje_grupo_d', 'pb_aq_live4_hoje_live_ig.jpg'),
     (48, L4, 'L4-2', 'É hoje · fora → grupo VIP', '04/11, agora', 'Fora do grupo VIP (MQL)', 'pb_2026_11_l4_hoje_vip_a', 'pb_aq_live4_hoje_grupo_ig.jpg'),
     (49, L4, 'L4-3', 'É hoje · fora → grupo GERAL', '04/11, agora', 'Fora do grupo GERAL', 'pb_2026_11_l4_hoje_geral_a', 'pb_aq_live4_hoje_grupo_ig.jpg'),
     (50, L4, 'L4-4', 'Falta 1 hora · no grupo → live', '04/11, 18h30', 'No grupo', 'pb_2026_11_l4b_1hora_grupo_f', 'pb_aq_live4_1hora_live_ig.jpg'),
     (51, L4, 'L4-5', 'Falta 1 hora · fora → grupo VIP', '04/11, 18h30', 'Fora do grupo VIP (MQL)', 'pb_2026_11_l4b_1hora_vip_c', 'pb_aq_live4_1hora_grupo_ig.jpg'),
     (52, L4, 'L4-6', 'Falta 1 hora · fora → grupo GERAL', '04/11, 18h30', 'Fora do grupo GERAL', 'pb_2026_11_l4_1hora_geral_a', 'pb_aq_live4_1hora_grupo_ig.jpg'),
     (53, L4, 'L4-7', 'Estamos ao vivo · todos → live', '04/11, 19h30', 'Todos os captados', 'pb_2026_11_l4b_aovivo_grupo_c', 'pb_aq_live4_aovivo_live_ig.jpg'),
     (16, REC, 'REC-F6-VIP', 'Faltam 6 dias · fora → grupo VIP', '03/11, 18h41 (enviado)', 'Fora do grupo VIP', 'pb_2026_11_rec_f6_a_vip', 'pb_rec_grupo_faltam6.jpg'),
     (17, REC, 'REC-F6-GERAL', 'Faltam 6 dias · fora → grupo GERAL', '03/11, 18h41 (enviado)', 'Fora do grupo GERAL', 'pb_2026_11_rec_f6_a_geral', 'pb_rec_grupo_faltam6.jpg'),
     (36, VID, 'VID-U1', 'Vídeo da eleição · versão u1', '30/10, 21h44 (enviado)', 'Público exato não registrado', 'pb_video_eleicao_u1', None),
     (37, VID, 'VID-U2', 'Vídeo da eleição · versão u2', '31/10, 09h43 (enviado)', 'Público exato não registrado', 'pb_video_eleicao_u2', None)]
def info(p):
    t = tpls[p[6]]; s = t['structure']; b = s['buttons'][0]
    return s['body']['text'] if isinstance(s['body'], dict) else s['body'], b['text'], b['url'], t, s.get('footer', {}).get('text', RODAPE), [x['text'] for x in s['buttons']]
ent = lambda s: ''.join(c if ord(c) < 0x10000 else f'&#{ord(c)};' for c in s)
if modo == '--previas':
    img = os.path.join(RAIZ, 'copy/api/imagens/')
    json.dump([dict(id='doc_' + p[2].lower(), tipo='api', img=img + p[7] if p[7] else None, texto=info(p)[0].replace('{{1}}', 'Maria'), rodape=info(p)[4], botoes=[{'t': x, 'tipo': 'reply' if x == 'Sair' else 'url'} for x in info(p)[5]], hora=p[4][-5:].replace('h', ':') if 'h' in p[4] else '12:00') for p in P],
              open(os.path.join(tmp, 'previas.json'), 'w'), ensure_ascii=False); sys.exit()
def ponte(*a):
    for _ in range(3):
        try:
            d = json.loads(subprocess.run(['python3', '-I', PONTE, *a], capture_output=True, text=True, timeout=180).stdout)
            if d.get('ok'): return d['r']
            err = d.get('erro')
        except Exception as e: err = str(e)
    raise SystemExit(f'{a[0]} {a[2:3]}: {err}')
pastas, artes, saida = {}, {}, []
for p in P:
    linha, bloco, cod, peca, quando, pub, nome, arte = p
    txt, bot, link, t, rod, bots = info(p)
    if bloco not in pastas:
        pastas[bloco] = ponte('pasta', AQ_API, bloco); pastas[bloco, 'a'] = ponte('pasta', pastas[bloco], 'Artes')
    if arte and arte not in artes: artes[arte] = ponte('subir_url', pastas[bloco, 'a'], arte, GIST + arte)
    ficha = [('Peça', peca), ('Quando', quando), ('Público', pub), ('Template', f"{nome} ({CAT.get(t['category'], t['category'])}, {ST.get(t['status'], t['status'])})"), ('Número de envio', 'final 2976'), ('Botão', f'{bot} → {link}' + (' · Sair' if 'Sair' in bots else '')), ('Rodapé', rod)]
    h = [f'<h1>{cod} · {peca}</h1>', '<table border="1" cellpadding="5">' + ''.join(f'<tr><td><b>{a}</b></td><td>{html.escape(b)}</td></tr>' for a, b in ficha) + '</table>',
         '<h2>Prévia no WhatsApp</h2>', f'<p><img src="{GIST}previa_doc_{cod.lower()}.jpg" width="300"></p>',
         '<h2>Arte</h2>', (f'<p><img src="{GIST}{arte}" width="300"></p><p><a href="https://drive.google.com/file/d/{artes[arte]}/view">Abrir a arte no Drive</a></p>' if arte else '<p>A arte deste envio não foi registrada.</p>'),
         '<h2>Copy</h2>', '<table cellpadding="14" style="border-collapse:collapse;width:100%"><tr><td style="background:#f6f6f6;border-left:4px solid #EF7D00">'
         + ''.join('<p>' + html.escape(x).replace('\n', '<br>') + '</p>' for x in txt.split('\n\n')) + f'<p><i>{rod}</i></p></td></tr></table>', '<p>{{1}} = primeiro nome.</p>']
    f = os.path.join(tmp, cod + '.html'); open(f, 'w').write(f'<html><head><meta charset="utf-8"></head><body>{ent("".join(h))}</body></html>')
    d = ponte('doc_html', pastas[bloco], f'{cod} · {peca}', f, '--substituir')
    saida.append({'linha': linha, 'cod': cod, 'doc': d['id'], 'arte': artes.get(arte)}); print(linha, cod, d['id'], flush=True)
# e-mails da recuperação do grupo: um documento por e-mail, do copy/email/recuperacao-grupo.md
md = open(os.path.join(RAIZ, 'copy/email/recuperacao-grupo.md')).read()
inl = lambda x: re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', html.escape(x, quote=False))
EM = ponte('pasta', AQ_EMAIL, 'Recuperação do grupo'); pastas['Recuperação do grupo'] = EM
for n, sec in enumerate(re.findall(r'^## (E\d · .+?)\n(.*?)(?=^## |\Z)', md, re.M | re.S)):
    tit, corpo = sec; e = tit.split(' · ')[0]
    assunto = re.search(r'\*\*Assunto:\*\* (.+)', corpo).group(1); pre = re.search(r'\*\*Pré-cabeçalho:\*\* (.+)', corpo)
    texto = [l[1:].strip() for l in corpo.split('\n') if l.startswith('>')]
    paras = '\n'.join(texto).split('\n\n')
    ficha = [('Previsto', tit), ('Assunto', assunto), ('Pré-cabeçalho', pre.group(1) if pre else ''), ('Público', 'Listas 668 FORA MQL e 669 FORA GERAL'), ('Remetente', 'Elaine Montenegro (ActiveCampaign)'),
             ('Botão', 'VIP: https://sndflw.com/i/patrimonio-brasil · GERAL: https://sndflw.com/i/leLpKuo5JJnax63biG07')]
    h = f'<h1>{e} · {html.escape(assunto)}</h1><table border="1" cellpadding="5">' + ''.join(f'<tr><td><b>{a}</b></td><td>{html.escape(b)}</td></tr>' for a, b in ficha) + '</table><h2>Copy</h2><table cellpadding="14" style="border-collapse:collapse;width:100%"><tr><td style="background:#f6f6f6;border-left:4px solid #EF7D00">' + ''.join('<p>' + inl(x).replace('\n', '<br>') + '</p>' for x in paras if x.strip()) + '</td></tr></table>'
    f = os.path.join(tmp, 'rec_' + e + '.html'); open(f, 'w').write(f'<html><head><meta charset="utf-8"></head><body>{ent(h)}</body></html>')
    d = ponte('doc_html', EM, f'{e} · {assunto}', f, '--substituir')
    saida.append({'email': 19 + n, 'cod': 'REC-EMAIL-' + e, 'doc': d['id']}); print('email', 19 + n, e, d['id'], flush=True)
# artes das linhas antigas da aba API: mesma arte, agora também no Drive
ANT = ponte('pasta', AQ_API, 'Artes · recuperação e Lives 1 e 2'); pastas['Artes antigas'] = ANT
velhas = {}
for nome in sys.argv[4:]:
    velhas[nome] = artes.get(nome) or ponte('subir_url', ANT, nome, GIST + nome); print(nome, velhas[nome], flush=True)
json.dump(dict(pecas=saida, artes={**artes, **velhas}, pastas={k: v for k, v in pastas.items() if isinstance(k, str)}), open(os.path.join(tmp, 'saida.json'), 'w'), ensure_ascii=False, indent=1)
arq = os.path.join(RAIZ, 'cpl/drive-ids.tsv')
novos = {x['cod']: x['doc'] for x in saida}
linhas = [l for l in open(arq).read().splitlines() if l.split('\t')[0] not in novos]
open(arq, 'w').write('\n'.join(linhas + [f'{k}\t{v}' for k, v in novos.items()]) + '\n')
