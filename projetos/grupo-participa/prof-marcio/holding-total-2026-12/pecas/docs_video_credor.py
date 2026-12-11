"""tipo: script · atualizado: 2026-12-08
Docs no Drive (01.4.2 › VÍDEO CREDOR E QUOTAS) das 3 peças do vídeo "O que acontece se o credor vier atrás das quotas?":
título, ficha, prévia (imagem), arte e copy. Uso: python3 -I docs_video_credor.py   (gera os HTML; subir pelo conector do Google Drive, convertendo para Doc)"""
import base64, html as Hh, json, os, subprocess
D = os.path.dirname(os.path.abspath(__file__)); A = os.path.join(D, 'artes'); T = '/private/tmp/claude-501/s/885495764201/scratchpad/docs_yt'
os.makedirs(T, exist_ok=True)
CH = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'; PONTE = '/Users/admcsm/orca/cerebro-geral-mp7/automacao/planilha-local/planilha.py'
PASTA_MENSAGERIA = '1VgiadllU4qmr-6LTCFTOs9HRRoHo56p4'
THUMB = os.path.join(os.path.expanduser('~/Downloads/ht34-video-credor'), 'thumb.jpg')
def b64(p, mime='image/jpeg'): return f'data:{mime};base64,' + base64.b64encode(open(p, 'rb').read()).decode()
def e(t): return Hh.escape(t, quote=False)
def wpp(t): import re; return re.sub(r'\*([^*\n]+)\*', r'<b>\1</b>', e(t)).replace('\n', '<br>')
API = ('Olá, Marcos. Este é um aviso referente ao seu cadastro com o Prof. Marcio: o vídeo "O que acontece se o credor vier atrás das quotas?" está disponível para você no link abaixo.\n\n'
       'Nele, o Prof. Marcio mostra as 4 situações em que a cláusula de impenhorabilidade não protege as quotas doadas.\n\nToque em Assistir ao vídeo para acessar.')
GRUPO = ('*O que acontece se o credor vier atrás das quotas?* 🎥\n👉 o.holdingtotal.com.br/credor-vier-atras-das-quotas-g\n\n'
         'A quota foi doada com cláusula de impenhorabilidade… e, mesmo assim, foi penhorada numa execução fiscal contra o filho.\n\n'
         'Não é erro do juiz: é o artigo 184 do CTN. E essa é só uma das *4 portas* que a cláusula não fecha.\n\n'
         'No vídeo novo do canal, eu mostro cada uma delas, com o artigo de lei, e a diferença entre proteção e blindagem que todo advogado e contador precisa saber explicar ao cliente.\n\n'
         'Assista e me conte nos comentários do vídeo: qual das 4 portas você não conhecia?')
def bolha(txt, botao=None, nome=''):
    b = (f'<div style="border-top:1px solid #e3e3e3;color:#027eb5;text-align:center;padding:9px 0 3px;font-weight:600">↗ {e(botao)}</div>' if botao else '')
    return (f'<html><body style="margin:0;background:#efe7dd;font:15px -apple-system,Helvetica,Arial,sans-serif;width:430px"><div id=t style="padding:16px">'
            + (f'<div style="color:#555;font-size:12px;margin:0 0 6px 4px">{e(nome)}</div>' if nome else '') +
            f'<div style="background:#fff;border-radius:10px;padding:5px;max-width:360px;box-shadow:0 1px 1px rgba(0,0,0,.12)"><img src="{b64(THUMB)}" style="width:100%;border-radius:7px;display:block">'
            f'<div style="padding:8px 6px 4px;color:#111;line-height:1.38">{wpp(txt)}</div><div style="text-align:right;color:#888;font-size:11px;padding:0 6px 4px">12:00</div>{b}</div></div></body></html>')
def tela(nome, h, w=430, hh=1200):
    f = f'{T}/{nome}.html'; open(f, 'w').write(h); png = f'{T}/{nome}.png'
    subprocess.run([CH, '--headless=new', '--hide-scrollbars', f'--window-size={w},{hh}', f'--screenshot={png}', 'file://' + f], capture_output=True)
    subprocess.run(['sips', '--cropToHeightWidth', str(hh), str(w), png], capture_output=True); return png
