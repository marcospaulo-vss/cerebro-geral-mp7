"""Deixa no WhatsApp do Marcos Paulo só o que é urgente, em linguagem clara (pedido de 06/11/2026).
Ajusta os fluxos [pb-2026-11] ALERTAS e GATILHO DE ENVIO. O MONITOR DE GRUPO se ajusta em cria-monitor-grupo.py.
Uso: python3 -I ajusta-avisos-urgentes.py [--escrever]   (sem a opção, só grava os códigos em /tmp para teste)"""
import json, os, sys, urllib.request
K = open(os.path.expanduser('~/.config/n8n/api_key')).read().strip(); B = 'https://n8n.grupoparticipa.app.br/api/v1'
def api(m, p, d=None):
    r = urllib.request.Request(B + p, method=m, data=json.dumps(d).encode() if d is not None else None, headers={'X-N8N-API-KEY': K, 'Content-Type': 'application/json'})
    return json.load(urllib.request.urlopen(r, timeout=90))
AVALIAR = r"""
const hoje = $now.setZone('America/Sao_Paulo');
const fmt = (d) => d.toFormat('yyyy-MM-dd HH:mm');
const min = (m) => fmt(hoje.minus({ minutes: m }));
const SALDO_MIN = 2000, TEMPLATES = ['pb_2026_11_on_mql_u5', 'pb_2026_11_on_ak1_u5'];
const CHAME = 'O que fazer: me chame aqui no Claude para eu verificar.';
const pro = [];
// rodadas: quantas verificações seguidas (de 5 em 5 min) o problema precisa durar para virar aviso
const add = (chave, problema, detalhe, rodadas = 1) => pro.push({ chave, problema, detalhe, rodadas });
// 1. Saldo da Infobip
const sal = $('Saldo Infobip').first().json;
if (sal.statusCode !== 200) add('api-fora', 'A Infobip não responde há pelo menos 15 minutos', 'Enquanto isso, as boas-vindas e os disparos de API podem não sair. ' + CHAME, 3);
else if (Number(sal.body?.balance) < SALDO_MIN) add('saldo', 'O saldo da Infobip está acabando: R$ ' + Number(sal.body.balance).toFixed(2), 'Se zerar, as boas-vindas e os disparos de API param de sair. O que fazer: recarregue o saldo na Infobip.');
// 2. Templates do onboarding
const tp = $('Templates').first().json;
if (tp.statusCode === 200) { const lista = tp.body?.templates || []; for (const n of TEMPLATES) { const t = lista.find(x => x.name === n); const para = 'Quem se inscreve agora pode não receber a mensagem com o link do grupo. ' + CHAME; if (!t) add('tpl-' + n, 'O template de boas-vindas ' + n + ' sumiu da Infobip', para); else if (t.status !== 'APPROVED') add('tpl-' + n, 'O template de boas-vindas ' + n + ' saiu do ar (' + t.status + ')', para); else if (t.category !== 'UTILITY') add('cat-' + n, 'A Meta mudou a categoria do template de boas-vindas ' + n + ' para ' + t.category, 'As boas-vindas continuam saindo, mas cada envio passa a custar mais. ' + CHAME); } }
// 3. Envios recusados e falta de envio
const env = $('Enviados').all().map(i => i.json).filter(r => r.telefone && r.quando);
const rec = env.filter(r => r.quando >= min(30) && !/^20\d/.test(String(r.status)));
if (rec.length) add('recusado', 'A Infobip recusou ' + rec.length + ' boas-vindas nos últimos 30 minutos', 'Esses inscritos não receberam o link do grupo. ' + CHAME);
const h = hoje.hour;
if (h >= 8 && h < 22 && !env.some(r => r.quando >= min(90))) add('sem-envio', 'Nenhuma mensagem de boas-vindas saiu nos últimos 90 minutos', 'Pode ser falta de inscrição nova ou o fluxo pode ter parado. ' + CHAME);
// 4. Falhas de entrega
const ent = $('Entregas').all().map(i => i.json).filter(r => r.quando >= min(60));
const fal = ent.filter(r => ['UNDELIVERABLE', 'REJECTED', 'EXPIRED'].includes(r.grupo)), bom = ent.filter(r => r.grupo === 'DELIVERED');
if (fal.length >= 5 && fal.length / (fal.length + bom.length) >= 0.2) add('entrega', 'Muitas boas-vindas não chegaram: ' + fal.length + ' falhas e ' + bom.length + ' entregas na última hora', 'Essas pessoas não receberam o link do grupo. ' + CHAME);
// 5. Planilha: só vira aviso depois de 3 horas seguidas (36 rodadas), porque não atrapalha o lead
const ab = $('Hora da planilha').first().json; const txt = ab.r?.[0]?.[0] || '';
const m = String(txt).match(/(\d{2})\/(\d{2})\/(\d{4}) (\d{2}:\d{2})/);
const PLAN = 'As mensagens continuam saindo, mas os números da planilha estão velhos. ' + CHAME;
if (!m) add('planilha', 'A planilha do onboarding está sem leitura há 3 horas', PLAN, 36);
else if (`${m[3]}-${m[1 + 1]}-${m[1]} ${m[4]}` < min(15)) add('planilha', 'A planilha do onboarding está parada há pelo menos 3 horas', PLAN, 36);
// Precisa durar as rodadas pedidas; repete a cada 4 h; das 23h às 7h segura e manda às 7h
const st = $getWorkflowStaticData('global'); st.ult = st.ult || {}; st.seq = st.seq || {}; st.pend = st.pend || [];
const vistos = {}; for (const p of pro) { vistos[p.chave] = (st.seq[p.chave] || 0) + 1; }
st.seq = vistos;
if (h < 7 || h >= 23) return [];
const novos = pro.filter(p => st.seq[p.chave] >= p.rodadas && (!st.ult[p.chave] || st.ult[p.chave] < fmt(hoje.minus({ hours: 4 }))));
for (const p of novos) st.ult[p.chave] = fmt(hoje);
const pend = st.pend; st.pend = [];
return [...pend, ...novos].map(p => ({ json: { problema: p.problema, detalhe: p.detalhe } }));
"""
ERRO = r"""
const e = $input.first().json; const nome = e.workflow?.name || 'fluxo';
const hoje = $now.setZone('America/Sao_Paulo'); const q = hoje.toFormat('yyyy-MM-dd HH:mm');
const st = $getWorkflowStaticData('global'); st.ult = st.ult || {}; st.err = st.err || {}; st.pend = st.pend || [];
const CHAME = 'O que fazer: me chame aqui no Claude para eu verificar.';
// Fluxo que só atualiza planilha pode falhar de vez em quando e se corrigir na rodada seguinte: só avisa se insistir
const regras = [
  { re: /CONFERÊNCIA/, n: 6, min: 120, problema: 'A conferência de quem recebeu as boas-vindas está falhando sem parar', detalhe: 'Foram 6 falhas em 2 horas. As mensagens continuam saindo; só a planilha de conferência fica desatualizada. ' + CHAME },
  { re: /ATUALIZA/, n: 3, min: 240, problema: 'A atualização da planilha PB-CLAUDEMP7 está falhando sem parar', detalhe: 'Foram 3 falhas seguidas em 4 horas. Os envios não param, mas os números da planilha ficam velhos. ' + CHAME },
  { re: /INSCRITO/, n: 1, min: 1, problema: 'Falhou o envio de boas-vindas para um inscrito', detalhe: 'Essa pessoa pode ter ficado sem o link do grupo e, se continuar, outros inscritos também. ' + CHAME },
  { re: /BOTÕES/, n: 1, min: 1, problema: 'Falhou a resposta ao botão da mensagem de boas-vindas', detalhe: 'Quem clicou no botão pode ter ficado sem resposta. ' + CHAME }
];
const r = regras.find(x => x.re.test(nome)) || { n: 1, min: 1, problema: 'Falhou a automação ' + nome.replace('[pb-2026-11] ', '').slice(0, 70), detalhe: CHAME };
const k = 'erro-' + nome, corte = hoje.minus({ minutes: r.min }).toFormat('yyyy-MM-dd HH:mm');
st.err[k] = [...(st.err[k] || []).filter(x => x >= corte), q];
if (st.err[k].length < r.n) return [];
if (st.ult[k] && st.ult[k] >= hoje.minus({ hours: 2 }).toFormat('yyyy-MM-dd HH:mm')) return [];
st.ult[k] = q; st.err[k] = [];
const aviso = { problema: r.problema, detalhe: r.detalhe };
if (hoje.hour < 7 || hoje.hour >= 23) { st.pend.push(aviso); return []; }
return [{ json: aviso }];
"""
FILTRO = r"""
return $input.all().filter(i => i.json.urgente).map(i => ({ json: { problema: i.json.urgente.tit, detalhe: i.json.urgente.det } }));
"""
CORPO = lambda p: '={{ JSON.stringify({ bulkId: "pb-2026-11-alerta", messages: [{ from: "%s", to: "%s", content: { templateName: "pb_2026_11_alerta_u1", language: "pt_BR", templateData: { body: { placeholders: [String($json.problema).replace(/\\s+/g, " ").slice(0, 200), String($json.detalhe).replace(/\\s+/g, " ").slice(0, 700)] } } } }] }) }}' % p
def envia(w):
    if '--escrever' in sys.argv:
        ajustes = {k: v for k, v in w['settings'].items() if k in ('executionOrder', 'timezone', 'errorWorkflow', 'availableInMCP')}
        print(w['name'], api('PUT', '/workflows/' + w['id'], {'name': w['name'], 'nodes': w['nodes'], 'connections': w['connections'], 'settings': ajustes})['active'])
