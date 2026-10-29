"""Régua da live de qui 29/10/2026, 19h30 (pedido do Marcos Paulo, 29/10 11h50): API e grupo, tudo PENDENTE de aprovação.
Primeira comunicação = vídeo da Dra. Elaine (o número de ontem: 11,3% contra 9,21%), na API e nos grupos.
API: vídeo agora, falta 1 hora e ao vivo, cada um para inscritos (botão grupo) e não inscritos (botão página).
Nunca citar replay para a base. Gera copy/<canal>/8-live-29-10/*.md e ORG_DIR/indice.json (para sobe_drive.py) e linhas.json (planilha).
Uso: ORG_DIR=<pasta> python3 gera_regua_29.py"""
import json, os
C = "/Users/admcsm/orca/cerebro-geral-mp7/projetos/grupo-participa/elaine/atm-27-2026-10/copy"
ORG = os.environ["ORG_DIR"]
G = "https://gist.githubusercontent.com/marcospaulo-vss/f22793ba25f3bd9b0c353f39130e44ac/raw/"
DL = "https://o.guardioesdolegado.com.br/"
GRUPO, PAGINA, PAG_GRUPO = "https://sndflw.com/i/sematmout2", "https://o.guardioesdolegado.com.br/atm1-3x3-api-infobip", "https://o.guardioesdolegado.com.br/atm1-grupo"
INSC, NAO = "🟢 Inscritos (lista 640) menos quem saiu (~460)", "🟠 L2+L3 sem inscritos e sem quem saiu (~2.900)"
GI, GA = "🟢 Grupo dos inscritos (#1 e #2)", "🟠 Grupos antigos (Seminário)"
OI = "Olá! Aqui é a Dra. Elaine Montenegro.\n\n"
VID = "No vídeo acima eu explico o número que saiu ontem e o que ele muda no seu patrimônio a partir de janeiro."
T = {  # texto exato dos templates (Infobip, remetente 1864)
 "v29i_u1": OI + "Aviso para inscritos: hoje, quinta-feira, 29/10, às 19h30 (horário de Brasília), acontece a Reunião com os Guardiões do Legado, pelo Zoom. " + VID + "\n\nO link da sala é enviado no grupo dos inscritos.",
 "v29_u1": OI + "Aviso: hoje, quinta-feira, 29/10, às 19h30 (horário de Brasília), acontece a minha Reunião com os Guardiões do Legado, pelo Zoom. " + VID + "\n\nConfira mais informações abaixo.",
 "t29_u2": OI + "Atualização de agenda: hoje, quinta-feira, 29/10, às 19h30 (horário de Brasília), acontece a minha Reunião com os Guardiões do Legado, pelo Zoom. Pauta: o caso do Rafael e o que as famílias organizadas fazem ainda em vida.\n\nConfira mais informações abaixo.",
 "v29i_u2": OI + "Aviso para inscritos: a Reunião com os Guardiões do Legado é hoje, quinta-feira, 29/10, às 19h30 (horário de Brasília), pelo Zoom. O link da sala é enviado no grupo dos inscritos.\n\nConfira mais informações abaixo.",
 "f129_u1": OI + "Aviso: a minha Reunião com os Guardiões do Legado começa em 1 hora, hoje, quinta-feira, 29/10, às 19h30 (horário de Brasília), pelo Zoom.\n\nConfira mais informações abaixo.",
 "f1i29_u1": OI + "Aviso para inscritos: a Reunião com os Guardiões do Legado começa em 1 hora, hoje, às 19h30 (horário de Brasília).\n\nSepare papel e caneta e, se puder, chame quem decide com você. O acesso à sala está no botão abaixo.",
 "f20i29_u1": OI + "Aviso para inscritos: a Reunião com os Guardiões do Legado começa em 20 minutos, às 19h30 (horário de Brasília), pelo Zoom. O acesso à sala está no botão abaixo.",
 "l1i29_u1": OI + "Aviso para inscritos: a Reunião com os Guardiões do Legado está acontecendo agora, pelo Zoom. O acesso à sala está no botão abaixo.\n\nConfira mais informações abaixo.",
 "f129_u2": OI + "Aviso: a minha Reunião com os Guardiões do Legado começa em 1 hora, hoje, quinta-feira, 29/10, às 19h30 (horário de Brasília), pelo Zoom.\n\nConfira mais informações abaixo.",
 "l129_u1": OI + "Atualização de agenda: hoje, quinta-feira, 29/10, às 19h30 (horário de Brasília), acontece a minha Reunião com os Guardiões do Legado, pelo Zoom. Pauta: o caso do Rafael e o que as famílias organizadas fazem ainda em vida.\n\nConfira mais informações abaixo.",
 "l129_u2": OI + "Atualização de agenda: hoje, quinta-feira, 29/10, às 19h30 (horário de Brasília), acontece a minha Reunião com os Guardiões do Legado, pelo Zoom. Pauta: a alíquota de 11,3% aprovada para o novo imposto federal sobre consumo e o que ela muda no seu patrimônio.\n\nConfira mais informações abaixo.",
 "v29_u2": OI + "Aviso: a minha Reunião com os Guardiões do Legado é hoje, quinta-feira, 29/10, às 19h30 (horário de Brasília), pelo Zoom.\n\nConfira mais informações abaixo.",
 "f1i28_u1": OI + "Aviso para inscritos: a Reunião com os Guardiões do Legado começa em 1 hora, hoje, às 19h30 (horário de Brasília).\n\nSepare papel e caneta e, se puder, chame quem decide com você. O acesso à sala está no botão abaixo.",
 "l1i28_u1": OI + "Aviso para inscritos: a Reunião com os Guardiões do Legado está acontecendo agora, pelo Zoom. O acesso à sala está no botão abaixo.\n\nConfira mais informações abaixo.",
}
ST = {"l129_u2": "UTILITY · PENDING (enviado 17h25, pauta = 11,3%, sem o Rafael; reserva l129_u3; se nenhum for Utilidade, não sai)", "f1i29_u1": "UTILITY · PENDING (enviado 29/10 16h55, botão com link do Switchy por peça; se não aprovar a tempo, sai o template aprovado de link fixo)", "f20i29_u1": "UTILITY · PENDING (enviado 29/10 16h55, botão com link do Switchy por peça; se não aprovar a tempo, sai o template aprovado de link fixo)", "l1i29_u1": "UTILITY · PENDING (enviado 29/10 16h55, botão com link do Switchy por peça; se não aprovar a tempo, sai o template aprovado de link fixo)", "f129_u2": "UTILITY · PENDING (enviado 29/10 16h55, botão com link do Switchy por peça; se não aprovar a tempo, sai o template aprovado de link fixo)", "l129_u1": "UTILITY · PENDING (enviado 29/10 16h55, botão com link do Switchy por peça; se não aprovar a tempo, sai o template aprovado de link fixo)", "f129_u1": "UTILITY · PENDING (enviado 29/10 16h40; se não aprovar como Utilidade, sai o t29_u2)", "v29i_u2": "UTILITY · APPROVED 13h10 (o v29i_u1 virou MARKETING)", "v29i_u1": "UTILITY · PENDING (enviado 29/10 ~12h)", "v29_u1": "UTILITY · PENDING (enviado 29/10 ~12h)", "t29_u2": "UTILITY · PENDING (enviado 29/10 ~12h20; o t29_u1 virou MARKETING)", "v29_u2": "UTILITY · PENDING (enviado 29/10 ~12h20; o v29_u1 ia para MARKETING)",
      "f1i28_u1": "UTILITY · APPROVED (o mesmo de 28/10, sem data no texto)", "l1i28_u1": "UTILITY · APPROVED (o mesmo de 28/10, sem data no texto)"}
