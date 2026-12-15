"""tipo: script · atualizado: 2026-12-15
Grava na aba GRUPO da planilha sem-07 MENSAGERIA as peças da noite do último encontro (noite.py), linha a linha pela ponte."""
import json, os, sys, subprocess
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import noite as NT
PL = '1iUl1EgFvVJnixnumHY-LAuVMpIw14AAPuywtOnFkVYE'; RAIZ = os.path.expanduser('~/orca/cerebro-geral-mp7')
def grava(rng, v):
    o = subprocess.run(['python3', '-I', 'automacao/planilha-local/planilha.py', 'gravar', PL, rng, json.dumps(v, ensure_ascii=False)], capture_output=True, text=True, cwd=RAIZ).stdout
    assert '"ok": true' in o, o[:200]
R = NT.R; lin = int(sys.argv[1])
grava(f'GRUPO!A{lin}', [['NOITE DO ÚLTIMO ENCONTRO · 15/12 · uma peça a cada ~10 min (pedido do Marcos 16h3x) · atuais pelo 1223, 47 antigos pelo 0541 · pitch só com ordem dele']]); lin += 1
for c in sorted(NT.N, key=lambda k: NT.N[k][0]):
    h, s, tit, t = NT.N[c]; r = R.get(c, {}); ant = c in NT.ANTIGOS_SO
    acoes = [v for k, v in r.items() if k.startswith('ant_')]
    pub = 'Só os 47 grupos antigos da Elaine · pelo 0541 (versão do ' + c[:4] + ', que já sai nos atuais)' if ant else 'Grupos atuais do Seminário (#2 #3 #4 #9) · pelo 1223 + 47 grupos antigos da Elaine · pelo 0541'
    form = f'GIF (MP4) + texto · {"" if ant else "atuais 1223 ação " + str(r.get("envio")) + " · teste " + str(r.get("teste")) + " · "}antigos 0541 em {len(acoes)} ações ({", ".join(acoes)}) · teste {r.get("teste_ant")} · teste no Contingência 5 min antes pelo mesmo número'
    grava(f'GRUPO!A{lin}:AF{lin}', [['NOITE · TER 15/12', '15/12/2026', h, f'{c} · {tit}', '' if ant else NT.L(s), pub, 'texto na coluna T', 'AGENDADO', '', '', '', '', '', '', '', '', '', form, 'R$ 0,00',
        NT.texto(c, ant), c.lower() + '-noite', 'GIF ~/Downloads/sem-07-enc-gif/sem_07_enc_' + (c[:4] if ant else c).lower() + '.mp4', 'Conteúdo da noite 3 (resumo-noite3.md), sem holding/preço/replay · motivo + ação por peça', '', c, '', '', '', '47', NT.L(s, True), str(r.get('envio') or acoes[0] if acoes else ''), 'R$ 0,00']]); lin += 1
for c, (tit, t) in NT.PITCH.items():
    grava(f'GRUPO!A{lin}:AF{lin}', [['NOITE · TER 15/12', '15/12/2026', 'na ordem', f'{c} · {tit}', NT.SVG, 'Grupos atuais do Seminário (#2 #3 #4 #9) · pelo 1223', 'texto na coluna T', 'PROGRAMADO', 'Pronto, NÃO agendado: pitch só sai com ordem do Marcos (python3 -I noite.py pitch P01=HH:MM)', '', '', '', '', '', '', '', '', 'Texto · 1223', 'R$ 0,00', t, c.lower() + '-noite', '', 'Sessão de Viabilidade · carrinho até 23h59', '', c, '', '', '', '', '', '', 'R$ 0,00']]); lin += 1
print('até a linha', lin - 1)
