"""Desenho do fluxo [sem-07-2026-12] ALARME (usado pelo sobe_painel.py e por cria_alarme.py).
A cada 10 min e quando um fluxo do painel dá erro: roda alarme.js e, se houver algo urgente, avisa o 1203 pelo número 2976 (template pb_2026_11_alerta_u1)."""
import json, os
D = os.path.dirname(os.path.abspath(__file__)); H = os.path.expanduser
IB = 'https://8k6q23.api-us.infobip.com'; C_IB = {'httpHeaderAuth': {'id': 'i5lX6ZNnCHVFmhTb', 'name': 'Infobip'}}
def fluxo(TAB):
    DE = open(H('~/.config/infobip/remetente_2976')).read().strip(); PARA = open(H('~/.config/infobip/teste_1203')).read().strip()
    n = lambda i, nome, tipo, v, p, x, y, **k: {'id': f'00000000-0000-4000-9a1a-{i:012d}', 'name': nome, 'type': 'n8n-nodes-base.' + tipo, 'typeVersion': v, 'position': [x, y], 'parameters': p, **k}
    rl = lambda t: {'__rl': True, 'mode': 'id', 'value': TAB[t]}
    sch = [{'id': k, 'displayName': k, 'required': False, 'defaultMatch': False, 'display': True, 'type': 'string', 'canBeUsedToMatch': True} for k in ('chave', 'valor', 'quando')]
    nos = [n(0, 'A cada 10 minutos', 'scheduleTrigger', 1.2, {'rule': {'interval': [{'field': 'cronExpression', 'expression': '3,13,23,33,43,53 * * * *'}]}}, 0, 0),
           n(1, 'Erro em fluxo do painel', 'errorTrigger', 1, {}, 0, 200),
           n(2, 'Ler painel', 'dataTable', 1.1, {'resource': 'row', 'operation': 'get', 'dataTableId': rl('painel'), 'returnAll': True}, 220, 100, executeOnce=True, alwaysOutputData=True),
           n(3, 'Decidir alarme', 'code', 2, {'mode': 'runOnceForAllItems', 'jsCode': open(D + '/alarme.js').read()}, 440, 100),
           n(4, 'Guardar estado', 'dataTable', 1.1, {'resource': 'row', 'operation': 'upsert', 'dataTableId': rl('painel'), 'matchType': 'allConditions', 'filters': {'conditions': [{'keyName': 'chave', 'condition': 'eq', 'keyValue': '={{ $json.chave }}'}]}, 'columns': {'mappingMode': 'defineBelow', 'value': {k: '={{ $json.%s }}' % k for k in ('chave', 'valor', 'quando')}, 'matchingColumns': [], 'schema': sch}, 'options': {}}, 660, 0),
           n(5, 'Um item por aviso', 'code', 2, {'mode': 'runOnceForAllItems', 'jsCode': "return ($('Decidir alarme').first().json.avisos || []).map(a => ({ json: a }));"}, 660, 200),
           n(6, 'Avisar no WhatsApp 1203', 'httpRequest', 4.2, {'method': 'POST', 'url': IB + '/whatsapp/1/message/template', 'authentication': 'genericCredentialType', 'genericAuthType': 'httpHeaderAuth', 'sendBody': True, 'specifyBody': 'json',
              'jsonBody': '={{ JSON.stringify({ bulkId: "sem-07-2026-12-alarme", messages: [{ from: "%s", to: "%s", content: { templateName: "pb_2026_11_alerta_u1", language: "pt_BR", templateData: { body: { placeholders: [String($json.tit).slice(0, 200), String($json.det).replace(/\\s+/g, " ").slice(0, 700)] } } } }] }) }}' % (DE, PARA),
              'options': {'timeout': 30000, 'batching': {'batch': {'batchSize': 1, 'batchInterval': 2000}}}}, 880, 200, credentials=C_IB, onError='continueRegularOutput')]
    c = lambda a, b: {'node': b, 'type': 'main', 'index': 0}
    con = {'A cada 10 minutos': {'main': [[c(0, 'Ler painel')]]}, 'Erro em fluxo do painel': {'main': [[c(0, 'Ler painel')]]}, 'Ler painel': {'main': [[c(0, 'Decidir alarme')]]},
           'Decidir alarme': {'main': [[c(0, 'Guardar estado'), c(0, 'Um item por aviso')]]}, 'Um item por aviso': {'main': [[c(0, 'Avisar no WhatsApp 1203')]]}}
    return nos, con