API = [  # código, hora, título, público, template, link, cabeçalho, custo estimado
 ("V29-I", "12:30", "Vídeo do número de ontem (inscritos)", INSC, "v29i_u2", GRUPO, "vídeo", 35),
 ("V29", "12:30", "Vídeo do número de ontem (não inscritos)", NAO, "v29_u2", PAGINA, "vídeo", 218),
 ("F1-I", "18:30", "Falta 1 hora (inscritos)", INSC, "f1i29_u1", DL + "api-2910-f1ig", "sem_atm_27_gi20_manchete_c.jpg", 35),
 ("F1", "18:30", "Falta 1 hora (não inscritos)", NAO, "f129_u2", DL + "api-2910-f1", "sem_atm_27_gi20_manchete_c.jpg", 218),
 ("F20-I", "19:10", "Faltam 20 minutos (inscritos)", INSC, "f20i29_u1", DL + "api-2910-f20i", "sem_atm_27_gi20_manchete_c.jpg", 32),
 ("L1-I", "19:30", "Já começou (inscritos)", INSC, "l1i29_u1", DL + "api-2910-l1i", "sem_atm_27_l1i_29.jpg", 35),
 ("L1", "19:30", "Ao vivo agora (não inscritos)", NAO, "l129_u2", DL + "api-2910-l1", "sem_atm_27_l1_29.jpg", 218),
]
VIDEO_GI = """Guardiões, gravei este vídeo para vocês agora há pouco. 🎥

Ontem, enquanto eu preparava tudo para o nosso encontro, saiu um número que muda o planejamento de muita família: o novo imposto sobre consumo veio em *11,3%* na parte federal. Durante todos esses meses, o número que as pessoas usaram para se planejar foi *9,21%*.

Isso deixa a vida de toda família mais cara e pesa ainda mais para quem tem empresa, imóveis alugados ou patrimônio a proteger.

*Hoje, às 19h30 (horário de Brasília)*, pelo Zoom, eu mostro de forma simples o que muda no seu patrimônio a partir de janeiro e o que ainda dá tempo de fazer nos próximos meses.

O link da sala chega aqui no grupo, pouco antes de começar. Reserve esse horário. 🧡"""
VIDEO_GA = """Guardiões, gravei este vídeo agora há pouco. 🎥

Ontem saiu um número que muda o planejamento de muita família: o novo imposto sobre consumo veio em *11,3%* na parte federal, e não nos 9,21% que todo mundo usou para se planejar.

Se você tem empresa, imóveis alugados ou patrimônio a proteger, isso pesa ainda mais.

*Hoje, às 19h30 (horário de Brasília)*, pelo Zoom, eu mostro o que muda no seu patrimônio a partir de janeiro e o que ainda dá tempo de fazer.

É gratuita e o link da sala chega só para quem se inscreve:
👉 https://o.guardioesdolegado.com.br/pag-2910-ga14

*Dra. Elaine Montenegro*"""
GRP = [  # código, hora, título, público, formato, arte, link, sobre, copy, observação
 ("AÇÃO", "12:00", "Ações · nome ⏰ É HOJE, foto e descrição", GI, "Ação (nome, foto e descrição)", "sem_atm_27_capa_hoje_29.jpg", "", "Grupo pronto para hoje, 29/10",
  "NOME DO GRUPO: ⏰ É HOJE 19H30 · Guardiões do Legado\nFOTO: sem_atm_27_capa_hoje_29.jpg (É HOJE · 19H30 · 29/10)\nDESCRIÇÃO:\nAqui é a Dra. Elaine Montenegro. Este é o grupo oficial da minha Reunião com os Guardiões do Legado.\n📅 É HOJE: quinta-feira, 29/10, às 19h30 (horário de Brasília), pelo Zoom.\nEu envio o link da sala somente aqui, pouco antes de começar. Ative as notificações deste grupo para não perder.\nSó eu e a minha equipe enviamos mensagens. Nunca pedimos senha, código, pagamento ou dados no privado.",
  "Antes do vídeo. Conferir o fechamento do grupo agendado para 13h59"),
 ("GI19", "12:00", "Vídeo do número de ontem", GI, "Vídeo + legenda", "", "", "11,3% e não 9,21%: o que muda a partir de janeiro", VIDEO_GI, "Vídeo editado a receber do Marcos Paulo"),
 ("GA14", "12:05", "Vídeo do número de ontem", GA, "Vídeo + legenda", "", "https://o.guardioesdolegado.com.br/pag-2910-ga14", "11,3% e não 9,21%: convite para hoje", VIDEO_GA, "Vídeo editado a receber do Marcos Paulo · conta Disparo 3 (9725)"),
 ("GI20", "15:00", "Por que esse número importa", GI, "Imagem + texto", "sem_atm_27_gi20_manchete_c.jpg", "", "Manchete: TCU aprova 11,3% (modelo C)",
  "Guardiões, deixa eu explicar por que o número de ontem importa tanto. 👇\n\nDurante meses, quem fez as contas do próprio patrimônio usou *9,21%*. Saiu *11,3%*. Parece pouco, mas ele entra no preço de tudo o que a sua família consome e pesa ainda mais em quem tem empresa ou imóveis alugados.\n\nE quem deixa para organizar depois de janeiro já começa pagando a conta nova.\n\nHoje, às 19h30, eu mostro o que muda e o que ainda dá tempo de fazer *nesses próximos meses*. Separe uma hora para você e para a sua família.\n\nO link da sala chega aqui, pouco antes de começar.", ""),
 ("GA15", "15:00", "O que muda em janeiro", GA, "Imagem + texto", "sem_atm_27_gi20_manchete_c.jpg", "https://o.guardioesdolegado.com.br/pag-2910-ga15", "Manchete: TCU aprova 11,3% (modelo C)",
  "Guardiões, o imposto novo sobre consumo saiu maior do que todo mundo esperava: *11,3%* na parte federal, e não 9,21%.\n\nParece pouco, mas ele entra no preço de tudo o que a sua família consome e pesa ainda mais em quem tem empresa ou imóveis alugados.\n\nE quem deixa para organizar depois de janeiro já começa pagando a conta nova.\n\nHoje, às 19h30, eu mostro de forma simples o que muda e o que ainda dá tempo de fazer. Garanta o seu lugar:\n👉 https://o.guardioesdolegado.com.br/pag-2910-ga15", "Copy adaptada pela equipe no doc da planilha · arte manchete modelo C · todas as campanhas antigas da Dra. Elaine"),
 ("GA16", "18:30", "Falta 1 hora", GA, "Imagem + texto", "sem_atm_27_ga16v2_29.jpg", "https://o.guardioesdolegado.com.br/pag-2910-ga16", "O número de ontem (sem o Rafael)",
  "Falta 1 hora. ⏰\n\nOntem saiu o número do novo imposto sobre consumo: *11,3%* na parte federal, e não os 9,21% que todo mundo usou para se planejar. A partir de janeiro, essa conta muda, e pesa ainda mais em quem tem empresa, imóveis alugados ou patrimônio a proteger.\n\nÀs 19h30 eu mostro, de forma simples, o que muda e o que ainda dá tempo de fazer nesses próximos meses. Quem se inscrever agora ainda recebe o link da sala:\n👉 https://o.guardioesdolegado.com.br/pag-2910-ga16", "v2 a pedido do Marcos Paulo (17h20): sem o Rafael, com o tema do vídeo · aguarda aprovação"),
 ("GI21", "18:30", "Falta 1 hora + nome ⏰ FALTA 1 HORA", GI, "Imagem + texto + ação", "sem_atm_27_f1iv3_29.jpg", "", "Papel e caneta, chame quem decide",
  "Falta 1 hora! ⏰\n\nTrês coisas para você aproveitar cada minuto de hoje:\n\n1️⃣ *Separe papel e caneta.* Eu vou fazer uma conta com você.\n2️⃣ *Se puder, chame quem decide com você:* marido, esposa, filhos. A decisão do patrimônio é uma decisão da família.\n3️⃣ *Deixe o Zoom atualizado* no celular ou no computador.\n\nO link da sala chega aqui pouco antes de começar. Começo pontualmente às 19h30.\n\nNOME DO GRUPO: ⏰ FALTA 1 HORA · Guardiões do Legado", "Copy aprovada pela Ana (GI5), só a arte com 29/10"),
 ("GI22", "19:00", "Faltam 30 minutos", GI, "Imagem + texto", "sem_atm_27_gi6v3_29.jpg", "", "Começo pelo número de ontem",
  "Faltam 30 minutos, guardiões. ⏳\n\nJá estou me preparando aqui. Hoje eu começo pelo número que saiu ontem, os *11,3%*, e mostro o que ele muda no seu patrimônio a partir de janeiro e o que ainda dá tempo de fazer.\n\nDaqui a pouco o link da sala chega aqui. Fique por perto! 📲", "Texto novo (o de 28/10 falava do Rafael do começo ao fim)"),
 ("GI23", "19:20", "A sala está aberta + nome, descrição e fixar", GI, "Imagem + texto + ação", "sem_atm_27_gi2v2_29.jpg", "https://o.guardioesdolegado.com.br/sala-2910-gi23", "Entre e pegue o seu lugar",
  "A sala está aberta! 🔓 Entre agora e pegue o seu lugar:\n👉 https://o.guardioesdolegado.com.br/sala-2910-gi23\n\nEu começo pontualmente às 19h30 pelo número que saiu ontem. É ele que explica todo o resto da noite, então não chegue atrasado.\n\nNOME DO GRUPO: 🔓 SALA ABERTA · Guardiões do Legado\nDESCRIÇÃO: A sala está aberta: https://o.guardioesdolegado.com.br/sala-2910-desc\nFIXAR: esta mensagem no topo", "Link da sala no Switchy (Zoom 869 4948 6581)"),
 ("GA17", "19:30", "Comecei", GA, "Imagem + texto", "sem_atm_27_ga9v3_29.jpg", "https://o.guardioesdolegado.com.br/pag-2910-ga17", "O que está sendo mostrado agora",
  "Comecei. 🔴\n\nAgora mesmo estou mostrando o que muda no seu patrimônio a partir de janeiro e o que ainda dá tempo de fazer.\n\nAinda dá tempo de entrar: faça a inscrição e o link da sala chega na hora.\n👉 https://o.guardioesdolegado.com.br/pag-2910-ga17", "Base GA9 aprovada pela Ana, com o tema de hoje"),
 ("GI24", "19:30", "Comecei + nome 🔴 AO VIVO", GI, "Imagem + texto + ação", "sem_atm_27_gi3v3_29.jpg", "https://o.guardioesdolegado.com.br/sala-2910-gi24", "Agora: o número de ontem",
  "🔴 Comecei! Agora mesmo: o número que saiu ontem e o que ele muda no seu patrimônio a partir de janeiro. Entre agora:\n👉 https://o.guardioesdolegado.com.br/sala-2910-gi24\n\nNOME DO GRUPO: 🔴 AO VIVO AGORA · Guardiões do Legado", "Link da sala no Switchy (Zoom 869 4948 6581)"),
 ("GI25", "19:50", "Ainda dá tempo", GI, "Imagem + texto", "sem_atm_27_l2v3_29.jpg", "https://o.guardioesdolegado.com.br/sala-2910-gi25", "A parte que muda tudo",
  "Ainda dá tempo! ⏳ Já mostrei o que muda a partir de janeiro. Agora vou entrar na parte que muda tudo: o que as famílias organizadas fazem *ainda em vida*, sem perder o controle do que construíram.\n👉 https://o.guardioesdolegado.com.br/sala-2910-gi25", "Link da sala no Switchy (Zoom 869 4948 6581)"),
 ("GI26", "no pitch", "Oferta", GI, "Texto + fixar", "", "checkout (Arthur)", "Sessão de Viabilidade", "A escrever com o checkout do Arthur (base: GI18 de 28/10).", "Escrever com o checkout"),
 ("AÇÃO", "21:00", "Ação · Nome do grupo", GI, "Ação", "", "", "Guardiões do Legado · Dra. Elaine Montenegro", "NOME DO GRUPO: Guardiões do Legado · Dra. Elaine Montenegro", "Próximo passo do grupo com o Arthur"),
]
def slug(s):
    import re, unicodedata
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")[:40]
def cab(titulo, linhas):
    return "---\ntipo: copy\nprojeto: sem-atm-27-2026-10\ncanal: {c}\netapa: 8-live-29-10\nstatus: PENDENTE\natualizado: 2026-10-29\n---\n\n# " + titulo + "\n\n| | |\n|---|---|\n" + "".join(f"| {a} | {b} |\n" for a, b in linhas)
