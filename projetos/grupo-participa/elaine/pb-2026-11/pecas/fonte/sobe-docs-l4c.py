"""Live 4: documentos novos das 4 peças de quem está fora do grupo, com os templates pb_2026_11_l4c_* (texto vem da Infobip). Cria doc novo sem apagar o antigo; o antigo vai para APAGAR à mão.
Uso: python3 -I sobe-docs-l4c.py <tpls.json> <pasta> --previas | --subir"""
import html, json, os, subprocess, sys
d = json.load(open(sys.argv[1])); T = {t['name']: t for t in d['templates']}; tmp, modo = sys.argv[2], sys.argv[3]
AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.normpath(os.path.join(AQUI, '../..'))
PONTE = os.path.normpath(os.path.join(AQUI, '../../../../../../automacao/planilha-local/planilha.py'))
GIST = 'https://gist.githubusercontent.com/marcospaulo-vss/e09793edc0d59dcf45f504d949a8b8b7/raw/'
PASTA = '1mVrwZ85WZPvCg-wGQ4WvlFZYlyYxc0xr'; ROD = 'Para parar mensagens, digite SAIR.'
ARTE = {'hoje': ('pb_aq_live4_hoje_grupo_ig.jpg', '1py2OWb6cJPhb1iZZLU9yS8NSZEmjwoYH'), '1hora': ('pb_aq_live4_1hora_grupo_ig.jpg', '1p8EueimjKLVnBVXWlNbnJCN18UvxBP2X')}
P = [('L4-2', 'É hoje · fora → grupo VIP', '04/11, agora', 'Fora do grupo VIP (MQL)', 'pb_2026_11_l4c_hoje_vip', 'hoje'),
     ('L4-3', 'É hoje · fora → grupo GERAL', '04/11, agora', 'Fora do grupo GERAL', 'pb_2026_11_l4c_hoje_geral', 'hoje'),
     ('L4-5', 'Falta 1 hora · fora → grupo VIP', '04/11, 18h30', 'Fora do grupo VIP (MQL)', 'pb_2026_11_l4c_1hora_vip', '1hora'),
     ('L4-6', 'Falta 1 hora · fora → grupo GERAL', '04/11, 18h30', 'Fora do grupo GERAL', 'pb_2026_11_l4c_1hora_geral', '1hora')]
def txt(n):
    b = T[n]['structure']['body']; return b['text'] if isinstance(b, dict) else b
ST = {'APPROVED': 'aprovado', 'PENDING': 'em análise', 'REJECTED': 'reprovado'}; CAT = {'UTILITY': 'Utilidade', 'MARKETING': 'Marketing'}
if modo == '--previas':
    json.dump([dict(id=f'previa_doc_{c.lower()}_v2', tipo='api', img=os.path.join(RAIZ, 'copy/api/imagens', ARTE[m][0]), texto=txt(n).replace('{{1}}', 'Maria'), rodape=ROD, botoes=[{'t': 'Entrar no grupo', 'tipo': 'url'}], hora='18:30' if m == '1hora' else '12:00') for c, _, _, _, n, m in P], open(os.path.join(tmp, 'previas.json'), 'w'), ensure_ascii=False); sys.exit()
ent = lambda s: ''.join(c if ord(c) < 0x10000 else f'&#{ord(c)};' for c in s)
for c, peca, q, pub, n, m in P:
    t = T[n]; bt = t['structure']['buttons'][0]; a, aid = ARTE[m]
    assert 'aula' not in txt(n).lower()
    fi = [('Peça', peca), ('Quando', q), ('Público', pub), ('Template', f"{n} ({CAT.get(t['category'])}, {ST.get(t['status'], t['status'])})"), ('Número de envio', 'final 2976'), ('Botão', f"{bt['text']} → {bt['url']}"), ('Rodapé', ROD)]
    h = f'<h1>{c} · {peca}</h1><table border="1" cellpadding="5">' + ''.join(f'<tr><td><b>{x}</b></td><td>{html.escape(y)}</td></tr>' for x, y in fi) + f'</table><h2>Prévia no WhatsApp</h2><p><img src="{GIST}previa_doc_{c.lower()}_v2.jpg" width="300"></p><h2>Arte</h2><p><img src="{GIST}{a}" width="300"></p><p><a href="https://drive.google.com/file/d/{aid}/view">Abrir a arte no Drive</a></p><h2>Copy</h2><table cellpadding="14" style="border-collapse:collapse;width:100%"><tr><td style="background:#f6f6f6;border-left:4px solid #EF7D00">' + ''.join('<p>' + html.escape(x).replace('\n', '<br>') + '</p>' for x in txt(n).split('\n\n')) + f'<p><i>{ROD}</i></p></td></tr></table><p>{{{{1}}}} = primeiro nome.</p>'
    f = os.path.join(tmp, c + '.html'); open(f, 'w').write(f'<html><head><meta charset="utf-8"></head><body>{ent(h)}</body></html>')
    r = json.loads(subprocess.run(['python3', '-I', PONTE, 'doc_html', PASTA, f'{c} · {peca}', f], capture_output=True, text=True, timeout=180).stdout)
    print(c, r['r']['id'] if r.get('ok') else r, flush=True)
