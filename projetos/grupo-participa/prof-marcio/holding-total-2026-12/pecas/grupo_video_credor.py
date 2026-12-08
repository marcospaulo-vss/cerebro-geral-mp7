"""tipo: script · atualizado: 2026-12-08
Envio do grupo-yt-01 (vídeo credor e quotas) nos grupos antigos em que o 3994 é admin (diagnóstico do SendFlow de 08/12):
Segredos 48 de 48 e HT Antigos 11 de 69. Só pelo 3994, modo seguro (custom 40–90 s, pacotes de 10, 2–4 min entre pacotes),
sem marcar todos. Trava de reenvio em ~/.local/share/ht34/grupo_video_credor.jsonl. Uso: python3 -I grupo_video_credor.py --enviar"""
import json, os, sys, time, urllib.request, urllib.error
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from docs_video_credor import GRUPO
K = open(os.path.expanduser('~/.config/sendflow/api_key')).read().strip(); LOG = os.path.expanduser('~/.local/share/ht34/grupo_video_credor.jsonl')
IMG = 'https://i.ytimg.com/vi/X7hRwAwIRls/maxresdefault.jpg'; CONTA = 'x8YpV5WExo5QmCjwsxut'  # 3994
ALVOS = {
 '1TiErT1XooO9vVkQpq1x': ('Segredos', '120363164799527462 120363171297214267 120363150166020114 120363167585104663 120363146757277803 120363162645695110 120363147101757155 120363179776743743 120363162659051842 120363165272139314 120363151841325082 120363146555209591 120363151106922328 120363164890809457 120363163217042875 120363146121606983 120363148672178539 120363151482428607 120363165516639181 120363166059721552 120363144681197744 120363149249975036 120363165075846343 120363160971815750 120363145561903464 120363164491470978 120363162295030459 120363165216956308 120363144647149951 120363183335739365 120363165151677611 120363180930341571 120363163411218638 120363401045858384 120363180856138806 120363162764702808 120363169153952175 120363164941912212 120363163987869316 120363149056497564 120363146381337484 120363146878104500 120363151153787812 120363149119565839 120363162888856102 120363149281457060 120363148437946158 120363162884695132'.split()),
 'JqS4mMQsugNWT7sXmq2e': ('HT Antigos', '120363240251174654 120363253949402067 120363193271992711 120363350447657445 120363217617434661 120363290583647859 120363153958556097 120363171105341162 120363219015050741 120363214710104724 120363201263000820'.split())}
ms = [{'type': 'imageMessage', 'message': {'image': {'url': IMG}, 'caption': GRUPO.replace('o.holdingtotal.com.br/', 'https://o.holdingtotal.com.br/')}}]
OPT = {'shippingSpeed': 'custom', 'customShippingSpeed': {'min': 40, 'max': 90}, 'customChunkSize': 10, 'customChunkIntervalRange': {'min': 2, 'max': 4}}
if __name__ == '__main__' and '--enviar' in sys.argv:
    feitos = {json.loads(l)['release'] for l in open(LOG)} if os.path.exists(LOG) else set()
    for rid, (nome, gids) in ALVOS.items():
        if rid in feitos: print('já enviado:', nome); continue
        body = {'releaseId': rid, 'accountsFrom': 'accounts', 'accounts': [CONTA], 'to': {'type': 'groups', 'ids': gids}, 'data': {'messages': ms}, 'options': OPT}
        r = urllib.request.Request('https://sendflow.pro/sendapi/actions/send-messages', json.dumps(body).encode(), {'Authorization': 'Bearer ' + K, 'Content-Type': 'application/json', 'User-Agent': 'curl/8.7.1', 'Accept': '*/*'})
        try: res = json.loads(urllib.request.urlopen(r, timeout=90).read())
        except urllib.error.HTTPError as e: print('ERRO', nome, e.code, e.read().decode()[:300]); break
        reg = {'release': rid, 'nome': nome, 'grupos': len(gids), 'acao': res.get('id') or res.get('actionId') or res, 'quando': time.strftime('%d/%m %H:%M:%S')}
        open(LOG, 'a').write(json.dumps(reg) + '\n'); print(json.dumps(reg)); time.sleep(30)
