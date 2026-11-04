# Gera os e-mails da remarcação (live de 27/10 passa para qua 28/10, 19h30), no layout do e5.html original.
# Texto aprovado pelo Marcos Paulo em 27/10 (v2, sem "o conteúdo é o mesmo"). uso: python3 gera_email_rm.py
import os, re, sys
D = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(D, "../../copy/email/html")
BASE = open(os.path.join(OUT, "e5.html.v1")).read() if os.path.exists(os.path.join(OUT, "e5.html.v1")) else open(os.path.join(OUT, "e5.html")).read()
PAG = "https://o.guardioesdolegado.com.br/atm1-3x3-email"
SALA = sys.argv[1] if len(sys.argv) > 1 else "[LINK DA SALA]"
P = '<p style="margin:0 0 18px 0;color:#2B2629;font-size:17px;line-height:1.7;font-family:\'DM Sans\',Arial,Helvetica,sans-serif;">{}</p>'
LI = '<li style="margin:0 0 8px 0;color:#2B2629;font-size:17px;line-height:1.6;font-family:\'DM Sans\',Arial,Helvetica,sans-serif;">{}</li>'
def corpo(blocos):
    h = []
    for b in blocos:
        if isinstance(b, list): h.append('<ul style="margin:0 0 18px 0;padding-left:22px;">' + "".join(LI.format(i) for i in b) + "</ul>")
        else: h.append(P.format(b))
    return "\n".join(h)
GRUPO = "https://sndflw.com/i/sematmout2"
EM = {
 "erm1": dict(pre="Quarta-feira, 28/10, às 19h30, pelo Zoom.", tag="NOVA DATA", h1="A reunião de hoje passou para amanhã, às 19h30", link=PAG, botao="QUERO PARTICIPAR AMANHÃ",
  antes=["%FIRSTNAME%, uma mudança importante.",
   "A Reunião com os Guardiões do Legado não acontece hoje. Precisei mudar a data: ela passa para <b>amanhã, quarta-feira, 28/10, às 19h30 (horário de Brasília)</b>, pelo Zoom.",
   "Em uma hora, eu vou mostrar por que testamento, doação e seguro de vida não evitam o inventário, quanto esse processo pode custar para a sua família e o que as famílias organizadas fazem ainda em vida para que os filhos não briguem pelo patrimônio.",
   "Se você ainda não fez a sua inscrição, use esse dia a mais para garantir o seu lugar. O link da sala chega só para quem se inscreve."],
  depois=["Até amanhã!"]),
 "erm1i": dict(pre="Quarta-feira, 28/10, às 19h30. O link da sala chega no grupo.", tag="NOVA DATA · INSCRITOS", h1="Tudo certo com a sua inscrição. Só a data mudou.", link=GRUPO, botao="ENTRAR NO GRUPO DOS INSCRITOS",
  antes=["%FIRSTNAME%, a Reunião com os Guardiões do Legado não acontece hoje. Ela passa para <b>amanhã, quarta-feira, 28/10, às 19h30 (horário de Brasília)</b>, pelo Zoom. Mas fique tranquilo, a sua vaga continua garantida e você não precisa fazer nada de novo.",
   "Aproveite esse dia a mais para anotar os bens da sua família (imóveis, empresa, aplicações) e em nome de quem está cada um. Amanhã eu faço uma conta com você e esses números vão fazer diferença.",
   "O link da sala chega no grupo pouco antes de começar. Se você ainda não está nele, entre agora:"],
  depois=["Até amanhã!"]),
}
def gera(n, e):
    h = BASE
    h = re.sub(r'(<div style="display:none;[^>]*>).*?(</div>)', lambda m: m.group(1) + e["pre"] + m.group(2), h, count=1, flags=re.S)
    h = re.sub(r"<title>.*?</title>", f"<title>{e['tag']}</title>", h)
    ini = h.index('<p style="margin:0 0 6px 0;color:#F07A1A'); fim = h.index('<p style="margin:0 0 4px 0;')
    btn = re.search(r'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="margin:8px 0 26px 0;">.*?</table>', h, re.S).group(0)
    btn = btn.replace("https://o.guardioesdolegado.com.br/atm1-3x3-email", e["link"]).replace("QUERO PARTICIPAR DA REUNIÃO", e["botao"])
    meio = (f'<p style="margin:0 0 6px 0;color:#F07A1A;font-size:13px;font-weight:700;letter-spacing:3px;font-family:\'DM Sans\',Arial,Helvetica,sans-serif;">{e["tag"]}</p>\n'
            f'<h1 style="margin:0 0 24px 0;color:#221F22;font-size:30px;line-height:1.25;font-weight:700;font-family:Georgia,\'Times New Roman\',serif;">{e["h1"]}</h1>\n'
            + corpo(e["antes"]) + "\n\n" + btn + "\n\n" + corpo(e["depois"]) + "\n\n")
    h = h[:ini] + meio + h[fim:]
    open(os.path.join(OUT, f"{n}.html"), "w").write(h)
for n, e in EM.items(): gera(n, e)
print("ok", list(EM))
