"""Monta o previas.json (entrada do gera-previa.js) a partir do manifesto da régua e das copies em .md:
texto já preenchido como o lead recebe (nome de exemplo Maria), botões, arte e horário de cada peça.
Uso: python3 -I monta-previas.py <pasta-do-projeto> <manifesto.json> <pasta-das-artes> <previas.json>"""
import json, os, re, sys
raiz, man, artes, saida = sys.argv[1:]
pecas = json.load(open(man))
NOME = 'Maria'
SAIR = 'Para parar de receber, aperte Sair'
CPL = {
 '1': dict(dia='segunda, 09/11', ord='primeira aula', tema='Será que a sua família precisa de estruturação patrimonial?',
           resumo='o que o inventário cobra de uma família, em dinheiro, em tempo e em briga, e como saber se a sua está exposta',
           andamento='Ainda vem a parte em que eu mostro como saber se a sua família está exposta.'),
 '2': dict(dia='terça, 10/11', ord='segunda aula', tema='Como evitar o inventário e proteger o que a sua família construiu',
           resumo='os caminhos para a família não passar pelo inventário e quando cada um faz sentido; durante a aula, a calculadora O Número é liberada no app',
           andamento='A calculadora O Número é liberada durante a aula, no app.'),
 '3': dict(dia='quarta, 11/11', ord='terceira aula', tema='A ferramenta que protege o seu patrimônio de vez',
           resumo='a ferramenta, passo a passo, e o próximo passo para quem quiser aplicar na própria família',
           andamento='No fim da aula, eu apresento o próximo passo para quem quiser aplicar na própria família.'),
}
LIVES = {'1': ('hoje, segunda, 26/10', 'Como a reeleição do presidente Lula vai afetar o patrimônio da sua família?'),
         '2': ('hoje, quarta, 28/10', 'Como falar de herança com a família sem virar briga?'),
         '3': ('hoje, segunda, 02/11', 'Testamento, doação ou seguro de vida evitam o inventário?'),
         '4': ('hoje, quarta, 04/11', 'Como a reforma tributária muda o imposto que seus filhos vão pagar?')}
AQ_LIVE = 'Lembrete da sua inscrição: {{1}}, a transmissão de {{2}} do Seminário Patrimônio Brasil começa às 19h30 (horário de Brasília), ao vivo no YouTube. Tema: "{{3}}". O acesso está no botão abaixo.'
AQ_AGENDA = 'Atualização da sua inscrição: {{1}}, antes das aulas do Seminário Patrimônio Brasil, em 09, 10 e 11/11, acontecem 4 lives no YouTube, sempre às 19h30 (horário de Brasília). A primeira é hoje, 26/10, com o tema "Como a reeleição do presidente Lula vai afetar o patrimônio da sua família?". As datas e os temas de todas estão no botão abaixo.'

def arte(nome): return os.path.join(artes, nome + '.jpg') if nome else None
def citacoes(md):  # blocos de citação (>) do documento, na ordem
    blocos, atual = [], []
    for l in md.split('\n'):
        if l.startswith('>'): atual.append(l[1:].lstrip() if l != '>' else '')
        elif atual: blocos.append('\n'.join(atual)); atual = []
    if atual: blocos.append('\n'.join(atual))
    return blocos
def campo(md, nome):
    m = re.search(r'\*\*' + nome + r':\*\*\s*(.+)', md); return m.group(1).strip() if m else ''
def preenche(t, vals):
    for i, v in enumerate(vals, start=1): t = t.replace('{{%d}}' % i, v)
    return t

