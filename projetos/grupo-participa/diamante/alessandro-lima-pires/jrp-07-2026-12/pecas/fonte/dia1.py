#!/usr/bin/env python3
"""[jrp-07-2026-12] Régua do Dia 01 do Seminário (07/12/2026, 19h30): grupo, e-mail e API.
Fonte do conteúdo: descrição da live no YouTube (Few-z9rHqzo, "Seu patrimônio está preparado para continuar sem você?",
caso real com números) e do Dia 02 (KrIFxo-DlRY, que retoma o Dia 01); frases da persona (05 [00:26:39], 10 [00:38:36]).
Gera copy/grupo/dia1.md, copy/api/dia1.md e copy/email/html/dia1_*.html. Não envia nada.
"""
import os, re

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.normpath(os.path.join(AQUI, '../..'))
YT = 'https://www.youtube.com/live/Few-z9rHqzo'
def L(src, med, cont): return f'{YT}?utm_source={src}&utm_medium={med}&utm_campaign=jrp-07-2026-12&utm_content={cont}'
TEMA = 'Seu patrimônio está preparado para continuar sem você?'
ASS = 'Um forte abraço,\n*Alessandro Lima Pires*'

HISTORIA = """Deixa eu te contar uma história que se repete em muitas famílias.

Um pai trabalha a vida inteira. Compra a casa, os imóveis, monta a empresa. É ele quem organiza tudo e sabe onde está cada coisa.

Um dia, ele falta.

E no momento de dor, de sofrimento, a família descobre que vai ter que discutir herança. Os bens travam no inventário, a conta chega alta e irmãos que sempre se deram bem começam a brigar.

*Não precisa ser assim.*"""

MOTIVO = """📌 *Por que você não pode perder hoje:* no Dia 01 eu vou mostrar *um caso real, com números*, de quanto uma família perde quando não existe planejamento. É a base de tudo o que eu vou mostrar amanhã e na quarta. Quem perde hoje chega amanhã sem entender a conta."""

# (código, data, hora, peça, público, arte, texto)
GRUPO = [
    ('nome-hoje', '07/12', '12h55', 'AÇÃO · Trocar nome', 'Grupo atual (#1)', '', 'É HOJE - Seminário Revolução Patrimonial'),
    ('g1-hoje', '07/12', '13h00', 'É hoje (história + motivo)', 'Grupo atual (#1) e antigos (#2 e #3)', 'jrp_grupo_dia1_hoje.jpg',
     f"""🔴 *É HOJE, ÀS 19H30: COMEÇA O SEMINÁRIO DA JORNADA DA REVOLUÇÃO PATRIMONIAL!*
👉 Assista aqui e ative o lembrete: {L('grupo','whatsapp','dia1-hoje')}

{HISTORIA}

{MOTIVO}

📅 Hoje, 07/12, às 19h30 (horário de Brasília)
📍 Ao vivo no YouTube: {L('grupo','whatsapp','dia1-hoje')}

Separe papel e caneta e, se puder, assista junto com quem decide com você na família.

{ASS}"""),
    ('g2-daqui', '07/12', '18h30', 'Daqui a pouco', 'Grupo atual (#1) e antigos (#2 e #3)', '',
     f"""⏰ *DAQUI A POUCO, ÀS 19H30, A GENTE COMEÇA!*
👉 Deixe o link aberto: {L('grupo','whatsapp','dia1-daqui')}

Hoje é o Dia 01 do Seminário: *"{TEMA}"*

Vou mostrar um caso real, com números, e você vai entender quanto o inventário pode custar para a sua família.

Chame quem decide com você. Isso é conversa de família.

{ASS}"""),
    ('nome-aovivo', '07/12', '19h20', 'AÇÃO · Trocar nome', 'Grupo atual (#1)', '', 'AO VIVO - Seminário Revolução Patrimonial'),
    ('g3-aovivo', '07/12', '19h30', 'Estamos ao vivo', 'Grupo atual (#1) e antigos (#2 e #3)', 'jrp_grupo_dia1_aovivo.jpg',
     f"""🔴 *ESTAMOS AO VIVO!*
👉 Entre agora: {L('grupo','whatsapp','dia1-aovivo')}

Começou o Dia 01 do Seminário da Jornada da Revolução Patrimonial: *"{TEMA}"*

Entre e escreva no chat de onde você está assistindo. 👋"""),
    ('g4-aindada', '07/12', '19h50', 'Ainda dá tempo', 'Grupo atual (#1) e antigos (#2 e #3)', '',
     f"""🔴 *AINDA DÁ TEMPO: ESTAMOS AO VIVO!*
👉 {L('grupo','whatsapp','dia1-aindada')}

Ainda dá tempo de ver o caso real, com os números do inventário. É a base dos próximos dois dias.

Entre agora e fique até o final."""),
    ('nome-dia2', '07/12', '23h59', 'AÇÃO · Trocar nome', 'Grupo atual (#1)', '', 'Dia 2 - Seminário Revolução Patrimonial'),
]