idx, linhas = [], {"API": [], "GRUPO": []}
for cod, hora, tit, pub, tpl, link, midia, custo in API:
    nome = f"2026-10-29_{hora.replace(':', '')}_{slug(cod)}_{slug(tit)}.md"
    arte = "" if midia == "vídeo" else f"\n## Arte\n\n![{midia}]({G}{midia})\n\n`{midia}` · [abrir]({G}{midia})\n"
    md = cab(f"{cod} · {tit}", [("Canal", "API · WhatsApp (Infobip)"), ("Etapa", "8 · Live de 29/10 (hoje)"), ("Data e hora", f"29/10/2026 · {hora}"),
        ("Público", pub), ("Status", "⏳ PENDENTE de aprovação"), ("Template", f"`{tpl}`"), ("Remetente", "final 1864 (Dra. Elaine)"),
        ("Custo estimado", f"R$ {custo},00 (R$ 0,075 por envio, Utilidade)"), ("Link da mensagem", link)]).format(c="api")
    md += f"\n## Copy\n\n**Template `sem_atm_27_2026_10_{tpl}`** · {ST[tpl]}\n\nCabeçalho: {'vídeo da Dra. Elaine (o número de ontem: 11,3% contra 9,21%)' if midia == 'vídeo' else 'imagem'}\n\n```\n{T[tpl]}\n```\n\n- Rodapé: Para parar de receber mensagens, aperte Sair.\n- Botão: **Ver detalhes** → {link}\n- Botão: **Sair** (resposta rápida)\n" + arte
    md += f"\n## Observação\n\nAguarda o ok · teste no 1203 15 min antes{' · vídeo editado a receber do Marcos Paulo' if midia == 'vídeo' else ''}\n"
    open(f"{C}/api/8-live-29-10/{nome}", "w").write(md)
    rel = f"api/8-live-29-10/{nome}"
    idx.append({"pasta": "8-live-29-10", "canal": "API · WhatsApp (Infobip)", "rel": rel, "titulo": f"{cod} · {tit}", "st": "PENDENTE", "linha": f"API {cod}"})
    linhas["API"].append(dict(cod=cod, hora=hora, tit=tit, pub=pub, tpl=tpl, link=link, midia=midia, custo=custo))