DE = open(os.path.expanduser('~/.config/infobip/remetente_2976')).read().strip(); PARA = open(os.path.expanduser('~/.config/infobip/teste_1203')).read().strip()
a = api('GET', '/workflows/u5heMFRHHQ75DlNC')
for n in a['nodes']:
    if n['name'] == 'Avaliar': n['parameters']['jsCode'] = AVALIAR
    if n['name'] == 'Montar erro': n['parameters']['jsCode'] = ERRO
    if n['name'] == 'WhatsApp para o 1203': n['parameters']['jsonBody'] = CORPO((DE, PARA))
g = api('GET', '/workflows/H4ij4VxCSvGXkYZo')
c = next(n for n in g['nodes'] if n['name'] == 'Conferir envios novos')
js = c['parameters']['jsCode']
velho = "  saida.push({ json: { bulk: x.bulk, problema, detalhe,"
novo = r"""  // Envio normal não avisa. Avisa só com muita falha ou conferência reprovada
  const taxa = x.env ? x.fal / x.env : 0;
  const erros = c.filter(s => s.startsWith('❌')).map(s => s.replace('❌ ', '').replace(/^Planilha: /, '').toLowerCase());
  let urgente = null;
  if (taxa >= 0.2 || erros.length) {
    const partes = [];
    if (taxa >= 0.2) partes.push(x.fal + ' de ' + x.env + ' mensagens falharam');
    if (erros.length) partes.push('faltou conferir: ' + erros.join('; '));
    urgente = { tit: 'O disparo "' + nomeEnvio + '" das ' + hora(x.ini) + ' saiu com problema', det: partes.join('. ') + '. O que fazer: me chame aqui no Claude antes do próximo envio.' };
  }
  saida.push({ json: { urgente, bulk: x.bulk, problema, detalhe,"""
