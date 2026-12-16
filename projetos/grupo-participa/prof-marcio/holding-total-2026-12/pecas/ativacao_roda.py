"""tipo: script · atualizado: 2026-12-14
Relógio da ativação recorrente por API (ativacao_api.py), 14 a 18/12. Em cada rodada: teste no 1203 e no Arthur 5 min antes,
depois o envio para o público lido na hora; grava status, aceitos e custo estimado na aba API da planilha de MENSAGERIA do HT34
(linha da rodada) e uma linha na aba NOTAS. Se o template do público não estiver APPROVED/UTILITY, a rodada não sai e fica anotada.
Para parar: criar ~/.local/share/ht34/PAUSADO_ATIVACAO. Uso: nohup python3 -I ativacao_roda.py >> ~/.local/share/ht34/ativacao_roda.log 2>&1 &"""
import datetime as dt, json, os, subprocess, sys, time
B = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(os.path.join(B, '..', '..', '..', '..', '..'))
LS = os.path.expanduser('~/.local/share/ht34/'); M = '1jtElVFHOIDKNQd61W5gfWPo4u71CXdzlLI0F_pJfwho'
sys.path.insert(0, B); sys.dont_write_bytecode = True
from ativacao_api import RODADAS
LINHA = {c: v[3] for c, v in RODADAS.items()}  # aba API: linha 25 = título da seção, 26 a 36 = rodadas (36 = api-ativ-11, 14/12 18h57)

def planilha(op, rng, val=None):
    a = ['python3', '-I', os.path.join(R, 'automacao/planilha-local/planilha.py'), op, M, rng] + ([json.dumps(val)] if val is not None else [])
    return subprocess.run(a, capture_output=True, text=True).stdout

def nota(txt):
  try:
    col = json.loads(planilha('ler', 'NOTAS!A1:A1000'))['r']; n = max([i for i, x in enumerate(col, 1) if any(x)] or [0]) + 1
    planilha('gravar', f'NOTAS!A{n}:B{n}', [[time.strftime('%d/%m/%Y %H:%M'), txt]])
  except Exception as e: print('nota falhou (planilha):', e, '|', txt, flush=True)  # 16/12: falha de rede derrubava o relógio

def roda(cod, teste):
    r = subprocess.run(['python3', '-I', os.path.join(B, 'ativacao_api.py'), '--rodada', cod] + (['--teste'] if teste else []), capture_output=True, text=True, cwd=B)
    print(time.strftime('%d/%m %H:%M:%S'), cod, 'teste' if teste else 'envio', '|', r.stdout.strip()[-400:], '|', r.stderr.strip()[-300:], flush=True)
    try: return json.loads(r.stdout.strip().splitlines()[-1])
    except Exception: return {'erro': (r.stdout + r.stderr).strip()[-200:]}

for cod, (pub, dia, hora, _) in sorted(RODADAS.items(), key=lambda x: (x[1][1], x[1][2])):
    alvo = dt.datetime.strptime(f'{dia} {hora}', '%Y-%m-%d %H:%M'); L = LINHA[cod]
    for quando, teste in ((alvo - dt.timedelta(minutes=5), True), (alvo, False)):
        while dt.datetime.now() < quando: time.sleep(10)
        if dt.datetime.now() - quando > dt.timedelta(minutes=10): print(cod, 'atrasado demais, pulei', flush=True); continue
        if os.path.exists(LS + 'PAUSADO_ATIVACAO'): print(cod, 'PAUSADO', flush=True); continue
        reg = roda(cod, teste)
        if teste:
            if 'aceitos' in reg: planilha('gravar', f'API!Y{L}', [[f'TESTE OK {time.strftime("%d/%m %H:%M")} (1203 e Arthur, {reg["template"]})']])
            continue
        if 'já enviado' in reg.get('erro', ''): print(cod, 'já tinha saído, nada a fazer', flush=True); continue
        if 'aceitos' in reg:
            planilha('gravar', f'API!H{L}:I{L}', [['ENVIADO', reg['aceitos'] - 2]])  # sem os 2 testes (1203 e Arthur) que vão junto
            planilha('gravar', f'API!R{L}', [[f'Template {reg["template"]} (Utilidade)']])
            planilha('gravar', f'API!V{L}:W{L}', [[reg['bulk'], f'R$ {reg["aceitos"] * 0.08:.2f}'.replace('.', ',')]])
            nota(f'HT34 ativação {cod} ({pub}) ENVIADO {time.strftime("%H:%M")}: {reg["aceitos"]} aceitos de {reg["alvo"]} pendentes + 2 testes, '
                 f'{reg["rejeitados"]} rejeitados, segmentos {reg.get("segmentos")}, template {reg["template"]}, ~R$ {reg["aceitos"] * 0.08:.2f}. API linha {L}.')
        else:
            planilha('gravar', f'API!H{L}', [[f'NÃO ENVIADO: {reg.get("erro", "")[:120]}']])
            nota(f'HT34 ativação {cod} ({pub}) NÃO ENVIADO às {hora}: {reg.get("erro", "")[:150]}. API linha {L}.')
print('fim', time.strftime('%d/%m %H:%M:%S'), flush=True)
