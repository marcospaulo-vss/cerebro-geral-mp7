"""tipo: script · atualizado: 2026-12-16
Aba PENDENTES ATIVAÇÃO da planilha de MENSAGERIA do HT34 (pedido do Marcos Paulo, 16/12: "a planilha atualizando com os leads que não fizeram as ações").
Fluxo n8n "[holding-total-2026-12] PENDENTES · ativação", a cada 5 min: lê Compradores HT 34 e Ativação Sócios HT 34 na planilha de ativação
da equipe (só leitura) e regrava a aba com quem falta grupo e/ou check-in. Mesma base do DASHBOARD da equipe: coluna "Ativação completa?" SIM/NÃO.
Nome, telefone e e-mail só passam pelo n8n e vão para a planilha; nada de lead é gravado no repositório.
IMPORTRANGE não serve: a planilha de MENSAGERIA não tem acesso liberado à da equipe (precisaria de um clique em "Permitir acesso").
Uso: python3 -I sobe_pendentes.py"""
import json, os, urllib.request, urllib.error

K = open(os.path.expanduser('~/.config/n8n/api_key')).read().strip(); N = 'https://n8n.grupoparticipa.app.br/api/v1'
PONTE = open(os.path.expanduser('~/.config/planilha/ponte')).read().split()[0]
MENS, ATIV = '1jtElVFHOIDKNQd61W5gfWPo4u71CXdzlLI0F_pJfwho', '13ZFdEXrUpvEUQkHMZUNthyY6ACcj09Q-D9UDA3EYb0g'
FLUXO = '[holding-total-2026-12] PENDENTES · ativação'
PC = {'httpCustomAuth': {'id': 'xvWcVinCLH1kvvKn', 'name': 'Ponte planilhas'}}
ABA = "'PENDENTES ATIVAÇÃO'"

def api(m, c, b=None):
    r = urllib.request.Request(N + c, data=json.dumps(b).encode() if b is not None else None, method=m, headers={'X-N8N-API-KEY': K, 'Content-Type': 'application/json'})
    try:
        with urllib.request.urlopen(r, timeout=60) as x:
            t = x.read(); return json.loads(t) if t else {}
    except urllib.error.HTTPError as e: print(m, c, e.code, e.read().decode()[:500]); raise

def no(i, nome, tipo, v, p, **k): return {'id': f'00000000-0000-4000-9349-{i:012d}', 'name': nome, 'type': 'n8n-nodes-base.' + tipo, 'typeVersion': v, 'position': [220 * i, 0], 'parameters': p, **k}
def ponte(i, nome, corpo, **k): return no(i, nome, 'httpRequest', 4.2, {'method': 'POST', 'url': PONTE, 'authentication': 'genericCredentialType', 'genericAuthType': 'httpCustomAuth',
    'sendBody': True, 'specifyBody': 'json', 'jsonBody': corpo, 'options': {'timeout': 120000}}, credentials=PC, executeOnce=True, onError='continueRegularOutput', **k)

