"""Espera o template do vídeo 1 aprovar em Utilidade, testa no 1203 e liga o fluxo do n8n (19h00 teste, 19h05 envio). Marketing ou recusa: não liga e marca NÃO ENVIADO."""
import json, os, subprocess, sys, time
D = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(D + '/../../../../../../..')
rd = lambda *a: subprocess.run(['python3', '-I', *a], capture_output=True, text=True, cwd=R)
log = lambda *a: print(time.strftime('%H:%M:%S'), *a, flush=True)
def pl(r, v): rd('automacao/planilha-local/planilha.py', 'gravar', '1iUl1EgFvVJnixnumHY-LAuVMpIw14AAPuywtOnFkVYE', r, json.dumps(v, ensure_ascii=False))
fim = time.mktime(time.strptime('2026-11-26 18:50', '%Y-%m-%d %H:%M'))
while time.time() < fim:
    v = rd(D + '/v1.py', '--ver').stdout.strip(); log(v)
    if 'APPROVED' in v and 'UTILITY' in v: break
    if 'MARKETING' in v or 'REJECTED' in v:
        pl('API!H24', [['NÃO ENVIADO']]); pl('API!AA24', [[f'Template {v}: não sai sem ordem (Marketing R$ 0,47)']]); subprocess.run(['osascript', '-e', 'display notification "Template do vídeo 1 não passou em Utilidade" with title "sem-07"']); sys.exit(1)
    time.sleep(60)
else:
    pl('API!H24', [['NÃO ENVIADO']]); pl('API!AA24', [['Template sem aprovação até 18:50']]); subprocess.run(['osascript', '-e', 'display notification "Template do vídeo 1 sem aprovação" with title "sem-07"']); sys.exit(1)
r = rd(D + '/v1.py', '--teste-api'); log('teste 1203', r.stdout.strip(), r.stderr[-200:])
r = rd(D + '/../n8n/v1-agenda.py', '--sobe', '19:00'); log('n8n', r.stdout.strip(), r.stderr[-300:])
ok = 'ativo True' in r.stdout
pl('API!H24', [['AGENDADO' if ok else 'NÃO ENVIADO']]); pl('API!AA24', [[('Template aprovado em Utilidade; teste no 1203 às ' + time.strftime('%H:%M') + '. Sai pelo n8n às 19:05 (teste 19:00)') if ok else 'Fluxo do n8n não ligou: conferir']])
log('FIM', ok)
