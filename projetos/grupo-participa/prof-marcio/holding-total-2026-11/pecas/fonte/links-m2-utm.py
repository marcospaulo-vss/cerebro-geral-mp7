"""HT33, Meteórico 2: padroniza UTMs e sck de todos os links do M2 no Switchy (o.holdingtotal.com.br), pedido de 17/11 (prazo 18/11 8h).
Padrão: utm_source = ferramenta do canal (infobip, ActiveCampaign, sendflow, liguelead), utm_medium = canal (api, email, grupo, sms),
utm_campaign = ht33-m2, utm_content = peça (nome do painel), utm_term = lista/grupo quando houver; sck = source|medium|ht33-m2|content|term.
1) Links que já existem: troca só o destino (o slug não muda; api-NN e email-NN estão nos envios de hoje 19h30).
2) Links novos, um por peça de 18/11 com link (slug com cara de copy + sufixo do canal: -ap API, -e e-mail, -g grupo, -s SMS).
Página de venda do M2 = holdingtotal.com.br/ak1/ (planilha Links e UTM's, aba Meteórico HT33). Grupo do meteórico = sndflw.com/i/Ug2JIHCOL37YrulCTRbb.
Uso: python3 -I links-m2-utm.py --plano | --aplicar"""
import json, os, sys, time, urllib.request, urllib.error, urllib.parse
K = open(os.path.expanduser('~/.config/switchy/api_key')).read().strip()
GQ = 'https://graphql.switchy.io/v1/graphql'
GRUPO = 'https://sndflw.com/i/Ug2JIHCOL37YrulCTRbb'
AK1 = 'https://holdingtotal.com.br/ak1/'
CAMP = 'ht33-m2'
CAN = {'api': ('infobip', 'api'), 'email': ('ActiveCampaign', 'email'), 'grupo': ('sendflow', 'grupo'), 'sms': ('liguelead', 'sms')}
LISTAS = {'02': '02-pre-checkout-mp', '03': '03-thb-vence-2026', '04': '04-thb-vence-2027', '05': '05-black-c2-isca', '06': '06-black-c2-consultoria',
          '07': '07-black-c3', '08': '08-acelera-sem-hm', '09': '09-ex-alunos-thb', '10': '10-pre-checkout-acelera', '11': '11-mql-curso-nacional', '12': '12-leads-curso-nacional'}
ALUNO = ('03', '04', '09')
GA_CAMP = ['cnhf', 'black', 'htant26', 'acelera', 'ht2509', 'htantigo', 'leads', 'webin', 'captacao']

def url(base, canal, content, term=''):
    s, m = CAN[canal]
    q = {'utm_source': s, 'utm_medium': m, 'utm_campaign': CAMP, 'utm_content': content}
    if term: q['utm_term'] = term
    q['sck'] = f'{s}|{m}|{CAMP}|{content}|{term}'
    return base + '?' + urllib.parse.urlencode(q)

# (slug, peça, canal, destino-base, utm_content, utm_term, título)
EXIST = []
for nn, t in LISTAS.items():
    EXIST.append((f'api-{nn}', 'M2-API-1 e M2-API-2 (entrada no grupo)', 'api', GRUPO, 'm2-api-entrada', t, f'HT33 M2 · API entrada no grupo · lista {nn}'))
    EXIST.append((f'email-{nn}', 'M2-EMAIL-1 e M2-EMAIL-2 (entrada no grupo)', 'email', GRUPO, 'm2-email-entrada', t, f'HT33 M2 · e-mail entrada no grupo · lista {nn}'))
    EXIST.append((f'm2-api-{nn}', 'página de venda · API (reserva por lista)', 'api', AK1, 'm2-venda', t, f'HT33 M2 · página de venda · api · {t}'))
    EXIST.append((f'm2-email-{nn}', 'página de venda · e-mail (reserva por lista)', 'email', AK1, 'm2-venda', t, f'HT33 M2 · página de venda · email · {t}'))