for cod, hora, tit, pub, fmt, arte, link, sobre, copy, obs in GRP:
    nome = f"2026-10-29_{hora.replace(':', '').replace(' ', '-')}_{slug(cod)}_{slug(tit)}.md"
    md = cab(f"{cod} · {tit}" if cod != "AÇÃO" else tit, [("Canal", "Grupos de WhatsApp (SendFlow)"), ("Etapa", "8 · Live de 29/10 (hoje)"), ("Data e hora", f"29/10/2026 · {hora}"),
        ("Público", pub), ("Status", "⏳ PENDENTE de aprovação"), ("Formato", fmt), ("Link da mensagem", link or "(sem link)")]).format(c="grupo")
    md += f"\n## Copy\n\n```\n{copy}\n```\n"
    if arte: md += f"\n## Arte\n\n![{arte}]({G}{arte})\n\n`{arte}` · [abrir]({G}{arte})\n"
    elif fmt.startswith("Vídeo"): md += "\n## Mídia\n\nVídeo da Dra. Elaine (o número de ontem), editado pelo Marcos Paulo.\n"
    if obs: md += f"\n## Observação\n\n{obs}\n"
    open(f"{C}/grupo/8-live-29-10/{nome}", "w").write(md)
    rel = f"grupo/8-live-29-10/{nome}"
    k = f"GRUPO {cod} {hora}"
    idx.append({"pasta": "8-live-29-10", "canal": "Grupos de WhatsApp (SendFlow)", "rel": rel, "titulo": tit if cod == "AÇÃO" else f"{cod} · {tit}", "st": "PENDENTE", "linha": k})
    linhas["GRUPO"].append(dict(cod=cod, hora=hora, tit=tit, pub=pub, fmt=fmt, arte=arte, link=link, sobre=sobre, obs=obs, chave=k))
json.dump(idx, open(f"{ORG}/indice.json", "w"), ensure_ascii=False, indent=1)
json.dump(linhas, open(f"{ORG}/linhas.json", "w"), ensure_ascii=False, indent=1)
print(len(idx), "peças")
