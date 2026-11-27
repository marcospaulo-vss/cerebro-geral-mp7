"""tipo: script · atualizado: 2026-11-27
Doc no padrão (título, link, prévia, vídeo, copy) do template de onboarding pós-compra do HT34 (cria_tpl_onboarding.py). Não envia nada.
Uso: <python com playwright> doc_onboarding.py <capa.jpg> <saida>  -> <saida>/api-onboarding.html (para subir no Drive)"""
import os, sys, html, base64, re
sys.dont_write_bytecode = True
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
import cria_tpl_onboarding as T, docs_copies as C
e = lambda t: html.escape(str(t), quote=False)
def main(capa, O):
    from playwright.sync_api import sync_playwright
    os.makedirs(O, exist_ok=True)
    corpo = C.wpp(T.TEXTO.replace('{{1}}', 'Maria'))
    bal = (f'<div class=ba><div class=av>M</div><div><div class=no>Prof. Marcio · Holding Total</div><div class=su>Conta comercial</div></div></div>'
           f'<div class=ch><div class=di>HOJE</div><div class=ms><div style="position:relative"><img src="file://{capa}"><div style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center">'
           f'<div style="width:56px;height:56px;border-radius:50%;background:rgba(0,0,0,.55);display:flex;align-items:center;justify-content:center;color:#fff;font-size:24px">▶</div></div>'
           f'<div style="position:absolute;left:8px;bottom:6px;color:#fff;font-size:12px;text-shadow:0 1px 2px #000">1:58</div></div><div class=tx>{corpo}</div><div class=ho>agora</div></div>'
           + ''.join(f'<div style="max-width:372px;margin-top:3px;background:#fff;border-radius:8px;text-align:center;color:#027eb5;font-size:14.5px;padding:11px;box-shadow:0 1px .5px rgba(0,0,0,.13)">{"↗" if b["type"] == "URL" else "↩"} {e(b["text"])}</div>' for b in T.BOTOES) + '</div>')
    f = O + '/prev.html'; open(f, 'w').write(f'<!doctype html><meta charset=utf-8><style>{C.CSS}</style><body><div id=t>{bal}</div>')
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path='/Users/admcsm/Library/Caches/ms-playwright/chromium_headless_shell-1248/chrome-headless-shell-mac-arm64/chrome-headless-shell')
        pg = b.new_page(viewport={'width': 640, 'height': 900}, device_scale_factor=2); pg.goto('file://' + f); pg.wait_for_timeout(300)
        h = pg.evaluate("Math.ceil(document.getElementById('t').getBoundingClientRect().height)"); pg.screenshot(path=O + '/prev.jpg', type='jpeg', quality=84, clip={'x': 0, 'y': 0, 'width': 430, 'height': h}, full_page=True); b.close()
    im = 'data:image/jpeg;base64,' + base64.b64encode(open(O + '/prev.jpg', 'rb').read()).decode()
    H = ['<h1>HT34 · API · pós-compra · Onboarding: vídeo e check-in na área de membros</h1>',
         f'<p><b>Link:</b> {T.LOGIN} (direto no botão, sem encurtador)</p>',
         f'<p><b>Quando:</b> na hora da compra aprovada · <b>Para quem:</b> compradores do HT34 · <b>Número:</b> Infobip 7946 · <b>Template:</b> {T.NOME} (Utilidade) · <b>Status:</b> enviado à Meta em 27/11, aguardando aprovação. Nada enviado.</p>',
         '<p><b>Antes de enviar:</b></p><ul><li>Aprovação da Meta (conferir com cria_tpl_onboarding.py --status).</li><li>Teste no 1203 e ordem do Marcos Paulo.</li><li>Resposta do botão "Já fiz o meu acesso" (link do grupo dos compradores): copy e link a receber.</li><li>Já existe o template ht34_on_u1 (aprovado, imagem + Entrar no grupo), usado no fluxo de onboarding do comprador que está desligado.</li></ul>',
         f'<h2>Prévia</h2><p><img src="{im}" width="330" height="{round(h * 330 / 430)}"></p>',
         '<h2>Vídeo</h2><p>VSL OBRIGADO HT34 · voz do Marcio · 1min58. Versão para o WhatsApp (720p, 6,6 MB): https://drive.google.com/file/d/1zNKHz0--foXMASwOqu2qkK3u8JxkLh08/view<br>Original (1080p, 28 MB): https://drive.google.com/file/d/1ikAogrxyBCgCM3pslsC-p0QXVC011Efl/view</p>',
         '<h2>Copy (corpo do template)</h2>' + ''.join(f'<p>{e(x).replace(chr(10), "<br>")}</p>' for x in T.TEXTO.split('\n\n')),
         '<h3>Botões</h3><ul>' + ''.join(f'<li>{e(b["text"])}{" → " + b["url"] if b.get("url") else " (resposta rápida)"}</li>' for b in T.BOTOES) + '</ul>']
    open(O + '/api-onboarding.html', 'w').write('<html><head><meta charset="utf-8"></head><body>' + ''.join(H) + '</body></html>'); print(O + '/api-onboarding.html')
if __name__ == '__main__': main(os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2]))
