"""tipo: script
atualizado: 2026-12-03
Templates de API do Meteórico HT34 · onda 1 · mensagens 1, 2 e 3, um por base (01 a 13, sem a 08), remetente 7946 (Infobip), Utilidade.
Copy do arquivo meteorico-ht34-onda1-api.md (artefato Chat do HT34) palavra por palavra; o botão "Abrir a conversa" leva ao link do Switchy
da base e da mensagem (utm_source=infobip, sck no modelo do Victor Hugo). Imagem no cabeçalho: quadro final do GIF da mensagem.
Só cria e manda para aprovação; não envia nada (ordem do Marcos Paulo, 03/12 ~10h45).
Uso (desta pasta): python3 templates.py <api.md> --extrair | --links | --submeter | --status"""
import importlib.util, json, os, re, sys, time, urllib.request, urllib.error
from urllib.parse import quote
D = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location('l1', os.path.join(D, '..', 'mt01', 'links.py')); L1 = importlib.util.module_from_spec(_s); _s.loader.exec_module(L1)
IB, IK = os.environ['INFOBIP_BASE_URL'], os.environ['INFOBIP_API_KEY']
FROM = open(os.path.expanduser('~/.config/infobip/remetente_7946')).read().strip()
H = {'Authorization': 'App ' + IK, 'Content-Type': 'application/json', 'Accept': 'application/json'}
IMG = {'mt01': 'https://storage.sendflow.pro/temp/sendapi-uploads/Aio89bRO1kRK04YffONkJaYGWe73/feb848ae-1eec-4bf4-b048-386afb7a9284/ht34_mt01_api.jpg',
       'mt02': 'https://storage.sendflow.pro/temp/sendapi-uploads/Aio89bRO1kRK04YffONkJaYGWe73/26effa5c-4df5-42fe-ad75-4e28bb230a9f/ht34_mt02_api.jpg',
       'mt03': 'https://storage.sendflow.pro/temp/sendapi-uploads/Aio89bRO1kRK04YffONkJaYGWe73/9cb1ff74-866c-4dfc-ba6b-148eced04062/ht34_mt03_api.jpg'}
SLUG = {'mt01': 'lista-de-contatos', 'mt02': 'primeira-frase', 'mt03': 'faca-a-conta'}
CJ = os.path.join(D, 'copies.json')
def slug(m, b): return f'{SLUG[m]}-b{b}-ap'
def nome(m, b): return f'holding_total_2026_12_{m}_b{b}_u1'
def req(m, u, b=None):
    r = urllib.request.Request(IB + u, data=json.dumps(b).encode() if b else None, method=m, headers=H)
    try:
        with urllib.request.urlopen(r, timeout=90) as x: return x.status, json.loads(x.read() or b'{}')
    except urllib.error.HTTPError as e: return e.code, e.read().decode()[:600]
if __name__ == '__main__':
    if '--extrair' in sys.argv:
        md, out = open(sys.argv[1]).read(), {}
        for x in re.finditer(r'^### (.+?) · mensagem (\d) de 9 · (.+?)\n(.*?)```\n(.*?)\n```', md, re.S | re.M):
            pub, n, st, meta, txt = x.groups()
            if n not in '123': continue
            b = re.search(r'Base: (\d+)', meta).group(1); corpo = re.sub(r'\n\n\(botão: \S+\)\s*$', '', txt)
            assert '(botão' not in corpo and corpo.count('{{1}}') == 1
            out[f'mt0{n}_b{b}'] = {'msg': f'mt0{n}', 'base': b, 'publico': pub, 'status': st, 'botao': re.search(r'Botão: (.+)', meta).group(1).strip(), 'texto': corpo}
        json.dump(out, open(CJ, 'w'), ensure_ascii=False, indent=1); print(len(out), 'copies')
    C = json.load(open(CJ))
    if '--links' in sys.argv:
        ex = L1.ver([slug(c['msg'], c['base']) for c in C.values()])
        for c in C.values():
            t = f"{c['msg']}-b{c['base']}"; sck = '|'.join(['infobip', 'api', 'holding-total-2026-12', 'chat', t])
            url = f'https://holdingtotal.com.br/chat?utm_source=infobip&utm_medium=api&utm_campaign=holding-total-2026-12&utm_content=chat&utm_term={t}&sck={quote(sck, safe="")}'
            if slug(c['msg'], c['base']) not in ex: L1.post('https://api.switchy.io/v1/links/create', {'link': {'domain': L1.DOM, 'id': slug(c['msg'], c['base']), 'url': url, 'title': f"HT34 · meteórico onda 1 · {c['msg']} · API · base {c['base']} {c['publico']}", 'tags': ['holding-total-2026-12', 'meteorico-' + c['msg'], 'api']}})
        print(len(L1.ver([slug(c['msg'], c['base']) for c in C.values()])), 'links')
    if '--submeter' in sys.argv:
        s, d = req('GET', f'/whatsapp/2/senders/{FROM}/templates'); ja = {t['name'] for t in d.get('templates', [])} if isinstance(d, dict) else set()
        for c in C.values():
            n = nome(c['msg'], c['base'])
            if n in ja: print(n, 'já existe'); continue
            st = {'header': {'format': 'IMAGE', 'example': IMG[c['msg']]}, 'body': {'text': c['texto'], 'examples': ['Maria']},
                  'buttons': [{'type': 'URL', 'text': c['botao'], 'url': f"https://{L1.DOM}/{slug(c['msg'], c['base'])}"}], 'type': 'MEDIA'}
            print(n, req('POST', f'/whatsapp/2/senders/{FROM}/templates', {'name': n, 'language': 'pt_BR', 'category': 'UTILITY', 'structure': st})); time.sleep(2)
    if '--status' in sys.argv:
        s, d = req('GET', f'/whatsapp/2/senders/{FROM}/templates')
        for t in sorted(d.get('templates', []), key=lambda t: t['name']):
            if t['name'].startswith('holding_total_2026_12_mt0'): print(t['name'], t.get('status'), t.get('category'))