EXIST += [('ga', 'M2-GA-1 a 5 (entrada no grupo, grupos antigos)', 'grupo', GRUPO, 'm2-ga-entrada', 'grupos-antigos', 'HT33 M2 · grupos antigos · entrada no grupo do meteórico'),
          ('m2-grupo', 'página de venda · grupo atual (reserva)', 'grupo', AK1, 'm2-venda', 'grupo-atual', 'HT33 M2 · página de venda · grupo atual'),
          ('m2-ga', 'página de venda · grupos antigos (reserva)', 'grupo', AK1, 'm2-venda', 'grupos-antigos', 'HT33 M2 · página de venda · grupos antigos'),
          ('api-i', 'ISCA-JT-02 e ISCA-QC-02 (Garantir meu acesso)', 'api', AK1, 'isca-02-garantir-acesso', 'fluxo-isca', 'HT33 M2 · Fluxo da Isca · JT-02 e QC-02 · página de venda'),
          ('o-que-o-stf-decidiu-ap', 'sem uso (M2-API-1, trocado por api-NN)', 'api', GRUPO, 'm2-api-b03-ga1', LISTAS['03'], 'HT33 M2 API-1 aluno (sem uso)'),
          ('o-que-o-stf-decidiu-2-ap', 'sem uso (M2-API-1, trocado por api-NN)', 'api', GRUPO, 'm2-api-b04-ga1', LISTAS['04'], 'HT33 M2 API-1 aluno (sem uso)'),
          ('a-porta-do-itbi-jt-ap', 'sem uso (ISCA-JT-02, trocado por api-i)', 'api', GRUPO, 'isca-jt-grupo', 'fluxo-isca', 'HT33 Fluxo da Isca isca-jt-grupo (sem uso)'),
          ('a-porta-do-itbi-qc-ap', 'sem uso (ISCA-QC-02, trocado por api-i)', 'api', GRUPO, 'isca-qc-grupo', 'fluxo-isca', 'HT33 Fluxo da Isca isca-qc-grupo (sem uso)')]
NOVOS = []
for nn, t in LISTAS.items():
    NOVOS.append((f'o-video-de-hoje-{nn}-e', f'M2-EMAIL-QUA10-{"ALUNO" if nn in ALUNO else "LEAD"}', 'email', AK1, f'm2-email-b{nn}-qua10', t, f'HT33 M2 · e-mail qua 10h · lista {nn}'))
    NOVOS.append((f'ainda-da-tempo-{nn}-e', f'M2-EMAIL-QUA18-{"ALUNO" if nn in ALUNO else "LEAD"}', 'email', AK1, f'm2-email-b{nn}-qua18', t, f'HT33 M2 · e-mail qua 18h · lista {nn}'))
    NOVOS.append((f'falta-uma-hora-{nn}-e', f'M2-EMAIL-QUA21-{"ALUNO" if nn in ALUNO else "LEAD"}', 'email', AK1, f'm2-email-b{nn}-qua21', t, f'HT33 M2 · e-mail qua 21h · lista {nn}'))
SALA = [('video-do-prof-marcio-g', 'M2-SALA-12', 'sala-qua-09h'), ('duvidas-e-oferta-g', 'M2-SALA-13', 'sala-qua-0930'), ('quem-aplicou-o-metodo-g', 'M2-SALA-14', 'sala-qua-11h'),
        ('a-familia-do-imovel-alugado-g', 'M2-SALA-15', 'sala-qua-14h'), ('o-audio-de-hoje-g', 'M2-SALA-17', 'sala-qua-17h'), ('faltam-3-horas-g', 'M2-SALA-18', 'sala-qua-19h'),
        ('falta-1-hora-g', 'M2-SALA-19', 'sala-qua-21h'), ('10-minutos-g', 'M2-SALA-20', 'sala-qua-2150'), ('quanto-custa-g', 'M2-SALA-R1', 'r1'), ('como-pagar-g', 'M2-SALA-R2', 'r2')]
NOVOS += [(s, p, 'grupo', AK1, c, 'grupo-meteorico', f'HT33 M2 · grupo do meteórico · {p}') for s, p, c in SALA]
for c in GA_CAMP:
    NOVOS.append((f'o-video-das-9h-{c}-g', 'M2-GA-QUA-10H', 'grupo', AK1, 'm2-ga-qua10', c, f'HT33 M2 · grupos antigos · qua 10h · {c}'))
    NOVOS.append((f'ultima-chamada-{c}-g', 'M2-GA-QUA-20H', 'grupo', AK1, 'm2-ga-qua20', c, f'HT33 M2 · grupos antigos · qua 20h · {c}'))
