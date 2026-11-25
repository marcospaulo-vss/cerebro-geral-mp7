"""Visual dos e-mails do Seminário (Dra. Elaine): fundo branco, logo do Seminário e botões laranja em HTML, 6 modelos."""
FT = "font-family:Poppins,Arial,Helvetica,sans-serif;"
LOGO = 'https://gist.githubusercontent.com/marcospaulo-vss/3312c56862fb4a2408f438a48d522eb0/raw/sem_07_logo_email.png'
L, L2, B, GF, DO = '#F2690D', '#FE8A2E', '#B9560A', '#221F22', '#F0CD6A'
GR = f'background-color:{L};background-image:linear-gradient(180deg,{L2} 0%,{L} 100%);'
def a(u, t, st): return f'<a href="{u}" style="display:block;text-decoration:none;{FT}{st}">{t}</a>'
def tb(x, st='', w='100%'): return f'<table role="presentation" width="{w}" cellpadding="0" cellspacing="0" border="0" style="{st}">{x}</table>'
M = 'margin:12px 0 28px;border-collapse:separate;'
# 1 · relevo: botão 3D com base escura
def b1(u, t): return tb(f'<tr><td align="center" bgcolor="{L}" style="{GR}border-radius:14px;border-bottom:7px solid {B};">{a(u, t+" &nbsp;&#10140;", "padding:25px 16px 22px;color:#ffffff;font-size:21px;line-height:1.25;font-weight:800;letter-spacing:.3px;")}</td></tr>', M)
# 2 · pílula com seta em grafite
def b2(u, t): return tb(f'<tr><td align="center" bgcolor="{L}" style="{GR}border-radius:60px 0 0 60px;">{a(u, t, "padding:26px 10px 26px 26px;color:#ffffff;font-size:19px;line-height:1.25;font-weight:800;")}</td><td width="78" align="center" bgcolor="{GF}" style="background:{GF};border-radius:0 60px 60px 0;">{a(u, "&#10140;", f"padding:24px 6px;color:{L2};font-size:26px;line-height:1.2;font-weight:800;")}</td></tr>', M)
# 3 · cartão grafite com a data e o botão dentro
def b3(u, t): return tb(f'<tr><td align="center" bgcolor="{GF}" style="background:{GF};border-radius:18px;border-top:6px solid {L};padding:24px 20px 26px;"><p style="margin:0 0 16px;color:{DO};font-size:13px;letter-spacing:1.5px;font-weight:700;{FT}">7, 8 E 9 DE DEZEMBRO &nbsp;·&nbsp; 19H30</p>'+tb(f'<tr><td align="center" bgcolor="{L}" style="{GR}border-radius:12px;">{a(u, t, "padding:23px 14px;color:#ffffff;font-size:20px;line-height:1.25;font-weight:800;")}</td></tr>')+'</td></tr>', M)
# 4 · moldura dupla
def b4(u, t): return tb(f'<tr><td style="border:3px solid {L};border-radius:20px;padding:7px;">'+tb(f'<tr><td align="center" bgcolor="{L}" style="{GR}border-radius:12px;">{a(u, "&#128073;&nbsp; "+t, "padding:25px 14px;color:#ffffff;font-size:20px;line-height:1.25;font-weight:800;")}</td></tr>')+'</td></tr>', M)
# 5 · ingresso com o dia
def b5(u, t): return tb(f'<tr><td width="92" align="center" bgcolor="{GF}" style="background:{GF};border-radius:14px 0 0 14px;border-right:3px dashed #ffffff;">{a(u, f"""<span style="display:block;color:{L2};font-size:30px;line-height:1;font-weight:800;">07</span><span style="display:block;color:#ffffff;font-size:12px;letter-spacing:2px;font-weight:700;padding-top:4px;">DEZ</span>""", "padding:20px 4px;")}</td><td align="center" bgcolor="{L}" style="{GR}border-radius:0 14px 14px 0;">{a(u, t+" &#10140;", "padding:26px 14px;color:#ffffff;font-size:19px;line-height:1.25;font-weight:800;")}</td></tr>', M)
# 6 · formulário: grafite com faixa laranja
def b6(u, t): return tb(f'<tr><td width="14" bgcolor="{L}" style="background:{L};border-radius:14px 0 0 14px;font-size:1px;">&nbsp;</td><td align="center" bgcolor="{GF}" style="background:{GF};border-radius:0 14px 14px 0;">{a(u, t+" &nbsp;&#10140;", f"padding:26px 14px;color:{L2};font-size:20px;line-height:1.25;font-weight:800;")}</td></tr>', M)
BOT = [b1, b2, b3, b4, b5]
def botao(u, t, k, form=False): return b6(u, t) if form else BOT[k % 5](u, t)
def p(t): return f'<p style="margin:0 0 18px;color:#222222;font-size:17px;line-height:1.65;{FT}">{t}</p>'
GIST='https://gist.githubusercontent.com/marcospaulo-vss/3312c56862fb4a2408f438a48d522eb0/raw/'
def topo(cod, tit):
    # sem código: visual antigo (só o email-17, já testado). Com código: logo oficial e capa da Dra. Elaine (capas_email.py)
    if not cod: return f'<tr><td align="left" style="padding:26px 0 24px;"><img src="{LOGO}" width="150" alt="Seminário de Estruturação Patrimonial" style="display:block;width:150px;height:auto;border:0;"></td></tr>'
    return f'<tr><td align="left" style="padding:24px 0 20px;"><img src="{GIST}sem_07_logo_oficial.png" width="190" alt="Seminário de Estruturação Patrimonial" style="display:block;width:190px;height:auto;border:0;"></td></tr><tr><td style="padding:0 0 26px;"><img src="{GIST}capa_{cod}.jpg" width="560" alt="Dra. Elaine Montenegro · {tit}" style="display:block;width:100%;max-width:560px;height:auto;border:0;border-radius:14px;"></td></tr>'
def pagina(tit, pre, miolo, seminario=True, cod=None):
    sem = f'<p style="margin:0;color:#555555;font-size:14px;line-height:1.6;{FT}"><strong style="color:{B};">Seminário de Estruturação Patrimonial da Família</strong><br>7, 8 e 9 de dezembro, às 19h30 (horário de Brasília), no YouTube</p>' if seminario else ''
    return f'''<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{tit}</title><style>@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;700;800&display=swap');</style></head><body style="margin:0;padding:0;background:#ffffff;"><div style="display:none;max-height:0;overflow:hidden;opacity:0;">{pre}</div>{tb(f"""<tr><td align="center" style="padding:0 18px 28px;">{tb(f"""<tr><td style="height:6px;line-height:6px;font-size:1px;background:{L};border-radius:0 0 6px 6px;" bgcolor="{L}">&nbsp;</td></tr>{topo(cod, tit)}<tr><td>{miolo}{tb(f'<tr><td style="border-left:4px solid {L};padding:2px 0 2px 16px;">'+p('Um beijo no coração. Fique com Deus.<br><strong>Dra. Elaine Montenegro</strong>').replace('0 0 18px','0 0 10px')+sem+'</td></tr>','margin:6px 0 0;')}<p style="margin:30px 0 0;padding-top:16px;border-top:1px solid #e5e5e5;color:#8a8a8a;font-size:12px;line-height:1.6;{FT}">%SENDER-INFO-SINGLELINE%<br>Você recebe este e-mail porque se inscreveu no Seminário. <a href="%UNSUBSCRIBELINK%" style="color:#8a8a8a;">Não quero mais receber</a>.</p></td></tr>""","max-width:560px;width:100%;","560")}</td></tr>""","background:#ffffff;")}</body></html>'''