if 'Envio normal não avisa' not in js:
    assert velho in js
    c['parameters']['jsCode'] = js.replace(velho, novo)
if not any(n['name'] == 'Só o que é urgente' for n in g['nodes']):
    g['nodes'].append({'id': 'urg1', 'name': 'Só o que é urgente', 'type': 'n8n-nodes-base.code', 'typeVersion': 2, 'position': [c['position'][0] + 120, c['position'][1] - 160], 'parameters': {'mode': 'runOnceForAllItems', 'jsCode': FILTRO}})
    s = g['connections']['Conferir envios novos']['main'][0]
    s[[x['node'] for x in s].index('Avisar no WhatsApp 1203')]['node'] = 'Só o que é urgente'
    g['connections']['Só o que é urgente'] = {'main': [[{'node': 'Avisar no WhatsApp 1203', 'type': 'main', 'index': 0}]]}
for n in g['nodes']:
    if n['name'] == 'Avisar no WhatsApp 1203': n['parameters']['jsonBody'] = CORPO((DE, PARA))
if len(sys.argv) > 2:
    json.dump({'a': AVALIAR, 'e': ERRO, 'g': c['parameters']['jsCode'], 'f': FILTRO}, open(sys.argv[2], 'w'), ensure_ascii=False)
envia(a); envia(g)