MONTA = r"""
const R = (n) => { try { const j = $(n).first().json; return j.ok ? (j.r || []) : null; } catch (e) { return null; } };
const C = R('Compradores'), S = R('Socios');
if (!C || !S) return [];   // leitura falhou: não apaga a aba
const U = (v) => String(v ?? '').trim().toUpperCase();
const falta = (g, k) => !k ? (!g ? '1. Falta grupo e check-in' : '2. Falta só o check-in') : (!g ? '3. Falta só o grupo' : '');
const comp = C.filter((r) => ['SIM', 'NÃO'].includes(U(r[17]))).map((r) => { const g = U(r[9]) === 'SIM', k = U(r[14]) === 'SIM';
  return [falta(g, k), r[1], String(r[4] || ''), r[3], String(r[0] || '').slice(0, 10), g ? 'SIM' : 'NÃO', k ? 'SIM' : 'NÃO', r[10] || ''] })
  .filter((x) => x[0]).sort((a, b) => a[0].localeCompare(b[0]) || a[4].split('/').reverse().join('').localeCompare(b[4].split('/').reverse().join('')));
const soc = S.filter((r) => ['SIM', 'NÃO'].includes(U(r[13]))).map((r) => { const g = U(r[11]) === 'SIM', k = U(r[12]) === 'SIM';
  return [falta(g, k), r[4], String(r[7] || ''), r[6], r[0], g ? 'SIM' : 'NÃO', k ? 'SIM' : 'NÃO'] }).filter((x) => x[0]).sort((a, b) => a[0].localeCompare(b[0]));
const n = (p) => comp.filter((x) => x[0].startsWith(p)).length;
const agora = new Date(Date.now() - 3 * 3600e3).toISOString(), quando = agora.slice(8, 10) + '/' + agora.slice(5, 7) + ' ' + agora.slice(11, 16);
const W = 16, L = [];
const lin = (a) => { const x = a.slice(0, W); while (x.length < W) x.push(''); L.push(x); };
lin(['PENDENTES DA ATIVAÇÃO · HT34 · atualiza sozinho a cada 5 min (fluxo PENDENTES · ativação; fonte: planilha de ativação da equipe)']);
lin(['Atualizado em ' + quando + ' · base: coluna "Ativação completa?" SIM/NÃO; grupo = coluna J, check-in = coluna O']);
lin([]);
lin(['Falta tudo (grupo e check-in)', n('1.'), 'Falta só o check-in', n('2.'), 'Falta só o grupo', n('3.'), 'Compradores pendentes', comp.length, '', 'Sócios pendentes', soc.length]);
lin([]); lin([]);
lin(['COMPRADORES', '', '', '', '', '', '', '', '', 'SÓCIOS INDICADOS']);
lin(['O que falta', 'Nome', 'Telefone', 'E-mail', 'Compra', 'Entrou no grupo?', 'Fez check-in?', 'Responsável', '', 'O que falta', 'Sócio', 'Telefone', 'E-mail', 'Titular', 'Entrou no grupo?', 'Fez check-in?']);
for (let i = 0; i < Math.max(comp.length, soc.length); i++) lin([...(comp[i] || ['', '', '', '', '', '', '', '']), '', ...(soc[i] || [])]);
while (L.length < 300) lin([]);
return [{ json: { op: 'gravar', id: '__MENS__', intervalo: "__ABA__!A1:P300", valores: L.slice(0, 300) } }];
""".replace('__MENS__', MENS).replace('__ABA__', ABA)

nos = [
    no(0, 'A cada 5 min', 'scheduleTrigger', 1.2, {'rule': {'interval': [{'field': 'cronExpression', 'expression': '*/5 * * * *'}]}}),
    ponte(1, 'Compradores', json.dumps({'op': 'ler', 'id': ATIV, 'intervalo': "'Compradores HT 34'!A2:S2000"})),
    ponte(2, 'Socios', json.dumps({'op': 'ler', 'id': ATIV, 'intervalo': "'Ativação Sócios HT 34'!A2:N500"})),
    no(3, 'Montar', 'code', 2, {'mode': 'runOnceForAllItems', 'jsCode': MONTA}),
    ponte(4, 'Gravar na planilha', '={{ JSON.stringify($json) }}'),
]
ordem = [x['name'] for x in nos]
con = {a: {'main': [[{'node': b, 'type': 'main', 'index': 0}]]} for a, b in zip(ordem, ordem[1:])}
S = {'executionOrder': 'v1', 'timezone': 'America/Sao_Paulo', 'saveDataSuccessExecution': 'none', 'saveExecutionProgress': False}
if __name__ == '__main__':
    ja = {x['name']: x['id'] for x in api('GET', '/workflows?limit=250')['data']}
    bd = {'name': FLUXO, 'nodes': nos, 'connections': con, 'settings': S}
    r = api('PUT', '/workflows/' + ja[FLUXO], bd) if FLUXO in ja else api('POST', '/workflows', bd)
    api('POST', f"/workflows/{r['id']}/activate"); print('ativo', r['id'], FLUXO)