YT2 = 'https://www.youtube.com/live/KrIFxo-DlRY'

EXTRA_GRUPO = [
    ('g-video', '07/12', '14h00', 'Vídeo do dia', 'Grupo atual (#1) e antigos (#2 e #3)', '', 'PENDENTE: falta o vídeo do Alessandro para o dia (não temos o arquivo).'),
    ('g-chame', '07/12', '17h00', 'Chame quem decide com você', 'Grupo atual (#1) e antigos (#2 e #3)', '',
     f"""👨‍👩‍👧‍👦 *HOJE, ÀS 19H30: CHAME QUEM DECIDE COM VOCÊ!*
👉 {L('grupo','whatsapp','dia1-chame')}

Planejamento patrimonial não é decisão de uma pessoa só. É decisão de família.

Na maioria das famílias que eu atendo, quem traz esse assunto para casa é a mãe ou a filha. E a conversa só anda quando todos entendem a conta.

Hoje à noite, no Dia 01 do Seminário, eu vou mostrar um caso real, com números. *Mande este link agora* para o seu marido, a sua esposa, os seus filhos, e assistam juntos.

{ASS}"""),
    ('g-sala', '07/12', '19h00', 'A sala está aberta', 'Grupo atual (#1) e antigos (#2 e #3)', '',
     f"""🟢 *A SALA JÁ ESTÁ ABERTA!*
👉 {L('grupo','whatsapp','dia1-sala')}

Às 19h30 começa o Dia 01 do Seminário: *"{TEMA}"*

Entre agora, ative o lembrete e deixe a página aberta para não perder o começo."""),
    ('g-1940', '07/12', '19h40', 'Durante o encontro · chat', 'Grupo atual (#1) e antigos (#2 e #3)', '',
     f"""🔴 *ESTAMOS AO VIVO!*
👉 {L('grupo','whatsapp','dia1-1940')}

Já entrou? Escreva no chat de onde você está assistindo. O chat é o nosso canal de comunicação. 👋"""),
    ('g-2000', '07/12', '20h00', 'Durante o encontro · papel e caneta', 'Grupo atual (#1) e antigos (#2 e #3)', '',
     f"""📝 *PEGUE PAPEL E CANETA!*
👉 {L('grupo','whatsapp','dia1-2000')}

Hoje tem caso real, com números. Anote o que vale para a sua família: é a base do que eu vou mostrar amanhã e na quarta."""),
    ('g-2010', '07/12', '20h10', 'Durante o encontro · família', 'Grupo atual (#1) e antigos (#2 e #3)', '',
     f"""👨‍👩‍👧 *CHAME A SUA FAMÍLIA PARA ASSISTIR COM VOCÊ!*
👉 {L('grupo','whatsapp','dia1-2010')}

Isso é conversa de família. Mande este link para quem decide com você e assistam juntos."""),
    ('g-2015', '07/12', '20h15', 'Ainda dá tempo (2ª)', 'Grupo atual (#1) e antigos (#2 e #3)', '',
     f"""⏰ *AINDA DÁ TEMPO DE ENTRAR!*
👉 {L('grupo','whatsapp','dia1-2015')}

O Dia 01 está no ar: *"{TEMA}"*

Se você chegou agora, entre e fique até o final. Quem perde hoje chega amanhã sem entender a conta."""),
    ('g-2020', '07/12', '20h20', 'Durante o encontro · dúvidas', 'Grupo atual (#1) e antigos (#2 e #3)', '',
     f"""💬 *FICOU COM ALGUMA DÚVIDA?*
👉 {L('grupo','whatsapp','dia1-2020')}

Deixe a sua pergunta no chat da live. No final eu respondo as perguntas de quem está ao vivo."""),
    ('g-2030', '07/12', '20h30', 'Durante o encontro · seguimos ao vivo', 'Grupo atual (#1) e antigos (#2 e #3)', '',
     f"""🔴 *SEGUIMOS AO VIVO!*
👉 {L('grupo','whatsapp','dia1-2030')}

Entre agora e fique até o final: as perguntas do chat ficam para o fim."""),
    ('g-depois', '07/12', '21h00', 'Depois do encontro', 'Grupo atual (#1) e antigos (#2 e #3)', '',
     f"""🙏 *GRATIDÃO POR ESTAR COM A GENTE NO DIA 01!*

Hoje você viu, com um caso real, quanto uma família pode perder quando não existe planejamento.

Amanhã, às 19h30, no Dia 02: *"Como proteger seu patrimônio sem perder o controle?"* E eu vou apresentar ao vivo a *Calculadora do Inventário*, para você estimar quanto um inventário custaria na realidade da sua família.

👉 Ative o lembrete de amanhã: {YT2}?utm_source=grupo&utm_medium=whatsapp&utm_campaign=jrp-07-2026-12&utm_content=dia1-depois

{ASS}"""),
]

