# Gera os e-mails do dia da live (27/10) com a copy v2 (dor + motivo), no layout do e5.html original.
# uso: python3 gera_email_v2.py [link da sala]   (sem o link, os e-mails de inscritos saem com [LINK DA SALA])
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
EM = {
 "e5": dict(pre="Hoje, às 19h30, pelo Zoom: o que as famílias organizadas fazem ainda em vida.", tag="É HOJE", h1="Se você faltasse amanhã, seus filhos saberiam o que fazer?", link=PAG, botao="QUERO PARTICIPAR DA REUNIÃO",
  antes=["%FIRSTNAME%, é a pergunta que eu faço para toda família que chega ao meu escritório.",
   "Onde está cada imóvel, cada conta, cada documento. Quanto custaria o inventário. Quem pagaria. Quanto tempo levaria.",
   "Quase ninguém sabe responder. E é desse silêncio que nasce o que mais assusta quem construiu tudo com trabalho. Não é o imposto. <b>É ver os filhos brigando por aquilo que era para uni-los.</b>",
   "O inventário consome de 20% a 40% do patrimônio. Muitas vezes a família precisa vender um bem às pressas, abaixo do valor, porque imóvel não paga imposto: quem paga é dinheiro. E o relógio está correndo: com a reforma tributária, o ITCMD tende a subir de 8% para até 21%.",
   "<b>Hoje, às 19h30 (horário de Brasília), pelo Zoom</b>, eu abro a Reunião com os Guardiões do Legado. Em uma hora, sem juridiquês, eu vou te mostrar:",
   ["por que testamento, doação e seguro de vida não evitam o inventário;", "o que as famílias organizadas fazem ainda em vida, sem perder o controle do que construíram;", "por que isso não é coisa de rico: quem tem um ou dois imóveis já precisa dessa conversa."]],
  depois=["É gratuita, ao vivo, e o link da sala chega só para quem se inscreve."]),
 "e6": dict(pre="Hoje, das 19h30 às 20h30, uma hora pela sua família.", tag="HOJE, 19H30", h1="O problema já existe. A pergunta é quem vai descobrir.", link=PAG, botao="QUERO PARTICIPAR DA REUNIÃO",
  antes=["%FIRSTNAME%, as famílias que mais sofrem no inventário não são as que ignoram o assunto. São as que sabem que precisam resolver e deixam para depois.",
   "\"Ano que vem, quando eu aposentar.\" \"Meus filhos se dão bem, não vai ter briga.\" \"Meu contador já cuida disso.\"",
   "A família do Rafael pensava assim. Ele herdou um apartamento quitado na Barra e perdeu quase metade do que os pais construíram. O conflito não nasce da relação entre os irmãos. <b>Nasce do processo.</b>",
   "O problema não aparece quando você decide olhar. Ele já existe. A única diferença é se você descobre com tempo ou se os seus filhos descobrem sem você.",
   "Hoje, às 19h30, eu te mostro o caminho que as famílias organizadas seguem para resolver isso em vida, continuando no comando de tudo o que construíram."],
  depois=["Uma hora da sua noite, das 19h30 às 20h30 (horário de Brasília), pelo Zoom."]),
 "e7n": dict(pre="Ainda dá tempo de se inscrever e receber o link.", tag="FALTA 1 HORA", h1="Em 1 hora eu abro a sala", link=PAG, botao="QUERO PARTICIPAR DA REUNIÃO",
  antes=["%FIRSTNAME%, às 19h30 (horário de Brasília) eu abro a Reunião com os Guardiões do Legado.",
   "Se existe um assunto que você vem adiando, organizar o patrimônio para que a sua família não passe por um inventário caro, demorado e cheio de conflito, hoje é a noite de colocar isso no lugar.",
   "Em uma hora eu te mostro por que testamento, doação e seguro não resolvem, e o que as famílias organizadas fazem ainda em vida."],
  depois=["Quem se inscrever agora ainda recebe o link da sala."]),
 "e5i": dict(pre="Hoje, 19h30: o link da sala está aqui. Separe papel e caneta.", tag="É HOJE · INSCRITOS", h1="Hoje você descobre quanto o inventário custaria para a sua família", link=SALA, botao="ENTRAR NA SALA ÀS 19H30",
  antes=["%FIRSTNAME%, a sua vaga está garantida. Hoje, às 19h30 (horário de Brasília), eu te espero na sala.",
   "Vou fazer com você a conta que quase ninguém faz: quanto o inventário levaria do que você construiu, quanto tempo a sua família ficaria sem poder mexer em nada e quem teria que pagar essa conta.",
   "Depois eu te mostro o que as famílias organizadas fazem ainda em vida para que os filhos sigam do ponto onde você parou, e não do zero.",
   "<b>Esteja ao vivo.</b> Eu vou responder às perguntas na hora, e o que acontece na sala fica na sala.",
   "Separe papel e caneta. Se puder, chame quem decide com você."],
  depois=["Guarde este e-mail: o botão acima é o seu acesso."]),
 "e7i": dict(pre="Em 1 hora eu abro a sala. Seu acesso está aqui.", tag="FALTA 1 HORA · INSCRITOS", h1="Em 1 hora eu abro a sala para você", link=SALA, botao="ENTRAR NA SALA",
  antes=["%FIRSTNAME%, às 19h30 (horário de Brasília) eu abro a Reunião com os Guardiões do Legado.",
   "Chegue alguns minutos antes, com papel e caneta. Logo no começo eu mostro o caso do Rafael e por que ele perdeu quase metade da herança, e depois o que você pode fazer ainda em vida para que isso não aconteça com a sua família.",
   "Se puder, assista com quem decide com você."],
  depois=["O botão acima é o seu acesso. Até daqui a pouco."]),
 "e8": dict(pre="Já começou. Ainda dá tempo de entrar.", tag="AO VIVO AGORA", h1="Comecei. Entre agora.", link=SALA, botao="ENTRAR NA SALA AGORA",
  antes=["%FIRSTNAME%, a Reunião com os Guardiões do Legado acabou de começar.",
   "Agora mesmo eu estou mostrando por que famílias unidas acabam brigando no inventário e o que fazer ainda em vida para os seus filhos continuarem se falando.",
   "O que eu vou mostrar hoje é só para quem está na sala."],
  depois=["Entre agora, eu estou te esperando."]),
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
    open(os.path.join(OUT, f"{n}_v2.html"), "w").write(h)
for n, e in EM.items(): gera(n, e)
print("ok", list(EM))
