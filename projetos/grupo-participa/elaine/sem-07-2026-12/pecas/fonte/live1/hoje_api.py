"""API A031 · CPL 1 · É hoje (07/12), template sem_07_2026_12_noite_hoje_u1 (Utilidade, cabeçalho imagem, {{1}} nome, {{2}} 1ª, botão → grupo).
Reaproveita lista e travas do faltam3/f21.py (inscritos sem Sair, sem equipe, sem repetir). Rodar da raiz do repo.
Uso: python3 -I hoje_api.py --contar | --teste | --envio"""
import os, sys, re, time, json
D = os.path.dirname(os.path.abspath(__file__)); F = open(os.path.join(D, '..', 'faltam3', 'f21.py')).read()
modo = sys.argv[1]; sys.argv = ['x', '--nada']; ns = {'__name__': 'f21'}; exec(F[:F.index("modo = sys.argv[1]")], ns)
COD, TPL, SLUG, IMG = 'api-62', 'sem_07_2026_12_noite_hoje_u1', 'sua-familia-precisa-ap', 'sem_07_cpl1_hoje_api.jpg'
def nomes():
    r = json.loads(ns['subprocess'].run(['python3', '-I', 'automacao/planilha-local/planilha.py', 'ler', '1KV_yHcwpNgvRlCgPFVcIy6TDxj0YBCSOX0_Isq-nDAQ', 'Leads!A2:L3000'], capture_output=True, text=True).stdout)['r']
    o = {}
    for l in r:
        if len(l) > 3 and ns['norm'](l[3]): o.setdefault(ns['norm'](l[3]), (str(l[1]).strip().split() or [''])[0].title())
    return o
def msg(t, nome, b):
    return {'from': ns['FROM'], 'to': t, 'callbackData': b, 'notifyUrl': 'https://n8n.grupoparticipa.app.br/webhook/sem-07-entregas-7d04e6b9f218', 'notifyContentType': 'application/json',
            'content': {'templateName': TPL, 'language': 'pt_BR', 'templateData': {'body': {'placeholders': [nome or 'tudo bem', '1ª']}, 'header': {'type': 'IMAGE', 'mediaUrl': ns['G'] + IMG}, 'buttons': [{'type': 'URL', 'parameter': SLUG}]}}}
T = {t['name']: t for t in ns['get'](f"{ns['IB']}/whatsapp/2/senders/{ns['FROM']}/templates", ns['H'])['templates']}.get(TPL)
assert T and T['status'] == 'APPROVED' and T['category'] == 'UTILITY', T and (T['status'], T['category'])
assert 'sndflw.com/i/seminario-2026-12' in ns['links_ver']([SLUG])[SLUG]['url'], 'link não vai para o grupo'
if modo == '--contar':
    a, n, s = ns['alvo'](COD); print(f'inscritos {n} · vão receber {len(a)} (+1203) · saíram {s} · custo até R$ {(len(a)+1)*.08:.2f}')
elif modo == '--teste':
    print(ns['enviar']([msg(ns['TESTE'], 'Marcos', f"teste-{ns['TAG']}-{COD}")], f"teste-{ns['TAG']}-{COD}-{int(time.time())}"))
elif modo == '--envio':
    assert not os.path.exists(os.path.expanduser('~/.local/share/sem-07/PAUSADO')), 'PAUSADO'
    a = ns['alvo'](COD)[0]; assert 1 <= len(a) <= 2500, len(a); N = nomes()
    with open(os.path.expanduser(f"~/.local/share/sem-07/{ns['TAG']}-{COD}.enviado"), 'x') as f: f.write(time.strftime('%F %T'))
    m = [msg(x, N.get(x, ''), f"{ns['TAG']}-{COD}") for x in a + [ns['TESTE']]]
    for i in range(0, len(m), 500): ns['enviar'](m[i:i+500], f"{ns['TAG']}-{COD}" + (f'-{i//500}' if i else '')); time.sleep(1)