NOVOS += [('comeca-as-9h-ap', 'M2-API-3', 'api', GRUPO, 'm2-api-cliques-comeca', 'cliques-sem-entrada', 'HT33 M2 · API-3 qua 7h · começa às 9h'),
          ('conclua-sua-inscricao-ap', 'M2-API-ABAND', 'api', AK1, 'm2-api-aband-qua19', 'checkout-abandonado', 'HT33 M2 · API checkout abandonado qua 19h'),
          ('comeca-as-9h-s', 'M2-SMS-3', 'sms', GRUPO, 'm2-sms-quentes-comeca', 'quentes', 'HT33 M2 · SMS-3 qua · começa às 9h'),
          ('falta-uma-hora-s', 'M2-SMS-21H', 'sms', AK1, 'm2-sms-grupo-qua21', 'sala-sem-compra', 'HT33 M2 · SMS qua 21h · falta 1 hora')]

def gq(q): return json.load(urllib.request.urlopen(urllib.request.Request(GQ, data=json.dumps({'query': q}).encode(), headers={'Api-Authorization': K, 'Content-Type': 'application/json'}), timeout=60))['data']['links']
def rest(metodo, caminho, corpo):
    r = urllib.request.Request('https://api.switchy.io/v1/' + caminho, data=json.dumps(corpo).encode(), method=metodo,
                               headers={'Api-Authorization': K, 'Content-Type': 'application/json', 'User-Agent': 'ht33-mensageria'})
    try: urllib.request.urlopen(r, timeout=60); return 'ok'
    except urllib.error.HTTPError as e: return f'ERRO {e.code} {e.read()[:150]}'

if __name__ == '__main__':
    ids = [e[0] for e in EXIST] + [n[0] for n in NOVOS]
    atual = {l['id']: l for l in gq('{ links(where:{domain:{_eq:"o.holdingtotal.com.br"}, id:{_in:%s}}){ uniq id url title } }' % json.dumps(ids))}
    if '--aplicar' in sys.argv:
        bk = os.path.expanduser(time.strftime('~/ht-agenda/backups/utm_m2_%H%M.json')); json.dump(atual, open(bk, 'w'), ensure_ascii=False, indent=1); print('backup', bk, len(atual))
    plano = []
    for s, p, c, b, ct, tm, ti in EXIST:
        novo = url(b, c, ct, tm); a = atual.get(s)
        acao = 'falta no Switchy' if not a else ('igual' if a['url'] == novo else 'trocar destino')
        if '--aplicar' in sys.argv and acao == 'trocar destino': acao = rest('PUT', f"links/{a['uniq']}", {'link': {'url': novo, 'title': ti}}); time.sleep(0.4)
        plano.append({'slug': s, 'peca': p, 'canal': c, 'content': ct, 'term': tm, 'antes': a and a['url'], 'depois': novo, 'acao': acao})
    for s, p, c, b, ct, tm, ti in NOVOS:
        novo = url(b, c, ct, tm); a = atual.get(s)
        acao = ('igual' if a['url'] == novo else 'existe com outro destino') if a else 'criar'
        if '--aplicar' in sys.argv and acao == 'criar':
            acao = rest('POST', 'links/create', {'link': {'domain': 'o.holdingtotal.com.br', 'id': s, 'url': novo, 'title': ti, 'tags': ['holding-total-2026-11', 'ht33-m2', c]}}); time.sleep(0.4)
        plano.append({'slug': s, 'peca': p, 'canal': c, 'content': ct, 'term': tm, 'antes': a and a['url'], 'depois': novo, 'acao': acao})
    json.dump(plano, open(os.path.expanduser('~/ht-agenda/utm_m2_plano.json'), 'w'), ensure_ascii=False, indent=1)
    from collections import Counter; print(Counter(x['acao'] for x in plano))
    for x in plano:
        if x['acao'] not in ('ok', 'criar', 'trocar destino', 'igual'): print(x['slug'], x['acao'])
