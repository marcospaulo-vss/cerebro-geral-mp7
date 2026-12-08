"""tipo: script · atualizado: 2026-12-08
Links do Switchy (o.holdingtotal.com.br) do vídeo "O que acontece se o credor vier atrás das quotas?" (YouTube X7hRwAwIRls),
um por canal, com UTM (tarefa do ClickUp 17tya5154h9). Uso: python3 -I links_video_credor.py"""
import json, os, time, urllib.request, urllib.error
DOM = 'o.holdingtotal.com.br'
YT = 'https://www.youtube.com/watch?v=X7hRwAwIRls&utm_campaign=holding-total-2026-12-video-credor-quotas&utm_source='
LINKS = {  # canal: (slug, destino)
    'api':    ('credor-vier-atras-das-quotas-ap', YT + 'api&utm_medium=whatsapp'),
    'email':  ('credor-vier-atras-das-quotas-e',  YT + 'email&utm_medium=email'),
    'grupos': ('credor-vier-atras-das-quotas-g',  YT + 'grupos&utm_medium=whatsapp'),
}
if __name__ == '__main__':
    K = open(os.path.expanduser('~/.config/switchy/api_key')).read().strip()
    for c, (slug, dest) in LINKS.items():
        b = {'link': {'domain': DOM, 'id': slug, 'url': dest, 'title': f'HT34 vídeo credor e quotas · {c}', 'tags': ['holding-total-2026-12', 'video-youtube', c]}}
        q = urllib.request.Request('https://api.switchy.io/v1/links/create', data=json.dumps(b).encode(), headers={'Api-Authorization': K, 'Content-Type': 'application/json', 'User-Agent': 'ht34-mensageria'}, method='POST')
        try: urllib.request.urlopen(q, timeout=60); print('ok', slug)
        except urllib.error.HTTPError as x: print('já existe ou erro', slug, x.code, x.read()[:120])
        time.sleep(0.4)
    for c, (slug, dest) in LINKS.items():
        r = urllib.request.urlopen(urllib.request.Request(f'https://{DOM}/{slug}', method='HEAD', headers={'User-Agent': 'Mozilla/5.0'}), timeout=30)
        print(c, r.status, r.url[:110])
