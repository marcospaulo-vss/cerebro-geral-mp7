"""Régua de mensageria dos CPLs 1, 2 e 3 do PB (09, 10 e 11/11): uma copy por arquivo, por CPL e canal (API, e-mail, grupo),
e o manifesto (todas as peças, aquecimento incluído) que alimenta a planilha e a pasta do Drive.
Uso: python3 -I gera-regua-cpl.py <pasta-do-projeto> <manifesto.json>"""
import json, os, re, sys
raiz, saida_manifesto = sys.argv[1:]
G_MQL, G_GERAL = 'https://sndflw.com/i/patrimonio-brasil', 'https://sndflw.com/i/leLpKuo5JJnax63biG07'
SAIR = '*Para parar de receber, aperte Sair*'

CPLS = [
 dict(n=1, data='09/11', dia='segunda, 09/11', ord='primeira aula', ORD='Aula 1', link='[LINK_CPL1]',
      tema='Será que a sua família precisa de estruturação patrimonial?',
      resumo='o que o inventário cobra de uma família, em dinheiro, em tempo e em briga, e como saber se a sua está exposta',
      gancho='Hoje eu mostro, com casos reais, o que acontece com o patrimônio de uma família quando ninguém se prepara: quanto o inventário cobra em dinheiro, quanto tempo os bens ficam parados e por que tanta família acaba brigando.',
      andamento='Ainda vem a parte em que eu mostro como saber se a sua família está exposta.',
      amanha='Amanhã, terça, às 19h30, é a segunda aula: os caminhos para a família não passar pelo inventário. E, durante a aula, você vai descobrir o número da sua família na calculadora do app.'),
 dict(n=2, data='10/11', dia='terça, 10/11', ord='segunda aula', ORD='Aula 2', link='[LINK_CPL2]',
      tema='Como evitar o inventário e proteger o que a sua família construiu [título exato a confirmar na planilha de roteiro, aba CPL 2]',
      resumo='os caminhos para a família não passar pelo inventário e quando cada um faz sentido; durante a aula, a calculadora O Número é liberada no app',
      gancho='Ontem você viu o tamanho do problema. Hoje é o dia dos caminhos: o que existe para a família não passar pelo inventário e quando cada caminho faz sentido. No meio da aula, a calculadora O Número é liberada no app, e você descobre o número da sua família.',
      andamento='A calculadora O Número é liberada durante a aula, no app.',
      amanha='Amanhã, quarta, às 19h30, é a terceira e última aula: a ferramenta, passo a passo, e o próximo passo para quem quiser aplicar.'),
 dict(n=3, data='11/11', dia='quarta, 11/11', ord='terceira aula', ORD='Aula 3', link='[LINK_CPL3]',
      tema='A ferramenta que protege o seu patrimônio de vez',
      resumo='a ferramenta, passo a passo, e o próximo passo para quem quiser aplicar na própria família',
      gancho='Hoje é a última aula. Eu mostro a ferramenta, passo a passo, e como ela funciona para uma família como a sua. No fim, apresento o próximo passo para quem quiser aplicar: a Sessão de Viabilidade, com uma condição que vale só hoje, 11/11.',
      andamento='No fim da aula, eu apresento o próximo passo para quem quiser aplicar na própria família.',
      amanha=''),
]

def cab(tipo, canal, cpl, cod):
    return f"---\ntipo: copy\ncanal: {canal}\nfase: CPL {cpl['n']}\ncodigo: {cod}\natualizado: 2026-10-26\nstatus: para revisão\n---\n\n"

pecas = []  # manifesto

def grava(cpl, canal, cod, hora, publico, peca, botao, arte, corpo, template=''):
    pasta = os.path.join(raiz, 'cpl', f"cpl-{cpl['n']}", canal.lower().replace('-', ''))
    os.makedirs(pasta, exist_ok=True)
    caminho = os.path.join(pasta, cod.lower() + '.md')
    titulo = f"{cod} · {hora} · {peca}"
    texto = cab('copy', canal, cpl, cod) + f"# {titulo}\n\n" + \
        f"| | |\n|---|---|\n| Dia | {cpl['dia']} · CPL {cpl['n']} · {cpl['tema']} |\n| Hora | {hora} |\n| Canal | {canal} |\n" + \
        (f"| Template | `{template}` |\n" if template else '') + \
        f"| Público | {publico} |\n| Botão | {botao} |\n| Arte | {arte} |\n| Status | para revisão |\n\n" + corpo.strip() + '\n'
    open(caminho, 'w').write(texto)
    pecas.append(dict(fase=f"CPL {cpl['n']}", data=cpl['data'], hora=hora, canal=canal, codigo=cod, peca=peca, publico=publico,
                      template=template, botao=botao, arte=arte, arquivo=os.path.relpath(caminho, raiz), titulo=titulo))

