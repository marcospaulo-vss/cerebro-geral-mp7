"""HT33, Imersão (20 a 22/11): API pelo 7946 só para os aptos da planilha de leads da imersão (aba Aptos, lida na hora; nada de lead aqui).
Ordem dele 19/11 17h30: templates em Utilidade, teste no 1203 antes, link do suporte o.holdingtotal.com.br/suporte_ht.
VESPERA = texto do WhatsApp "É amanhã" (doc da planilha [HT 33] DISPAROS). O corpo passava de 1.024 caracteres, então os dois links
viraram botões (área de membros e suporte); o resto do texto é igual.
Fora: SAIR (tabela n8n). Contato nunca repetido (marcação em ~/ht-agenda/ht33-imersao-<peca>).
Uso: python3 -I imersao-api.py PECA --criar | --status | --contar | --teste | --envio"""
import json, os, re, subprocess, sys, time, urllib.error, urllib.request
IB = 'https://' + os.environ['INFOBIP_BASE_URL'].replace('https://', '')
H = {'Authorization': 'App ' + os.environ['INFOBIP_API_KEY'], 'Accept': 'application/json', 'Content-Type': 'application/json'}
FROM = open(os.path.expanduser('~/.config/infobip/remetente_7946')).read().strip()
TESTE = open(os.path.expanduser('~/.config/infobip/teste_1203')).read().strip()
NK = open(os.path.expanduser('~/.config/n8n/api_key')).read().strip()
LEADS = '1abAlJdgI5AGYMPeZ5LGTnnwNqGfoH8_6lvO7SikDaa4'
PONTE = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../../../../automacao/planilha-local/planilha.py'))
B_AREA = ('Área de membros', 'https://holdingtotal.obv.io/')
B_SUP = ('Falar com o suporte', 'https://o.holdingtotal.com.br/suporte_ht')
T = {
 'VESPERA': ('ht33_imersao_vespera_u', [B_AREA, B_SUP],
  'Prepare-se! Amanhã começa o Holding Total 🚀\n\nAqui é o Marcio Carvalho de Sá! Amanhã damos início ao Holding Total e estou muito empolgado pra compartilhar com vocês tudo que preparamos.\n\n'
  '🗓️ Datas: 20, 21 e 22 de Novembro\n⏰ Horário: 10h às 19h\n💻 Local: Zoom (link na área de membros)\n🔑 Acesso: use seu e-mail cadastrado + senha inicial 12345678 (se não alterou)\n\n'
  '📅 Como vai funcionar:\n1️⃣ Credenciamento às 9h — chega cedo pra já ir interagindo!\nDificuldade de acesso? Chama a secretaria no botão abaixo.\n2️⃣ Início pontual às 10h\n3️⃣ Encerramento por volta das 19h (com intervalos)\n\n'
  '💡 Dicas pra aproveitar ao máximo:\n✔️ Ambiente tranquilo, sem distração\n✔️ Água e lanche por perto\n✔️ Se puder, já deixa o almoço encomendado pra não perder nada\n✔️ Mergulha de cabeça, essa imersão foi feita pra virar a chave na sua advocacia!\n\n'
  'Também vamos ter espaço pra dúvidas e networking com outros profissionais ao longo dos 3 dias.\n\nAnsioso pra essa jornada com vocês! Nos vemos amanhã 💪\n\nUm abraço,\nProf. Marcio Carvalho de Sá'),
}

# Ordem dele 19/11 18h30: "mande api com o link do grupo e do obvio para a base de 600 leads, utilidade". Copy minha (passos de acesso).
T['GRUPO_OBVIO'] = ('ht33_imersao_grupo_obvio_u',
  [('Entrar no grupo', 'https://o.holdingtotal.com.br/entre-no-grupo-da-imersao-ap'), ('Fazer o check-in', 'https://o.holdingtotal.com.br/faca-seu-checkin-ap')],
  'O Holding Total começa amanhã, 20/11, às 10h. Para garantir o seu acesso, faça estes dois passos ainda hoje:\n\n'
  '1️⃣ Entre no grupo oficial dos participantes no WhatsApp. É por lá que chegam os horários e os avisos de cada dia.\n\n'
  '2️⃣ Faça o check-in no Óbvio. Sem o check-in, o seu acesso não é liberado:\n'
  '• Toque em "Fazer o check-in"\n• Entre com o e-mail que você usou na compra\n• No primeiro acesso, use a senha 12345678\n• Depois, crie a sua própria senha\n\n'
  'Os dois botões estão logo abaixo.\n\nNos vemos amanhã,\nProf. Marcio')

def norm(t):
    t = re.sub(r'\D', '', str(t or '')).lstrip('0')
    if len(t) in (10, 11): t = '55' + t
    if len(t) == 12 and t.startswith('55') and t[4] in '6789': t = t[:4] + '9' + t[4:]
    return t if (len(t) == 13 and t.startswith('55') and t[4] == '9') else None

