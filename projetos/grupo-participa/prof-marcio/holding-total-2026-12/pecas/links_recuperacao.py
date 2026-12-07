"""tipo: script · atualizado: 2026-12-07
Links do Switchy (o.holdingtotal.com.br) do botão das mensagens de recuperação e check-in do HT34, para medir clique.
Um link por mensagem; destino com o sck da peça. Uso: python3 -I links_recuperacao.py (cria os que faltam)"""
import json, os, time, urllib.request, urllib.error
DOM = 'o.holdingtotal.com.br'
CHECKOUT = 'https://pay.hotmart.com/G56454430C?checkoutMode=10&off=jqigl9li&sck='
UTM = '&utm_source=infobip&utm_medium=api&utm_campaign=ht34-recuperacao&utm_content='
# evento: (código, slug, destino)
LINKS = {
    'carrinho':   ('api-rec-01', 'ht34-finalizar-pagamento-ap', CHECKOUT + 'api-rec-01' + UTM + 'api-rec-01'),
    'aguardando': ('api-rec-02', 'ht34-pagar-pedido-ap',        CHECKOUT + 'api-rec-02' + UTM + 'api-rec-02'),
    'pix':        ('api-rec-03', 'ht34-novo-codigo-pix-ap',     CHECKOUT + 'api-rec-03' + UTM + 'api-rec-03'),
    'cartao':     ('api-rec-04', 'ht34-pagar-outro-cartao-ap',  CHECKOUT + 'api-rec-04' + UTM + 'api-rec-04'),
    'cancelada':  ('api-rec-05', 'ht34-novo-pedido-ap',         CHECKOUT + 'api-rec-05' + UTM + 'api-rec-05'),
    'checkin':    ('api-pos-01', 'ht34-fazer-check-in-ap',      'https://holdingtotal.obv.io/login'),
}
if __name__ == '__main__':
    K = open(os.path.expanduser('~/.config/switchy/api_key')).read().strip()
    for e, (cod, slug, dest) in LINKS.items():
        b = {'link': {'domain': DOM, 'id': slug, 'url': dest, 'title': f'HT34 recuperação · {cod} · {e}', 'tags': ['holding-total-2026-12', 'recuperacao', 'api']}}
        q = urllib.request.Request('https://api.switchy.io/v1/links/create', data=json.dumps(b).encode(), headers={'Api-Authorization': K, 'Content-Type': 'application/json', 'User-Agent': 'ht34-mensageria'}, method='POST')
        try: urllib.request.urlopen(q, timeout=60); print('ok', slug)
        except urllib.error.HTTPError as x: print('já existe ou erro', slug, x.code, x.read()[:120])
        time.sleep(0.4)
    for e, (cod, slug, dest) in LINKS.items():
        r = urllib.request.urlopen(urllib.request.Request(f'https://{DOM}/{slug}', method='HEAD', headers={'User-Agent': 'Mozilla/5.0'}), timeout=30)
        print(e, r.status, r.url[:90])
