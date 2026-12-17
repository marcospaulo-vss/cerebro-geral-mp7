"""tipo: script · atualizado: 2026-12-17
Relógio da API ao vivo (ao_vivo_api.py), 18 a 20/12: para cada linha API AGENDA da evento_regua.py, teste no 1203 e no Arthur 5 min antes,
depois o envio para os 341; grava status, aceitos e custo na aba API (linhas 59-73) e uma linha em NOTAS. As linhas COMANDO (volta do
almoço) não saem daqui: ele avisa e roda-se ao_vivo_api.py --rodada <cod>. Parar: criar ~/.local/share/ht34/PAUSADO_AO_VIVO.
Uso: nohup caffeinate -i python3 -I ao_vivo_roda.py >> ~/.local/share/ht34/ao_vivo_roda.log 2>&1 &"""
import datetime as dt, json, os, subprocess, sys, time
B = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(os.path.join(B, '..', '..', '..', '..', '..'))
sys.path.insert(0, B); sys.dont_write_bytecode = True
import evento_regua
LS = os.path.expanduser('~/.local/share/ht34/'); M = '1jtElVFHOIDKNQd61W5gfWPo4u71CXdzlLI0F_pJfwho'
API = [r for r in evento_regua.R if r['canal'] == 'API']; LINHA = {r['cod']: 59 + i for i, r in enumerate(API)}; LINHA.update({'api-d1-03': 74, 'api-d2-06': 75})  # 61 e 70 são linhas mescladas
def planilha(op, rng, val=None):
    a = ['python3', '-I', os.path.join(R, 'automacao/planilha-local/planilha.py'), op, M, rng] + ([json.dumps(val)] if val is not None else [])
    return subprocess.run(a, capture_output=True, text=True).stdout
def nota(txt):
    try:
        col = json.loads(planilha('ler', 'NOTAS!A1:A1000'))['r']; n = max([i for i, x in enumerate(col, 1) if any(x)] or [0]) + 1
        planilha('gravar', f'NOTAS!A{n}:B{n}', [[time.strftime('%d/%m/%Y %H:%M'), txt]])
    except Exception as e: print('nota falhou:', e, flush=True)
def roda(cod, teste):
    r = subprocess.run(['python3', '-I', os.path.join(B, 'ao_vivo_api.py'), '--rodada', cod] + (['--teste'] if teste else []), capture_output=True, text=True, cwd=B)
    print(time.strftime('%d/%m %H:%M:%S'), cod, 'teste' if teste else 'envio', '|', r.stdout.strip()[-300:], '|', r.stderr.strip()[-300:], flush=True)
    try: return json.loads(r.stdout.strip().splitlines()[-1])
    except Exception: return {'erro': (r.stdout + r.stderr).strip()[-200:]}
for x in sorted([r for r in API if r['modo'] == 'AGENDA'], key=lambda r: (r['dia'][3:5], r['dia'][:2], r['hora'])):
    cod = x['cod']; L = LINHA[cod]; alvo = dt.datetime.strptime(f"2026-{x['dia'][3:5]}-{x['dia'][:2]} {x['hora']}", '%Y-%m-%d %H:%M')
    for quando, teste in ((alvo - dt.timedelta(minutes=5), True), (alvo, False)):
        while dt.datetime.now() < quando: time.sleep(10)
        if dt.datetime.now() - quando > dt.timedelta(minutes=10): print(cod, 'atrasado demais, pulei', flush=True); continue
        if os.path.exists(LS + 'PAUSADO_AO_VIVO'): print(cod, 'PAUSADO', flush=True); continue
        reg = roda(cod, teste)
        if teste:
            if 'aceitos' in reg: planilha('gravar', f'API!Y{L}', [[f'TESTE OK {time.strftime("%d/%m %H:%M")} (1203 e Arthur, {reg["template"]})']])
            continue
        if 'já enviado' in reg.get('erro', ''): continue
        if 'aceitos' in reg:
            n = reg['aceitos'] - 2
            planilha('gravar', f'API!H{L}:I{L}', [['ENVIADO', n]])
            planilha('gravar', f'API!V{L}:W{L}', [[reg['bulk'], f'R$ {reg["aceitos"] * 0.08:.2f}'.replace('.', ',')]])
            nota(f'HT34 API ao vivo {cod} ({x["copy"]}) ENVIADO {time.strftime("%H:%M")}: {n} aceitos de {reg["alvo"] - 2}, {reg["rejeitados"]} rejeitados, template {reg["template"]}, link {reg["link"]}, ~R$ {reg["aceitos"] * 0.08:.2f}. API linha {L}.')
        else:
            planilha('gravar', f'API!H{L}', [[f'NÃO ENVIADO: {reg.get("erro", "")[:120]}']])
            nota(f'HT34 API ao vivo {cod} NÃO ENVIADO às {x["hora"]}: {reg.get("erro", "")[:150]}. API linha {L}.')
print('fim', time.strftime('%d/%m %H:%M:%S'), flush=True)
