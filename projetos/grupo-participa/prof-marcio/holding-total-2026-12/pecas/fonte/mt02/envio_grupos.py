"""tipo: script
atualizado: 2026-12-03
Envio das mensagens 2 e 3 do Meteórico HT34 nos mesmos grupos da mensagem 1 (mensagem 2: ordem do Marcos Paulo, 03/12 ~8h50).
GIF + copy do arquivo palavra por palavra + link do público com sck (links23.py).
Só grupos em que um número nosso é ADMIN (mapa de 27/11 e diagnóstico do 2536 nos CNHF). Uma conta por ação, lento, ações escalonadas.
Log em ~/.local/share/ht34/<mt0N>_envio.jsonl: público já enviado não sai de novo.
Uso: python3 envio_grupos.py <mt0N> <url-do-gif|texto> [--inicio AAAA-MM-DDTHH:MM] [--ver]  (texto = só a copy, sem arte)"""
import json, os, sys, time, urllib.request, datetime as dt
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from links23 import link
M, GIF, VER = sys.argv[1], sys.argv[2], '--ver' in sys.argv
COP = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', M, 'copies.json')))
VELHO = 'https://r.holdingtotal.com.br/chat-grupo-mt01'
def texto(pub): t = COP[pub]['texto']; assert t.count(VELHO) == 1; return t.replace(VELHO, link(M, pub))
K = open(os.path.expanduser('~/.config/sendflow/api_key')).read().strip()
ACC = {'1832': '1ZrbI7gBkvpUXpcJOGN6', '6536': 'EH5lssFywI1uCDVvS30o', '0541': 'KQXPt5wwslHavxEWlJJ7', '2536': 'Lys05PmXwAZ9nFD5f8v2', '1410': 'QShft6eZs4vm5cec64cx', '5975': 'dv3aXpXXjcVZoYyvcRSU', '1223': 'peZRMKfq0y2dnscMCJ9Q', '6247': 'vVoude95IiyDikOvb9fI'}
MAPA = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../mapa-admins-grupos.json')))['campanhas']
CN = {  # diagnóstico do 2536 (check-account-release-compatibility), grupos em que é admin
 'ABZK6WEEczgaCy8gXnsJ': ['120363411521445794', '120363429410798279', '120363410934000432', '120363411947711611', '120363411983076602', '120363409859264775', '120363428860714134'],
 'izSQAE8NGzHHMEO1MLUD': ['120363408375902405', '120363429923617006', '120363411307460784', '120363409841200732', '120363410193156389', '120363415101447132', '120363427552781665', '120363410343903221', '120363428216655136', '120363428649846764', '120363411551483146', '120363429627551661', '120363429076421606', '120363429879641134', '120363409419354542', '120363408984025059', '120363430320119749', '120363429361771573', '120363429977794445', '120363411550178800', '120363412380651847', '120363428704843070', '120363428519665478', '120363430814306877', '120363410891646101', '120363411992483622', '120363428995059104', '120363428353319570', '120363412669233699'],
 'oXbYuz4D6XmhRpor0f6Q': ['120363414197151047', '120363431656641784'],
}
def do_mapa(camp, pref):  # {conta: [gids]} usando a 1ª conta preferida que é admin no grupo
    out = {}
    for g, nums in MAPA[camp]['admin'].items():
        n = next((p for p in pref if p in nums), None)
        if n: out.setdefault(n, []).append(g)
    return MAPA[camp]['releaseId'], out
PLANO = [  # (público, releaseId, {número: [gids]})
 ('Advogados · Curso Nacional', 'izSQAE8NGzHHMEO1MLUD', {'2536': CN['izSQAE8NGzHHMEO1MLUD']}),
 ('Contadores · Curso Nacional', 'ABZK6WEEczgaCy8gXnsJ', {'2536': CN['ABZK6WEEczgaCy8gXnsJ']}),
 ('Outros · Curso Nacional', 'oXbYuz4D6XmhRpor0f6Q', {'2536': CN['oXbYuz4D6XmhRpor0f6Q']}),
 ('Contadores · Black Friday', *do_mapa('BF26 Cont', ['5975', '0541', '1410', '2536'])),
 ('Advogados · Black Friday', *do_mapa('BF26 Adv', ['1410', '0541', '5975', '2536'])),
 ('Outros · Black Friday', *do_mapa('BF26 Outros', ['0541', '1410', '5975', '2536'])),
 ('Holding Total · antigos', *do_mapa('HT Antigos', ['5975', '2536', '1410', '0541'])),
 ('Leads antigos do Marcio e Webnário', *do_mapa('Grupos Antigos Leads', ['1410', '2536'])),
 ('Captação · LPSG e Técnicas', *do_mapa('Tecnicas', ['2536'])),
]
LOG = os.path.expanduser(f'~/.local/share/ht34/{M}_envio.jsonl'); os.makedirs(os.path.dirname(LOG), exist_ok=True)
feitos = {(j['publico'], j['numero']) for j in map(json.loads, open(LOG))} if os.path.exists(LOG) else set()
BR = dt.timezone(dt.timedelta(hours=-3))
ini = dt.datetime.fromisoformat(sys.argv[sys.argv.index('--inicio') + 1]).replace(tzinfo=BR) if '--inicio' in sys.argv else (dt.datetime.now(BR) + dt.timedelta(minutes=2)).replace(microsecond=0); fila = {}; tot = 0
for pub, rel, porconta in PLANO:
    for num, gids in porconta.items():
        quando = fila.get(num, ini); fila[num] = quando + dt.timedelta(seconds=70 * len(gids) + 180); tot += len(gids)  # a conta só começa a próxima depois de terminar a anterior
        print(f'{quando:%H:%M} {num} {pub}: {len(gids)} grupos' + ('  (já enviado, pula)' if (pub, num) in feitos else ''))
        if VER or (pub, num) in feitos: continue
        body = {'releaseId': rel, 'accountsFrom': 'accounts', 'accounts': [ACC[num]], 'to': {'type': 'groups', 'ids': gids}, 'scheduledTo': quando.isoformat(timespec='seconds'),
                'data': {'messages': [{'type': 'extendedTextMessage', 'message': {'text': texto(pub)}}] if GIF == 'texto' else [{'type': 'videoMessage', 'message': {'video': {'url': GIF}, 'gifPlayback': True, 'caption': texto(pub)}}]},
                'options': {'shippingSpeed': 'custom', 'customShippingSpeed': {'min': 40, 'max': 70}}}
        r = json.loads(urllib.request.urlopen(urllib.request.Request('https://sendflow.pro/sendapi/actions/send-messages', json.dumps(body).encode(), {'Authorization': 'Bearer ' + K, 'Content-Type': 'application/json', 'User-Agent': 'curl/8.7.1', 'Accept': '*/*'}), timeout=90).read())
        open(LOG, 'a').write(json.dumps({'publico': pub, 'numero': num, 'grupos': len(gids), 'quando': quando.isoformat(), 'acao': r.get('id')}, ensure_ascii=False) + '\n'); print('   ação', r.get('id')); time.sleep(3)
print('total', tot, 'grupos')
