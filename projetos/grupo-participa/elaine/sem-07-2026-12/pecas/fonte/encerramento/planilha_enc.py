"""tipo: script · atualizado: 2026-12-12
Grava o encerramento do carrinho (12 a 15/12) na planilha sem-07: GRUPO 323 (seção) + 324-346, E-MAIL 108 (seção) + 109-117.
Status sai do registro ~/.local/share/sem-07/enc-envio.json: agendado, aguardando link (horário reservado) ou não agendado."""
import sys, os, json, subprocess
sys.dont_write_bytecode = True; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); import pecas as P
R = '/Users/admcsm/orca/cerebro-geral-mp7'; S = '1iUl1EgFvVJnixnumHY-LAuVMpIw14AAPuywtOnFkVYE'
LS = os.path.expanduser('~/.local/share/sem-07/'); E = json.load(open(LS + 'enc-envio.json')); M = json.load(open(LS + 'enc-midia.json'))
LI = json.load(open(LS + 'enc-lista.json')).get('lista_enc', {}) if os.path.exists(LS + 'enc-lista.json') else {}
def gravar(rng, v):
    for _ in range(2):
        o = subprocess.run(['python3', '-I', R + '/automacao/planilha-local/planilha.py', 'gravar', S, rng, json.dumps(v, ensure_ascii=False)], capture_output=True, text=True, cwd=R)
        if '"ok": true' in o.stdout: return
    print('ERRO', rng, o.stdout[:200], o.stderr[-200:])
TAREFA = 'Tarefa ClickUp 17tya517c8u (Arthur, prazo 12/12 18h) · copy do artefato do Arthur aprovado 12/12 10h5x, palavra por palavra · sem API · horário no múltiplo de 3 antes do artefato'
DIA = {'12/12': 'SÁB 12/12', '13/12': 'DOM 13/12', '14/12': 'SEG 14/12', '15/12': 'TER 15/12'}
def aguarda(t): return 'AGUARDANDO LINK: ' + ', '.join(x.strip('[]').lower() for x in P.falta(t))
gravar("'GRUPO'!A323", [['ENCERRAMENTO DO CARRINHO · 12 A 15/12 · grupos atuais pelo 1223 (0541 desconectado) · GIF por horário · teste no Contingência 5 min antes']])
for n, (c, (d, ha, he, tit, t)) in enumerate(P.GRUPO.items() if 'email' not in sys.argv else []):
    r = 324 + n; g = E.get('grupo', {}).get(c)
    if g: st = f'AGENDADO {d} {he}'
    elif P.falta(t): st = f'{aguarda(t)} · horário reservado {d} {he}'
    else: st = f'NÃO AGENDADO · horário reservado {d} {he}'
    gravar(f"'GRUPO'!A{r}:H{r}", [['ENCERRAMENTO · ' + DIA[d], d + '/2026', he, f'{c} · {tit}' + (f' (artefato {ha})' if ha != he else ''), P.SVG, 'Grupos atuais do Seminário (#2 #3 #4 #9) · pelo 1223', 'texto na coluna T', st]])
    det = ('GIF (MP4) + texto · 1223 · teste Contingência 5 min antes · ação ' + g['envio'] + ' · teste ' + g['teste']) if g else 'GIF e agendamento quando o link chegar'
    v = M.get(f'sem_07_enc_{c.lower()}.mp4'); arte = f'=HYPERLINK("{v}";"abrir arte")' if v else ''
    gravar(f"'GRUPO'!R{r}:W{r}", [[det, 0, t, c.lower() + '-enc', arte, TAREFA + (' · ' + P.NOTA[c] if c in P.NOTA else '')]]); gravar(f"'GRUPO'!Y{r}", [[c]])
gravar("'E-MAIL'!A108", [['ENCERRAMENTO DO CARRINHO · 12 A 15/12 · lista "inscritos sem compra" (732 menos compradores) · AC travado desde 11/12 (campanhas paradas em 0 envio)']])
for n, (c, (d, ha, he, tit, aa, ab, pre, ps)) in enumerate(P.EMAIL.items()):
    r = 109 + n; e = E.get('email', {}).get(c); t = ' '.join(ps)
    if e: st = f'AGENDADO {d} {he} (camp. {e["camp"]}; AC pode parar em 0 pela cota)'
    elif P.falta(t): st = f'{aguarda(t)} · horário reservado {d} {he}'
    else: st = f'NÃO AGENDADO · horário reservado {d} {he}'
    lista = f'Inscritos sem compra · lista AC {LI["id"]} ({LI.get("ativos", "?")} ativos em {LI.get("atualizado", "?")})' if LI.get('id') else 'Inscritos · lista 732 menos compradores'
    gravar(f"'E-MAIL'!A{r}:H{r}", [['ENCERRAMENTO · ' + DIA[d], d + '/2026', he, f'{c} · {aa.replace("[PRIMEIRO NOME]", "nome")}' + (f' (camp. {e["camp"]})' if e else ''), P.SVE, lista, 'texto na coluna W', st]])
    corpo = f'Assunto A: {aa}\nAssunto B: {ab}\nPré-cabeçalho: {pre}\n\n' + '\n\n'.join(ps + P.FIM) + f'\n\n[botão: {P.BT} | {P.SVE}]'
    gravar(f"'E-MAIL'!R{r}:Y{r}", [[aa, 0, 'e-mail só texto, sem arte', c.lower() + '-enc', '', TAREFA + (' · ' + P.NOTA[c] if c in P.NOTA else '') + ' · sai o assunto A (sem teste A/B)\n\n' + corpo, '', c]])
print('ok')