def status(nome):
    d = json.load(urllib.request.urlopen(urllib.request.Request(f'{IB}/whatsapp/2/senders/{FROM}/templates', headers=H), timeout=120))
    return next(((t['status'], t['category']) for t in d['templates'] if t['name'] == nome), None)

def base():
    r = json.loads(subprocess.run(['python3', '-I', PONTE, 'ler', LEADS, 'Aptos!A1:D2000'], capture_output=True, text=True).stdout)['r']
    tels = {norm(x[3]) for x in r[1:] if len(x) > 3 and norm(x[3])}
    sair, cur = set(), ''
    while True:
        d = json.load(urllib.request.urlopen(urllib.request.Request('https://n8n.grupoparticipa.app.br/api/v1/data-tables/WBKD4nFRvMeFJ1dC/rows?limit=250' + (f'&cursor={cur}' if cur else ''), headers={'X-N8N-API-KEY': NK}), timeout=60))
        sair |= {norm(x.get('telefone')) for x in d['data']}; cur = d.get('nextCursor')
        if not cur: break
    return tels - sair, {'aptos_com_telefone': len(tels), 'sair': len(tels & sair)}

def enviar(tels, nome, bulk):
    msgs = [{'from': FROM, 'to': t, 'callbackData': bulk, 'content': {'templateName': nome, 'language': 'pt_BR', 'templateData': {'body': {'placeholders': []}}}} for t in tels]
    aceitos, rej = [], {}
    for i in range(0, len(msgs), 100):
        req = urllib.request.Request(IB + '/whatsapp/1/message/template', data=json.dumps({'bulkId': bulk, 'messages': msgs[i:i + 100]}).encode(), method='POST', headers=H)
        try: resp = json.loads(urllib.request.urlopen(req, timeout=120).read())
        except urllib.error.HTTPError as e: print('bloco', i // 100 + 1, 'recusado:', e.code, e.read()[:300], flush=True); continue
        except Exception as e: print('bloco', i // 100 + 1, 'sem resposta (conta como enviado):', e, flush=True); aceitos += [m['to'] for m in msgs[i:i + 100]]; continue
        for m in resp.get('messages', []):
            if m['status']['groupName'] == 'PENDING': aceitos.append(m['to'])
            else: rej[m['status']['name']] = rej.get(m['status']['name'], 0) + 1
        time.sleep(1)
    print(time.strftime('%H:%M:%S'), f'{bulk}: {len(aceitos)} aceitos, rejeitados {rej}', flush=True)
    return aceitos

if __name__ == '__main__':
    peca, modo = sys.argv[1], sys.argv[2]
    nome, botoes, corpo = T[peca]
    if modo == '--criar':
        print('caracteres do corpo:', len(corpo))
        est = {'body': {'text': corpo}, 'buttons': [{'type': 'URL', 'text': b, 'url': u} for b, u in botoes], 'type': 'TEXT'}
        r = urllib.request.Request(f'{IB}/whatsapp/2/senders/{FROM}/templates', data=json.dumps({'name': nome, 'language': 'pt_BR', 'category': 'UTILITY', 'structure': est}).encode(), method='POST', headers=H)
        try:
            with urllib.request.urlopen(r, timeout=60) as x: d = json.loads(x.read()); print(nome, x.status, d.get('status'), d.get('category'))
        except urllib.error.HTTPError as e: print('ERRO', nome, e.code, e.read()[:500])
        sys.exit()
    st = status(nome); print(nome, st, flush=True)
    if modo == '--status': sys.exit()
    if modo == '--contar': print(json.dumps(base()[1])); sys.exit()
    if st != ('APPROVED', 'UTILITY'): print('NÃO ENVIADO: template fora de Utilidade aprovada'); sys.exit(1)
    bulk = 'ht33-imersao-' + peca.lower()
    if modo == '--teste': enviar([TESTE], nome, 'teste-' + bulk); sys.exit()
    pasta = os.path.expanduser(f'~/ht-agenda/{bulk}'); os.makedirs(pasta, exist_ok=True)
    marc = os.path.join(pasta, 'enviados.json'); ja = set(json.load(open(marc))) if os.path.exists(marc) else set()
    tels, cont = base(); fila = sorted(tels - ja - {TESTE}) + ([TESTE] if TESTE not in ja else [])
    print(json.dumps({**cont, 'ja_enviados': len(ja), 'fila': len(fila)}), flush=True)
    ok = enviar(fila, nome, bulk)
    json.dump(sorted(ja | set(ok)), open(marc, 'w'))
    print(json.dumps({'aceitos': len(ok), 'custo_previsto': f'R$ {len(ok) * 0.08:.2f}'}))