def q(txt):  # citação em bloco
    return '\n'.join('>' + (' ' + l if l else '') for l in txt.strip().split('\n'))

for c in CPLS:
    n, L = c['n'], c['link']
    arte = lambda m: f"`pb_cpl{n}_{m}.jpg` [a gerar]"
    # ---------------- API (Infobip 2976, Utilidade, imagem) ----------------
    grava(c, 'API', f'CPL{n}-API-01', '08h30', 'no grupo (MQL e GERAL)', 'é hoje · link da aula', L, arte('hoje'), f"""
**Texto com as variáveis** ({{{{1}}}} nome · {{{{2}}}} dia · {{{{3}}}} aula · {{{{4}}}} tema):

{q('Lembrete da sua inscrição: {{1}}, hoje, {{2}}, às 19h30 (horário de Brasília), acontece a {{3}} do Seminário Patrimônio Brasil, ao vivo. Tema: "{{4}}". O acesso à transmissão está no botão abaixo.' + chr(10) + chr(10) + SAIR + chr(10) + chr(10) + '[Assistir à aula] [Sair]')}

**Como chega hoje:**

{q(f'Lembrete da sua inscrição: Maria, hoje, {c["dia"]}, às 19h30 (horário de Brasília), acontece a {c["ord"]} do Seminário Patrimônio Brasil, ao vivo. Tema: "{c["tema"]}". O acesso à transmissão está no botão abaixo.')}
""", 'pb_2026_11_cpl_hoje')
    grava(c, 'API', f'CPL{n}-API-01G', '08h30', 'fora do grupo · MQL → grupo MQL · GERAL → grupo GERAL', 'é hoje · entrar no grupo', f'{G_MQL} · {G_GERAL}', arte('hoje'), f"""
**Texto com as variáveis** ({{{{1}}}} nome · {{{{2}}}} dia · {{{{3}}}} aula · botão: fim do link do grupo):

{q('Lembrete da sua inscrição: {{1}}, hoje, {{2}}, às 19h30 (horário de Brasília), acontece a {{3}} do Seminário Patrimônio Brasil. O link da transmissão e os materiais de cada aula saem pelo grupo oficial no WhatsApp. Entre pelo botão abaixo para receber o acesso.' + chr(10) + chr(10) + SAIR + chr(10) + chr(10) + '[Entrar no grupo] [Sair]')}

**Botão:** `https://sndflw.com/i/{{{{1}}}}`, com `patrimonio-brasil` para o MQL e `leLpKuo5JJnax63biG07` para o GERAL.

A partir do toque das 14h, quem está fora do grupo também recebe o link da aula: no dia da aula, o objetivo é a pessoa assistir.
""", 'pb_2026_11_cpl_grupo')
    grava(c, 'API', f'CPL{n}-API-02', '14h', 'toda a base', 'o que vamos tratar hoje', L, arte('tema'), f"""
**Texto com as variáveis** ({{{{1}}}} nome · {{{{2}}}} o que vamos tratar):

{q('Lembrete da sua inscrição: {{1}}, hoje às 19h30 (horário de Brasília) tem aula do Seminário Patrimônio Brasil. O que vamos tratar: {{2}}. Deixe o horário reservado. O acesso está no botão abaixo.' + chr(10) + chr(10) + SAIR + chr(10) + chr(10) + '[Ver a aula de hoje] [Sair]')}

**{{{{2}}}} hoje:** {c['resumo']}.
""", 'pb_2026_11_cpl_tema')
    grava(c, 'API', f'CPL{n}-API-03', '18h30', 'toda a base', 'falta 1 hora', L, arte('1hora'), f"""
**Texto com as variáveis** ({{{{1}}}} nome · {{{{2}}}} aula · {{{{3}}}} tema):

{q('Lembrete da sua inscrição: {{1}}, falta 1 hora para a {{2}} do Seminário Patrimônio Brasil, às 19h30 (horário de Brasília). Tema: "{{3}}". O acesso está no botão abaixo.' + chr(10) + chr(10) + SAIR + chr(10) + chr(10) + '[Assistir à aula] [Sair]')}

**Valores de hoje:** {{{{2}}}} = {c['ord']} · {{{{3}}}} = {c['tema']}.
""", 'pb_2026_11_cpl_1hora')
    grava(c, 'API', f'CPL{n}-API-04', '19h30', 'toda a base', 'começou, ao vivo', L, arte('aovivo'), f"""
**Texto com as variáveis** ({{{{1}}}} nome · {{{{2}}}} aula · {{{{3}}}} tema):

{q('Atualização da sua inscrição: {{1}}, a {{2}} do Seminário Patrimônio Brasil começou agora, ao vivo. Tema: "{{3}}". Entre pelo botão abaixo.' + chr(10) + chr(10) + SAIR + chr(10) + chr(10) + '[Entrar na aula] [Sair]')}

**Valores de hoje:** {{{{2}}}} = {c['ord']} · {{{{3}}}} = {c['tema']}.
""", 'pb_2026_11_cpl_aovivo')
    grava(c, 'API', f'CPL{n}-API-05', '20h15', 'toda a base', 'aula em andamento, ainda dá tempo', L, arte('andamento'), f"""
**Texto com as variáveis** ({{{{1}}}} nome · {{{{2}}}} frase do dia):

{q('Atualização da sua inscrição: {{1}}, a aula de hoje do Seminário Patrimônio Brasil está em andamento e a transmissão continua aberta. {{2}} Ainda dá tempo de entrar pelo botão abaixo.' + chr(10) + chr(10) + SAIR + chr(10) + chr(10) + '[Entrar na aula] [Sair]')}

**{{{{2}}}} hoje:** {c['andamento']}
""", 'pb_2026_11_cpl_andamento')

    # ---------------- E-mail (AC, remetente Elaine Montenegro) ----------------
    grava(c, 'E-mail', f'CPL{n}-EMAIL-01', '08h', 'no grupo → aula · fora MQL → grupo MQL · fora GERAL → grupo GERAL (3 campanhas)', 'é hoje', f'{L} · {G_MQL} · {G_GERAL}', arte('hoje'), f"""
**Assunto:** Hoje, 19h30: {c['tema'].split(' [')[0]}
**Pré-cabeçalho:** {c['ORD']} do Seminário Patrimônio Brasil, ao vivo.

{q(f'''Olá, %FIRSTNAME%,

Aqui é a Elaine Montenegro.

Hoje, {c["dia"]}, às 19h30 (horário de Brasília), é a {c["ord"]} do Seminário Patrimônio Brasil.

**Tema:** {c["tema"].split(" [")[0]}

{c["gancho"]}

[versão fora do grupo] O link da transmissão e os materiais de cada aula saem pelo grupo oficial no WhatsApp. Entre pelo botão para receber.

**[Assistir à aula]** · fora do grupo: **[Entrar no grupo]**

Até as 19h30.

Elaine Montenegro''')}
""")
    grava(c, 'E-mail', f'CPL{n}-EMAIL-02', '18h30', 'toda a base (listas 667, 668, 669 atualizadas)', 'falta 1 hora', L, arte('1hora'), f"""
**Assunto:** Em 1 hora: {c['tema'].split(' [')[0]}
**Pré-cabeçalho:** Às 19h30, ao vivo.

{q(f'''%FIRSTNAME%, daqui a 1 hora começa a {c["ord"]} do Seminário Patrimônio Brasil.

**Hoje, às 19h30 (horário de Brasília):** {c["tema"].split(" [")[0]}

Vamos falar sobre {c["resumo"]}.

**[Assistir à aula]**

Te vejo lá.

Elaine Montenegro''')}
""")
    grava(c, 'E-mail', f'CPL{n}-EMAIL-03', '19h30', 'toda a base', 'começou, ao vivo', L, arte('aovivo'), f"""
**Assunto:** %FIRSTNAME%, começou: estou ao vivo agora
**Pré-cabeçalho:** A {c['ord']} do Seminário Patrimônio Brasil já está no ar.

{q(f'''%FIRSTNAME%, começou. A {c["ord"]} do Seminário Patrimônio Brasil está ao vivo agora.

**Tema de hoje:** {c["tema"].split(" [")[0]}

Entre agora para acompanhar desde o início.

**[Entrar na aula agora]**

Se o botão não abrir, copie este link: {L}''')}
""")
    if n < 3:
        grava(c, 'E-mail', f'CPL{n}-EMAIL-04', '21h45', 'toda a base', 'depois da aula · amanhã tem mais', L.replace(str(n), str(n + 1)), arte('amanha'), f"""
**Assunto:** O que você viu hoje, e o que vem amanhã
**Pré-cabeçalho:** {c['amanha'].split(':')[0]}.

{q(f'''%FIRSTNAME%, obrigada por estar com a gente hoje.

Se você não conseguiu assistir hoje, ainda dá tempo de acompanhar o seminário. [se a gravação ficar no ar, incluir o link e até quando: confirmar com o Arthur]

{c["amanha"]}

**[Salvar o link da próxima aula]**

Elaine Montenegro''')}
""")
    else:
        grava(c, 'E-mail', f'CPL{n}-EMAIL-04', '21h45', 'toda a base', 'carrinho aberto · Sessão de Viabilidade', '[LINK_CHECKOUT]', arte('carrinho'), f"""
**Assunto:** A condição de hoje vale até 23h59
**Pré-cabeçalho:** Sessão de Viabilidade: o próximo passo para a sua família.

{q('''%FIRSTNAME%, na aula de hoje eu mostrei a ferramenta e o caminho para aplicar na sua família.

O próximo passo é a **Sessão de Viabilidade**: um dos escritórios do Patrimônio Brasil olha o patrimônio da sua família e mostra se a estruturação faz sentido no seu caso, e como fazer.

**Só hoje, 11/11:** [VALOR_SV_11_11, pagamento e prazo a definir].

Os 10 primeiros são atendidos pessoalmente pelos donos dos escritórios. Os 50 primeiros recebem [BÔNUS DOS 50 PRIMEIROS: redação a validar; a palavra "manutenção" está em discussão, concepção seção 18].

E a garantia é de devolução integral.

**[Quero a minha Sessão de Viabilidade]**

Elaine Montenegro''')}

Peça de oferta: vai só por e-mail e grupo. Por API, a Meta classificaria como Marketing (~R$ 0,35 por envio).
""")

    # ---------------- Grupo (Sendflow, o Marcos Paulo posta) ----------------
    tema = c['tema'].split(' [')[0]
    grava(c, 'Grupo', f'CPL{n}-GRUPO-00', '07h', 'todos os grupos MQL e GERAL', 'nome e descrição do grupo', '—', '—', f"""
**Nome do grupo:** PB · AULA {n} HOJE 19H30 [confirmar padrão de nome com o Victor Hugo]

**Descrição:**

{q(f'''🔴 *SEMINÁRIO PATRIMÔNIO BRASIL · AULA {n} HOJE, {c["data"]}, ÀS 19H30 (BRASÍLIA)*

*Tema de hoje:* {tema}

• Aula 1 · seg 09/11 · Será que a sua família precisa de estruturação patrimonial?
• Aula 2 · ter 10/11 · Como evitar o inventário e proteger o que a sua família construiu
• Aula 3 · qua 11/11 · A ferramenta que protege o seu patrimônio de vez

O link de cada aula sai aqui. Desconfie de links com desconto: os números oficiais são os deste grupo.''')}
""")
    grava(c, 'Grupo', f'CPL{n}-GRUPO-01', '09h', 'todos os grupos', 'é hoje', L, arte('hoje'), f"""
{q(f'''*É HOJE* 🔴

Hoje, {c["dia"]}, às *19h30* (horário de Brasília), começa a *{c["ORD"]}* do Seminário Patrimônio Brasil.

*Tema:* {tema}

{c["gancho"]}

Salve o horário. O link sai aqui no grupo.''')}
""")
    grava(c, 'Grupo', f'CPL{n}-GRUPO-02', '14h', 'todos os grupos (versão THB nos grupos THB)', 'o seminário começa hoje · vídeo' if n == 1 else 'aula de hoje · vídeo', L, '[VÍDEO DO DIA a receber]', f"""
{q(f'''{"O Seminário Patrimônio Brasil começa hoje" if n == 1 else f"Hoje tem a {c['ORD']} do Seminário Patrimônio Brasil"} 🎥

Assista ao vídeo e já deixe o link da aula salvo:
👉 {L}

*Hoje, 19h30 (Brasília):* {tema}''')}
""")
    grava(c, 'Grupo', f'CPL{n}-GRUPO-03', '17h', 'todos os grupos', 'prepare-se para a aula', L, '—', f"""
{q(f'''Faltam 2h30 para a *{c["ORD"]}* ⏰

Para aproveitar a aula de hoje:
✅ assista de um lugar tranquilo, de preferência no computador ou na TV
✅ tenha papel e caneta por perto
✅ chame quem decide junto com você sobre o patrimônio da família: marido, esposa, filhos{chr(10) + "✅ deixe o app do Patrimônio Brasil aberto: a calculadora O Número é liberada durante a aula" if n == 2 else ""}

Link da aula: {L}''')}
""")
    grava(c, 'Grupo', f'CPL{n}-GRUPO-04', '18h30', 'todos os grupos', 'falta 1 hora', L, arte('1hora'), f"""
{q(f'''*Falta 1 hora* ⏳

Às 19h30 começa a *{c["ORD"]}*: {tema}

Entre pelo link:
👉 {L}''')}
""")
    grava(c, 'Grupo', f'CPL{n}-GRUPO-05', '19h30', 'todos os grupos (versão THB nos grupos THB)', 'estamos ao vivo', L, arte('aovivo'), f"""
{q(f'''🔴 *ESTAMOS AO VIVO*

A *{c["ORD"]}* do Seminário Patrimônio Brasil começou agora.

👉 {L}''')}

Horário: a concepção (seção 13) traz 19h58 e o evento é às 19h30. Proposta: 19h30. [confirmar com o Arthur]
""")
    if n < 3:
        grava(c, 'Grupo', f'CPL{n}-GRUPO-06', '21h45', 'todos os grupos', 'depois da aula · amanhã', L.replace(str(n), str(n + 1)), '—', f"""
{q(f'''Obrigada a todos que estiveram com a gente na *{c["ORD"]}* 🙏

{c["amanha"]}

Deixe o link salvo:
👉 {L.replace(str(n), str(n + 1))}''')}
""")
    else:
        grava(c, 'Grupo', f'CPL{n}-GRUPO-06', '21h45', 'todos os grupos', 'carrinho aberto · Sessão de Viabilidade', '[LINK_CHECKOUT]', arte('carrinho'), """
> *A Sessão de Viabilidade está aberta* 🔓
>
> A condição de hoje vale só até 23h59 de 11/11.
>
> ✅ os 10 primeiros são atendidos pessoalmente pelos donos dos escritórios
> ✅ os 50 primeiros recebem [BÔNUS DOS 50 PRIMEIROS: redação a validar]
> ✅ garantia de devolução integral
>
> 👉 [LINK_CHECKOUT]
""")