EXTRA_API = [
    ('a-daqui', '07/12', '18h30', 'Daqui a pouco · insc_u3 + Ver detalhes', 'Inscritos (tag lead no ManyChat)',
     f"""⏰ *Daqui a pouco, às 19h30*, começa o Dia 01 do Seminário.

*{TEMA}*

Chame quem decide com você na família e assistam juntos.

👉 Deixe o link aberto: {L('api','whatsapp','dia1-daqui')}

[Botão: Abrir a live]"""),
    ('a-1950', '07/12', '19h50', 'Ainda dá tempo · insc_u3 + Ver detalhes', 'Inscritos (tag lead no ManyChat)',
     f"""⏰ *Ainda dá tempo!* O Dia 01 do Seminário está ao vivo.

Hoje tem um caso real, com números: quanto uma família perde sem planejamento.

👉 Entre agora: {L('api','whatsapp','dia1-1950')}

[Botão: Entrar na live]"""),
    ('a-2015', '07/12', '20h15', 'Ainda dá tempo (2ª) · insc_u3 + Ver detalhes', 'Inscritos (tag lead no ManyChat)',
     f"""🔴 *Seguimos ao vivo!* Se você chegou agora, ainda dá tempo de entrar no Dia 01.

👉 {L('api','whatsapp','dia1-2015')}

[Botão: Entrar na live]"""),
]

API = [
    ('a1-hoje', '07/12', '13h00', 'É hoje · template insc_u3 + resposta do Ver detalhes', 'Inscritos (tag lead no ManyChat)',
     f"""📅 *É hoje, às 19h30!* Começa o Seminário da Jornada da Revolução Patrimonial.

Dia 01: *{TEMA}*

No momento de dor, de sofrimento, nenhuma família deveria ter que discutir herança. Hoje eu vou mostrar *um caso real, com números*, de quanto uma família perde sem planejamento. É a base dos próximos dois dias.

👉 Assista ao vivo no YouTube: {L('api','whatsapp','dia1-hoje')}

Um forte abraço,
Alessandro Lima Pires

[Botão: Assistir ao vivo]"""),
    ('a2-aovivo', '07/12', '19h30', 'Ao vivo · template insc_u3 + resposta do Ver detalhes', 'Inscritos (tag lead no ManyChat)',
     f"""🔴 *Estamos ao vivo!* Começou o Dia 01 do Seminário.

*{TEMA}*

👉 Entre agora: {L('api','whatsapp','dia1-aovivo')}

[Botão: Entrar na live]"""),
]

