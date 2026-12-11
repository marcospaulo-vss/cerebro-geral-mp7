"""HT33, CONVITE-API-01 (16/11): convite da Imersão aos aptos a renovar o THB que não renovaram (lista do Victor Hugo, planilha 11mjD63r5v1v0pEHfzH3lhL6_-WSLewXJnuugFxyIoto, aba Lista).
Template ht33_ativ_convite_thb_aviso_u (formato de aviso, Utilidade), botão Ver os detalhes → volte-para-o-holding-total-ap (AK1 com UTM e sck).
Ordem do Marcos Paulo: a API vai só para quem NÃO está nas bases 03 e 04 (essas receberam a M2-API-1 hoje); os demais recebem só o e-mail.
Fora: quem pediu SAIR e compradores do HT33 (regra do envia-d3-video.py). Marcação dos aceitos em <pasta>/lista.json (fora do git); ninguém recebe duas vezes.
Uso: <venv com openpyxl>/python -I envia-convite-thb.py --contar | --teste | --envio <pasta>"""
import glob, json, os, subprocess, sys, time, urllib.request, urllib.error
import openpyxl
AQUI = os.path.dirname(os.path.abspath(__file__))
args = sys.argv[1:]; sys.argv = [sys.argv[0], 'ht33_ativ_convite_thb_aviso_u', '--nada']
d3 = {'__file__': os.path.join(AQUI, 'envia-d3-video.py')}
exec(compile(open(os.path.join(AQUI, 'envia-d3-video.py')).read().split('modo = sys.argv[2]')[0], 'envia-d3-video.py', 'exec'), d3)
TPL, BULK = 'ht33_ativ_convite_thb_aviso_u', 'ht33-convite-thb'
def publico():
    r = json.loads(subprocess.run(['python3', '-I', d3['PONTE'], 'ler', '11mjD63r5v1v0pEHfzH3lhL6_-WSLewXJnuugFxyIoto', "'Lista'!A1:O2000"], capture_output=True, text=True).stdout)['r']
    tel = {}
    for x in r[1:]:
        x = x + [''] * 15; t = d3['norm'](x[3])
        if t: tel.setdefault(t, d3['primeiro'](x[0]))
    b34 = set()
    for nn in ('03', '04'):
        ws = openpyxl.load_workbook(glob.glob(os.path.expanduser(f'~/Downloads/{nn} - *.xlsx'))[0], read_only=True, data_only=True)['Telefone válido']
        b34 |= {d3['norm'](x[1]) for x in list(ws.iter_rows(values_only=True))[1:]}
    validos, _ = d3['lista']()  # base 02-12 sem SAIR e compradores
    # SAIR e compradores valem também para quem não está nas bases 02-12: refaz o filtro direto
    todos = set(validos) | b34
    fora = {t for t in tel if t in b34}
    sel = {t: n for t, n in tel.items() if t not in fora and (t in validos or t not in todos)}
    return sel, {'lista': len(tel), 'nas_03_04': len(fora), 'enviar': len(sel)}
def enviar(tels):
    msgs = [{'from': d3['FROM'], 'to': t, 'callbackData': BULK, 'content': {'templateName': TPL, 'language': 'pt_BR', 'templateData': {'body': {'placeholders': [n]}}}} for t, n in tels.items()]
    aceitos = []
    for i in range(0, len(msgs), 100):
        req = urllib.request.Request(d3['IB'] + '/whatsapp/1/message/template', data=json.dumps({'bulkId': BULK, 'messages': msgs[i:i + 100]}).encode(), method='POST', headers=d3['H'])
        try: urllib.request.urlopen(req, timeout=120); aceitos += [m['to'] for m in msgs[i:i + 100]]
        except urllib.error.HTTPError as e: print('PAROU no bloco', i // 100 + 1, e.code, e.read()[:200], flush=True); break
        except Exception as e: print('bloco', i // 100 + 1, 'sem resposta (conta como enviado):', e, flush=True); aceitos += [m['to'] for m in msgs[i:i + 100]]
        time.sleep(1)
    print(time.strftime('%H:%M:%S'), BULK, len(aceitos), 'aceitos', flush=True); return aceitos
st = {t['name']: (t['status'], t['category']) for t in json.load(urllib.request.urlopen(urllib.request.Request(f"{d3['IB']}/whatsapp/2/senders/{d3['FROM']}/templates", headers=d3['H']), timeout=120))['templates']}.get(TPL)
print(TPL, st, flush=True)
if args[0] == '--contar': print(json.dumps(publico()[1], ensure_ascii=False))
elif args[0] == '--teste':
    if st and st[0] == 'APPROVED': enviar({d3['TESTE']: 'Marcos'})
elif args[0] == '--envio':
    if st != ('APPROVED', 'UTILITY'): print('NÃO ENVIADO: template fora de Utilidade aprovada'); sys.exit(1)
    pasta = args[1]; os.makedirs(pasta, exist_ok=True); f = f'{pasta}/lista.json'
    ja = set(json.load(open(f))) if os.path.exists(f) else set()
    sel, c = publico(); print(json.dumps(c, ensure_ascii=False), flush=True)
    sel = {t: n for t, n in sel.items() if t not in ja}
    if d3['TESTE'] not in ja: sel[d3['TESTE']] = 'Marcos'
    a = enviar(sel); json.dump(sorted(ja | set(a)), open(f, 'w'))