# ---------------- Aquecimento: cada seção de copy dos arquivos existentes vira uma peça ----------------
AQ = [('aquecimento/2026-10-26-live-1.md', 'Live 1', '26/10'), ('aquecimento/2026-10-28-live-2.md', 'Live 2', '28/10'),
      ('aquecimento/2026-11-02-live-3.md', 'Live 3', '02/11'), ('aquecimento/2026-11-04-live-4.md', 'Live 4', '04/11'),
      ('aquecimento/grupo.md', 'Semana', '26/10')]
for arq, live, data in AQ:
    txt = open(os.path.join(raiz, arq)).read()
    for sec in re.split(r'\n(?=## )', txt)[1:]:
        h = sec.split('\n', 1)[0][3:].strip()
        canal = 'API' if '· API' in h else 'E-mail' if 'E-mail' in h else 'Grupo' if arq.endswith('grupo.md') else None
        if not canal: continue
        cod = h.split(' · ')[0].strip() if canal != 'Grupo' else ('G-SEMANA' if 'Mensagem' in h else 'G-DESCRICAO')
        cod = f"AQ-{live.replace(' ', '')}-{cod}".upper().replace('AQ-SEMANA-', 'AQ-')
        hora = next((p for p in h.split(' · ') if re.match(r'^\d{1,2}h', p)), '')
        pecas.append(dict(fase='Aquecimento', data=data, hora=hora, canal=canal, codigo=cod, peca=h, publico='ver arquivo', template='',
                          botao='', arte='', arquivo=arq, titulo=f"{cod} · {h.replace('`', '')}", corpo=f"# {cod} · {h}\n\nFonte: {arq}\n\n{sec.split(chr(10), 1)[1].strip()}\n"))

json.dump(pecas, open(saida_manifesto, 'w'), ensure_ascii=False, indent=1)
print(len(pecas), 'peças;', sum(p['fase'] != 'Aquecimento' for p in pecas), 'dos CPLs')