EMAIL = [
    ('e1-hoje', '07/12', '13h00', 'É hoje', 'Lista 6 [jrp-07-2026-12] LEADS',
     '%FIRSTNAME%, é hoje: o seu patrimônio está preparado para continuar sem você?', 'É hoje · Dia 01',
     '%FIRSTNAME%, é hoje às 19h30!',
     ['Deixa eu te contar uma história que se repete em muitas famílias.',
      'Um pai trabalha a vida inteira. Compra a casa, os imóveis, monta a empresa. É ele quem organiza tudo e sabe onde está cada coisa.',
      'Um dia, ele falta.',
      'E no momento de dor, de sofrimento, a família descobre que vai ter que discutir herança. Os bens travam no inventário, a conta chega alta e irmãos que sempre se deram bem começam a brigar.',
      '<strong>Não precisa ser assim.</strong>',
      f'📌 <strong>Por que você não pode perder hoje:</strong> no Dia 01 do Seminário, <em>"{TEMA}"</em>, eu vou mostrar <strong>um caso real, com números</strong>, de quanto uma família perde quando não existe planejamento. É a base de tudo o que eu vou mostrar amanhã e na quarta.',
      '📅 <strong>Hoje, 07/12, às 19h30 (horário de Brasília)</strong>, ao vivo no YouTube. Separe papel e caneta e, se puder, assista junto com quem decide com você na família.'],
     '👉 Assistir ao vivo às 19h30', 'dia1-hoje'),
    ('e2-daqui', '07/12', '18h30', 'Daqui a pouco', 'Lista 6 [jrp-07-2026-12] LEADS',
     'Daqui a pouco, às 19h30, a gente começa', 'Daqui a pouco · Dia 01', '%FIRSTNAME%, daqui a pouco a gente começa!',
     [f'Às 19h30 começa o Dia 01 do Seminário da Jornada da Revolução Patrimonial: <strong>"{TEMA}"</strong>',
      'Vou mostrar um caso real, com números, e você vai entender quanto o inventário pode custar para a sua família.',
      'Chame quem decide com você. Isso é conversa de família.'],
     '👉 Deixar o link aberto', 'dia1-daqui'),
    ('e3-aovivo', '07/12', '19h30', 'Estamos ao vivo', 'Lista 6 [jrp-07-2026-12] LEADS',
     '🔴 Estamos ao vivo: Dia 01 do Seminário', 'Ao vivo agora · Dia 01', '%FIRSTNAME%, estamos ao vivo!',
     [f'Começou o Dia 01 do Seminário da Jornada da Revolução Patrimonial: <strong>"{TEMA}"</strong>',
      'Entre agora para ver o caso real, com os números do inventário.'],
     '👉 Entrar na live agora', 'dia1-aovivo'),
]


def email_html(selo, titulo, pars, botao, cont):
    base = open(os.path.join(RAIZ, 'copy/email/html/sem_falta1.html'), encoding='utf-8').read()
    link = L('email', 'email', cont).replace('&', '&amp;')
    corpo = ''.join(f'<p style="margin:0 0 16px 0;">{p}</p>' for p in pars)
    base = base.replace('>Falta 1 dia · Seminário<', f'>{selo}<')
    base = base.replace('%FIRSTNAME%, falta 1 dia para o Seminário!', titulo)
    base = re.sub(r'(<td class="pad sans" style="padding:28px 40px 0 40px;[^>]*>).*?(</td></tr>)', lambda m: m.group(1) + corpo + m.group(2), base, count=1, flags=re.S)
    base = base.replace('https://sndflw.com/i/jornadarevolucao', link).replace('👉 Entrar no grupo do Seminário', botao)
    base = base.replace('07, 08 e 09/12, às 19h30: o Seminário da Jornada da Revolução Patrimonial.', f'Hoje, 19h30: {TEMA}')
    return base


if __name__ == '__main__':
    cab = lambda canal: f'---\ntipo: copy\nprojeto: jrp-07-2026-12\ncanal: {canal}\nstatus: revisão (07/12)\natualizado: 2026-12-07\n---\n\n'
    g = cab('grupo (WhatsApp · SendFlow)') + f'# Grupo · Dia 01 do Seminário (07/12)\n\nLink: {YT} (UTM por peça). Fonte: descrição da live no YouTube. Artes em copy/grupo/imagens/jrp_grupo_dia1_*.jpg (pecas/fonte/gera-dia1.js).\n'
    for c, d, h, p, pub, arte, t in sorted(GRUPO + EXTRA_GRUPO, key=lambda x: x[2]):
        g += f'\n## {h} · {p}\n\nPúblico: {pub}.' + (f' Arte: `{arte}`.' if arte else '') + f'\n\n```\n{t}\n```\n'
    open(os.path.join(RAIZ, 'copy/grupo/dia1.md'), 'w').write(g)
    a = cab('API (ManyChat, porta insc_u3)') + '# API · Dia 01 do Seminário (07/12)\n\nCaminho: template `jrp_07_2026_12_insc_u3` (Utilidade) e o texto abaixo como resposta do botão Ver detalhes (sessão, sem custo de template). Só texto.\n'
    for c, d, h, p, pub, t in sorted(API + EXTRA_API, key=lambda x: x[2]):
        a += f'\n## {h} · {p}\n\nPúblico: {pub}.\n\n```\n{t}\n```\n'
    open(os.path.join(RAIZ, 'copy/api/dia1.md'), 'w').write(a)
    for c, d, h, p, pub, assunto, selo, titulo, pars, botao, cont in EMAIL:
        open(os.path.join(RAIZ, f'copy/email/html/dia1_{c.split("-",1)[1]}.html'), 'w').write(email_html(selo, titulo, pars, botao, cont))
    print('ok')
