"""tipo: script · atualizado: 2026-12-14
Imagens das 6 mensagens de recuperação e check-in do HT34 (cabeçalho do template). Tom de aviso, sem preço nem data.
Uso: python3 -I gera.py   (gera ../../artes/ht34_rec_*.jpg com o Chrome headless)"""
import os, subprocess
D = os.path.dirname(os.path.abspath(__file__)); A = os.path.join(D, '..', '..', 'artes')
CH = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
# arquivo, rótulo, frase (linha 1, linha 2 em laranja), cor do selo, texto do selo
P = [('carrinho', 'AVISO DA SUA INSCRIÇÃO', 'Seu pagamento', 'está pendente', '#f2b20c', 'INSCRIÇÃO NÃO FINALIZADA'),
     ('aguardando', 'AVISO DO SEU PEDIDO', 'Seu pedido', 'foi gerado', '#f2b20c', 'AGUARDANDO PAGAMENTO'),
     ('pix', 'AVISO DO SEU PEDIDO', 'Seu código Pix', 'venceu', '#e0401c', 'PIX VENCIDO'),
     ('cartao', 'AVISO DO SEU PEDIDO', 'Seu cartão', 'não foi aprovado', '#e0401c', 'PAGAMENTO NÃO APROVADO'),
     ('cancelada', 'AVISO DO SEU PEDIDO', 'Seu pedido', 'foi cancelado', '#e0401c', 'PEDIDO CANCELADO'),
     ('checkin', 'AVISO DA SUA INSCRIÇÃO', 'Falta o seu', 'check-in', '#3bb273', 'INSCRIÇÃO CONFIRMADA'),
     # 14/12: ativação recorrente (pedido do Marcos Paulo): quem comprou e não entrou no grupo dos participantes
     ('grupo', 'AVISO DA SUA INSCRIÇÃO', 'Falta entrar', 'no grupo', '#3bb273', 'INSCRIÇÃO CONFIRMADA'),
     ('tudo', 'AVISO DA SUA INSCRIÇÃO', 'Faltam', '2 passos', '#3bb273', 'CHECK-IN E GRUPO'),
     # 16/12: grupo dos compradores #2 (pedido do Marcos Paulo): chame o seu sócio, com o link da matrícula do sócio
     ('socio', 'SUA INSCRIÇÃO VALE PARA 2', 'Chame o', 'seu sócio', '#3bb273', 'SEM PAGAR NADA A MAIS')]
CSS = """*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1080px;font-family:Montserrat,sans-serif;color:#f4efe6;overflow:hidden;position:relative;
background:radial-gradient(circle at 88% 10%,#8a4a14 0%,#3a2212 30%,#141210 62%,#0d0c0b 100%)}
.ph{position:absolute;right:-40px;bottom:0;width:620px;height:880px;background:url(marcio.png) center top/cover;-webkit-mask-image:linear-gradient(180deg,transparent 0%,#000 26%),linear-gradient(90deg,transparent 0%,#000 30%);-webkit-mask-composite:source-in;mask-composite:intersect}
.ph:after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,#141210 0%,rgba(20,18,16,0) 38%),linear-gradient(0deg,#0d0c0b 0%,rgba(13,12,11,0) 22%)}
.col{position:absolute;left:72px;top:96px;width:600px}
.tag{font-weight:800;font-size:26px;letter-spacing:6px;color:#f2840c}
.t{margin-top:30px;font-weight:900;font-size:84px;line-height:1.02;letter-spacing:-1px}
.t b{color:#f2840c;display:block}
.selo{margin-top:44px;display:inline-flex;align-items:center;gap:16px;padding:16px 26px;border-radius:14px;background:rgba(10,9,8,.7);border:3px solid var(--c);font-weight:800;font-size:28px;letter-spacing:2px;color:#fff}
.selo i{width:22px;height:22px;border-radius:50%;background:var(--c);box-shadow:0 0 18px var(--c)}
.ev{position:absolute;left:72px;bottom:150px;font-weight:900;font-size:44px;line-height:1.05}
.by{position:absolute;left:72px;bottom:100px;font-weight:500;font-size:28px;color:#d9d2c6}.by b{color:#fff;font-weight:800}
.bar{position:absolute;left:72px;bottom:268px;width:120px;height:6px;background:#f2840c;border-radius:3px}"""
SO = [x for x in __import__('sys').argv[1:] if not x.startswith('--')]
SEMFOTO = '--sem-foto' in __import__('sys').argv  # 14/12, pedido do Marcos Paulo: imagens da ativação sem a foto do Prof. Marcio
if SEMFOTO: CSS += """.ph{display:none}.col{left:0;right:0;top:250px;width:auto;text-align:center}.t{font-size:112px}
.ev,.by{left:0;right:0;text-align:center}.bar{left:480px}"""
for nome, tag, l1, l2, cor, selo in P:
    if SO and nome not in SO: continue
    h = f"""<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@500;800;900&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body><div class="ph"></div><div class="col"><div class="tag">{tag}</div><div class="t">{l1}<b>{l2}</b></div>
<div class="selo" style="--c:{cor}"><i></i>{selo}</div></div><div class="bar"></div><div class="ev">IMERSÃO<br>HOLDING TOTAL</div><div class="by">com o <b>Prof. Marcio</b></div></body></html>"""
    f = os.path.join(D, nome + ('_sf' if SEMFOTO else '') + '.html'); open(f, 'w').write(h); png = os.path.join(D, nome + '.png')
    subprocess.run([CH, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--window-size=1080,1080', '--virtual-time-budget=4000',
                    '--screenshot=' + png, 'file://' + f], capture_output=True)
    subprocess.run(['sips', '-s', 'format', 'jpeg', '-s', 'formatOptions', '88', png, '--out', os.path.join(A, f'ht34_{"ativ" if SEMFOTO else "rec"}_{nome}.jpg')], capture_output=True)
    os.remove(png); print(nome, os.path.getsize(os.path.join(A, f'ht34_{"ativ" if SEMFOTO else "rec"}_{nome}.jpg')))
