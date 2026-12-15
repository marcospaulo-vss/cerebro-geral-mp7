"""Abre o painel com o usuário de teste, no computador (1440) e no celular (390), tira fotos e lista erros da página.
Uso: rodar usuario_teste.py cria antes e apaga depois. Precisa do Playwright (rode com o Python do ambiente que o tem, não com o python3 do sistema) e do Chromium headless (caminho abaixo).
Fotos saem na pasta atual: rode de uma pasta temporária, nunca do repositório."""
import os
from playwright.sync_api import sync_playwright
B='https://ideal-orangered-meerkat-89.hostingersite.com/'  # trocar por https://mensageria.grupoparticipa.app.br/ quando o DNS estiver feito; t=open(os.path.expanduser('~/.local/share/painel/sess')).read().strip()
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/Users/admcsm/Library/Caches/ms-playwright/chromium_headless_shell-1248/chrome-headless-shell-mac-arm64/chrome-headless-shell')
    for nome,w,h in (('d',1440,900),('m',390,844)):
        pg=b.new_page(viewport={'width':w,'height':h}); er=[]; pg.on('pageerror',lambda e:er.append(str(e)[:300])); pg.set_default_timeout(60000)
        pg.goto(B+'#s='+t); pg.wait_for_selector('.pk'); pg.click('[data-pj=sem-07]'); pg.wait_for_function('FX&&GR'); pg.wait_for_timeout(5000)
        box=pg.locator('.lm').first.locator('xpath=ancestor::section[1]'); box.scroll_into_view_if_needed(); box.screenshot(path=f'20-{nome}-acont.png')
        pg.click('[data-fd=email]'); pg.wait_for_timeout(500); pg.locator('.fdg').first.locator('xpath=ancestor::section[1]').screenshot(path=f'20-{nome}-email.png')
        pg.click('[data-fd=""]'); pg.wait_for_timeout(300)
        pg.click('[data-sp=insc]'); pg.wait_for_timeout(500); pg.screenshot(path=f'20-{nome}-pop.png'); pg.keyboard.press('Escape')
        pg.hover('[data-sp=api]'); pg.wait_for_timeout(300); pg.locator('.sa').screenshot(path=f'20-{nome}-hover.png')
        print(nome,'estoura',pg.evaluate('document.documentElement.scrollWidth-innerWidth'),er)
    b.close()