def ponte(*a): return json.loads(subprocess.run(['python3', PONTE, *a], capture_output=True, text=True).stdout)
FICHA = {'api': ('API · Infobip 7946', 'api-yt-01', 'aba API, linha 14', 'Base do Prof. Marcio (lista a confirmar com o Marcos)', 'holding_total_2026_12_video_credor_u1i (thumb) e _u1 (texto), Utilidade, aprovados 08/12', 'o.holdingtotal.com.br/credor-vier-atras-das-quotas-ap'),
         'email': ('E-mail · ActiveCampaign', 'email-yt-01', 'aba E-MAIL, linha 25', 'Base do Meteórico no AC: 11 listas (bases 01–07, 09–12), 31.659 ativos', 'Teste A/B por lote: 15% A + 15% B; vencedor por abertura em 2 h para os 70% restantes', 'o.holdingtotal.com.br/credor-vier-atras-das-quotas-e'),
         'grupo': ('Grupos antigos · SendFlow', 'grupo-yt-01', 'aba GRUPO, linha 145', 'Grupos antigos do Prof. Marcio (sem grupos da Dra. Elaine); número: 1410 ou 3994 (em diagnóstico)', 'Thumb do vídeo + texto, envio lento', 'o.holdingtotal.com.br/credor-vier-atras-das-quotas-g')}
def doc(k, titulo, prev, copy_html, extra=''):
    canal, cod, onde, pub, fmt, link = FICHA[k]
    H = (f'<h1>HT34 · {e(canal)} · 08/12 · Vídeo "O que acontece se o credor vier atrás das quotas?"</h1>'
         f'<p><b>Código:</b> {cod} · <b>Planilha:</b> {onde} · <b>Status:</b> PROGRAMADO (aguarda ordem do Marcos)</p>'
         f'<p><b>Para quem:</b> {e(pub)}<br><b>Formato:</b> {e(fmt)}<br><b>Link (Switchy, UTM do canal):</b> {link} → https://www.youtube.com/watch?v=X7hRwAwIRls<br>'
         '<b>Fonte da copy:</b> legenda do próprio vídeo (tarefa do Arthur no ClickUp, 08/12). Tom de conteúdo, sem venda, sem a palavra "aula".</p>'
         f'<h2>Prévia</h2><p><img src="{b64(prev, "image/png")}" width="{420 if k == "email" else 330}"></p>'
         f'<h2>Arte</h2><p><img src="{b64(os.path.join(A, "ht34_video_credor_thumb_play.jpg"))}" width="400"></p><p>Thumb do vídeo (YouTube) com botão de play e duração 7:22.</p>'
         f'<h2>Copy</h2>{copy_html}{extra}')
    f = f'{T}/{k}.html'; open(f, 'w').write('<html><head><meta charset="utf-8"></head><body>' + H + '</body></html>')
    return f  # sobe pelo conector do Google Drive (a ponte não tem permissão de Drive)
def paras(t): return ''.join(f'<p>{wpp(x)}</p>' for x in t.split('\n\n'))
if __name__ == '__main__':
    import importlib.util; s = importlib.util.spec_from_file_location('em', os.path.join(D, 'email_video_credor.py')); em = importlib.util.module_from_spec(s); import sys; sys.argv = ['x']; s.loader.exec_module(em)
    pe = tela('prev_email', em.html().replace('%IF !empty($FIRSTNAME)%%FIRSTNAME%%ELSE%Olá%/IF%', 'Marcos'), 640, 1900)
    pa = tela('prev_api', bolha(API, 'Assistir ao vídeo', 'Prof. Marcio · 7946'), 430, 760)
    pg = tela('prev_grupo', bolha(GRUPO, None, 'Grupos antigos do Prof. Marcio'), 430, 900)
    r = {}
    r['api'] = doc('api', '08-12 · API · Vídeo credor e quotas (api-yt-01)', pa, paras(API.replace('Marcos', '{{1}}')) + '<p><b>Botão:</b> Assistir ao vídeo</p>')
    ecopy = (f'<p><b>Assunto A:</b> {e(em.ASSUNTO["A"])}<br><b>Assunto B:</b> {e(em.ASSUNTO["B"])}<br><b>Pré-cabeçalho:</b> {e(em.PRE)}<br><b>Remetente:</b> Prof. Marcio Carvalho de Sá &lt;contato@advmais.com&gt;</p>'
             + paras(em.texto()))
    r['email'] = doc('email', '08-12 · E-MAIL · Vídeo credor e quotas · A/B (email-yt-01)', pe, ecopy)
    r['grupo'] = doc('grupo', '08-12 · GRUPOS ANTIGOS · Vídeo credor e quotas (grupo-yt-01)', pg, paras(GRUPO))
    print(json.dumps(r, ensure_ascii=False))
