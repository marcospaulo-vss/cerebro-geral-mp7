"""tipo: script · atualizado: 2026-11-27
Leva as 23 copies prontas (docs_copies.py) para o painel e para a planilha de MENSAGERIA do HT34. Só o que já existe; nada novo, nada enviado.
- copias(): {código da peça: {texto | html, pre, img}} -> DES['copias'] do fluxo de dados (sobe_ht34.py), que o painel mostra na gaveta de cada peça.
- python3 -I painel_copias.py --planilha : grava na planilha GRUPO T (texto), V (arte), Y (ID da peça) e E-MAIL R (assunto), Y (ID da peça)."""
import os, sys, json, subprocess
sys.dont_write_bytecode = True
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D); import docs_copies as C
PLAN = '1jtElVFHOIDKNQd61W5gfWPo4u71CXdzlLI0F_pJfwho'
COD = {'grupo-o1': 'ht34-grupo-01', 'grupo-28-09h': 'ht34-grupo-03', 'grupo-28-19h30': 'ht34-grupo-04', 'grupo-o2': 'ht34-grupo-05', 'grupo-29-19h30': 'ht34-grupo-06',
       'grupo-o3': 'ht34-grupo-14', 'grupo-o4': 'ht34-grupo-21', 'grupo-o5': 'ht34-grupo-30', 'grupo-o6': 'ht34-grupo-35', 'grupo-c1': 'ht34-grupo-38', 'grupo-c2': 'ht34-grupo-39',
       'grupo-e1': 'ht34-grupo-40', 'grupo-e2': 'ht34-grupo-41', 'grupo-e3': 'ht34-grupo-42', 'grupo-e4': 'ht34-grupo-43', 'grupo-e5': 'ht34-grupo-44'}
COD.update({f'email-o{n}': f'ht34-email-{n:02d}' for n in range(1, 8)})
DOC = {'grupo-o1': '1XApx6WNvA57bdmmi761YGpn4lfEV953WUJMHT9scGms', 'grupo-28-09h': '1dTjlqDUH3638Zj8zqoV3Du_5HaI4VRYsVcVOC5qhJIw', 'grupo-28-19h30': '1pcLi0KqBoBQVYw-zcra7TXHnVLbqAqx2if4a77qgyN0',
       'grupo-o2': '15CA3FkR0l95IxSjSp2UUXb8ccai5ohWiSTrIdquzVSY', 'grupo-29-19h30': '12p-1lVQ3ozaokKN6Ns8nXyLFe9Cqn_PC0OoVaDNd-Fs', 'grupo-o3': '1M2FsiI4fxNhTWICUprR6yINWBSbhmCUo13V7L7r2nqk',
       'grupo-o4': '1EsgXmsBm_2QCFZwSU7e5hO50q_jIiiKJ7v8T9YocTEA', 'grupo-o5': '141s-nzYq7Mg18g2bfs5-qyZcrugzc250F24nwTybhGk', 'grupo-o6': '1RQMNPeo-Qpg99pcUuga392It7wB6URmgXWzCD6Ih0MM',
       'grupo-c1': '1eYS_mrBc4CxdcJ6Uuac9szdGQ62ISaxOT0aA6PeA8qo', 'grupo-c2': '1BB82kTHQ04oklomUwOFA1FapCV5jyWy18hlRjQOwbSs', 'grupo-e1': '1haxvau_WkCMkLwX_c8v9HGIyAToOKaRFP4UIJBzDfec',
       'grupo-e2': '1MPFoo3EcWs2txTobbKi3yH5jnOtmRI2OlkKNKZsxU1Y', 'grupo-e3': '1HPr7CGjXvlEEoqFhJDxY4s2Oikua-o6nkKEEGwjGFVw', 'grupo-e4': '168jpLjz2V3QAJR61-EtXVthfZDcqSYahcGh7uDLJ0ws',
       'grupo-e5': '1AuWjpLIcZqkHhfyzp1PP5dS8fHkuF_LvleFWSTRbv54', 'email-o1': '1zLaq3mZBkQp3VKyvHjRnWGYggstDqrtUSBaWqQrwqW8', 'email-o2': '17KYF0HUcs6kttjeBhTZhDBCxvB7y_o-DG9d8DQ5UCq8',
       'email-o3': '1nq0r8FK7Tfy3V9ji06N13dlzPV2ubIsczbOgPnIg9DI', 'email-o4': '15_IgKXEkJCAucqSsSAS7eOZyEjvcs720k9tn8G28J88', 'email-o5': '1JJkNKjo5M41Iu_fD47H2VSlRq34lwsSDveifJR7L9Ho',
       'email-o6': '1CUQzVMSo2axQFxtcRb1Fm9TwyNemH6senLjwRV0wNQc', 'email-o7': '1EqAK9UadK2I9VkekT_VQZgMZ24mi5_YaEWBdg6haprk'}