prev = []
for p in pecas:
    cod, canal = p['codigo'], p['canal']
    md = open(os.path.join(raiz, p['arquivo'])).read() if p['fase'] != 'Aquecimento' else p['corpo']
    hora = p['hora'] if re.match(r'\d', p['hora'] or '') else '09:00'
    hora = hora.replace('h', ':').ljust(5, '0') if re.match(r'^\d{1,2}h(\d\d)?$', hora) else hora
    hora = re.sub(r'^(\d):', r'0\1:', hora)
    d = dict(id=cod.lower(), hora=hora)
    m = re.match(r'CPL(\d)-(API|EMAIL|GRUPO)-(\d\dG?)', cod)
    if m:
        n, c, k = m.groups(); v = CPL[n]
        if c == 'API':
            tpl = citacoes(md)[0].split('\n')[0]
            vals = {'01': [NOME, v['dia'], v['ord'], v['tema']], '01G': [NOME, v['dia'], v['ord']], '02': [NOME, v['resumo']],
                    '03': [NOME, v['ord'], v['tema']], '04': [NOME, v['ord'], v['tema']], '05': [NOME, v['andamento']]}[k]
            img = {'01': 'hoje', '01G': 'hoje', '02': 'tema', '03': '1hora', '04': 'aovivo', '05': 'andamento'}[k]
            bt = re.search(r'\[([^\]]+)\] \[Sair\]', md).group(1)
            d.update(tipo='api', texto=preenche(tpl, vals), rodape=SAIR, img=arte(f'pb_cpl{n}_{img}'), botoes=[{'t': bt, 'tipo': 'url'}, {'t': 'Sair', 'tipo': 'reply'}])
        elif c == 'EMAIL':
            img = {'01': 'hoje', '02': '1hora', '03': 'aovivo', '04': 'amanha' if n != '3' else 'carrinho'}[k]
            d.update(tipo='email', texto=citacoes(md)[0], assunto=campo(md, 'Assunto').replace('%FIRSTNAME%', NOME),
                     pre=campo(md, 'Pré-cabeçalho'), img=arte(f'pb_cpl{n}_{img}'))
            d['texto'] = d['texto'].replace('%FIRSTNAME%', NOME)
        else:
            if k == '00':
                d.update(tipo='descricao', grupo=campo(md, 'Nome do grupo').split(' [')[0], texto=citacoes(md)[0])
            else:
                img = {'01': 'hoje', '02': 'hoje', '03': None, '04': '1hora', '05': 'aovivo', '06': 'carrinho' if n == '3' else None}[k]
                d.update(tipo='grupo', grupo='Patrimônio Brasil | MQL 01', texto=citacoes(md)[0], img=arte(f'pb_cpl{n}_{img}') if img else None)
    else:  # aquecimento
        live = (re.search(r'LIVE(\d)', cod) or [None, '1'])[1]
        if canal == 'API':
            if cod == 'AQ-LIVE1-A1': texto, img, bt = preenche(AQ_AGENDA, [NOME]), 'pb_aq_agenda_escura_live1', 'Quero assistir'
            else:
                texto = preenche(AQ_LIVE, [NOME, *LIVES[live]]); bt = 'Assistir à live'
                img = 'pb_aq_live1_hoje' if live == '1' else f'pb_aq_agenda_escura_live{live}'
            d.update(tipo='api', texto=texto, rodape=SAIR, img=arte(img), botoes=[{'t': bt, 'tipo': 'url'}, {'t': 'Sair', 'tipo': 'reply'}])
        elif canal == 'E-mail':
            e = int(re.search(r'-E(\d)', cod).group(1))
            if live == '1': img = {1: 'pb_aq_agenda_escura_live1', 2: 'pb_aq_live1_1hora', 3: 'pb_aq_live1_aovivo'}[e]
            else: img = f'pb_aq_live{live}_' + ('hoje' if e % 2 else '1hora')
            d.update(tipo='email', texto=citacoes(md)[0].replace('%FIRSTNAME%', NOME), assunto=campo(md, 'Assunto').replace('%FIRSTNAME%', NOME),
                     pre=campo(md, 'Pré-cabeçalho'), img=arte(img))
        elif cod == 'AQ-G-DESCRICAO':
            d.update(tipo='descricao', grupo='Patrimônio Brasil | MQL 01', texto=citacoes(md)[0])
        else:
            d.update(tipo='grupo', grupo='Patrimônio Brasil | MQL 01', texto=citacoes(md)[0], img=arte('pb_aq_agenda_escura_live1'))
    prev.append(d)
json.dump(prev, open(saida, 'w'), ensure_ascii=False, indent=1)
print(len(prev), 'prévias')