thumb = lambda a: 'https://drive.google.com/thumbnail?id=%s&sz=w1000' % C.ART[a][0].split('/d/')[1].split('/')[0]

def texto(p):  # o que sai no grupo: versão LEAD (a maior parte dos grupos), com a linha de abertura dos leads; enquete com as opções
    rot = p['previas'][1 if p['id'].startswith('grupo-o') else 0][2]['corpo']
    if p['id'] == 'grupo-28-19h30': return p['copy'][0][1] + '\n\n' + p['copy'][1][1]
    return rot

def copias():
    o = {}
    for p in C.P:
        c = {'falta': '; '.join(p['antes'])}
        if p['canal'] == 'E-MAIL':
            m = p['email'][-1]  # O1: versão LEAD
            c.update({'html': m['html'].replace('%FIRSTNAME%', 'Maria').replace('%UNSUBSCRIBELINK%', '#'), 'pre': m['pre']})
        else:
            c['texto'] = texto(p)
            if p['arte']: c['img'] = thumb(p['arte'])
        o[COD[p['id']]] = c
    import cria_tpl_onboarding as T
    o['ht34-onb-01'] = {'texto': T.TEXTO.replace('{{1}}', 'Maria'), 'img': 'https://drive.google.com/thumbnail?id=1zNKHz0--foXMASwOqu2qkK3u8JxkLh08&sz=w1000',
                        'botoes': [['url' if b['type'] == 'URL' else 'reply', b['text']] for b in T.BOTOES], 'falta': 'Aprovação da Meta; teste no 1203; resposta do Já fiz (grupo) a receber'}
    return o
def docs(): return {**{COD[k]: 'https://docs.google.com/document/d/%s/edit' % v for k, v in DOC.items()}, 'ht34-onb-01': 'https://docs.google.com/document/d/1wPoiAP5Gs0VuZpZFpT_uRWggKY_4aCvqw3z4UjTeYVg/edit'}

def planilha():
    pl = os.path.join(D, '../../../../../automacao/planilha-local/planilha.py')
    g = lambda faixa, v: print(faixa, subprocess.run(['python3', '-I', pl, 'gravar', PLAN, faixa, json.dumps(v, ensure_ascii=False)], capture_output=True, text=True).stdout.strip()[:60])
    for p in C.P:
        cod, ln = COD[p['id']], p['linha']
        if p['canal'] == 'GRUPO':
            g(f"'GRUPO'!T{ln}", [[texto(p)]]); g(f"'GRUPO'!Y{ln}", [[cod]])
            if p['arte'] and p['id'] != 'grupo-o1': g(f"'GRUPO'!V{ln}", [[C.ART[p['arte']][0] + ' (%s opção A; outras opções: %s)' % (p['arte'].upper(), C.ART[p['arte']][1])]])
        else:
            g(f"'E-MAIL'!R{ln}", [[p['email'][0]['ass']]]); g(f"'E-MAIL'!Y{ln}", [[cod]])

if __name__ == '__main__' and '--planilha' in sys.argv: planilha()
