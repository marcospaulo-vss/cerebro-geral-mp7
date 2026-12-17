"""tipo: script · atualizado: 2026-12-17
Régua completa da Imersão HT34 (18 a 20/12) nos grupos (#2/#6 pelo 0541 e grupo do Método Perfeito) e na API (todos os compradores,
sócios e compradores do Método Perfeito). Pedido do Marcos 17/12 ~14h30: pré, durante e pós; mensagens do que vai ser falado; pausa para
o almoço e volta prontas para ele mandar a hora ("eu vou falar: começamos o almoço"); nome do grupo mudando; NADA de pitch (ele manda).
Horários do cronograma oficial (planilha 1PqAw6t9…, abas DIA 1/2/3). Modo AGENDA = sai no horário; COMANDO = arte e texto prontos,
sai quando ele avisar. Sem horário relativo em nome ou copy. Uso: python3 -I evento_regua.py --json (imprime a régua)"""
import json, sys
RODAPE = '\n\n👉 Entre agora: {LINK}\nPrimeiro acesso: e-mail da sua compra e senha *12345678*.\n\nProf. Marcio'
def tema(cod, dia, hora, titulo, sub, copy, fs=92, linha=560):
    return dict(cod=cod, dia=dia, hora=hora, canal='GRUPO', modo='AGENDA', peca='Tema · ' + titulo.replace('*', ''),
                arte=dict(cena='tema', seg=6, dia='DIA ' + {'18/12': '1', '19/12': '2', '20/12': '3'}[dia], titulo=titulo, sub=sub, fs=fs, linha=linha),
                copy='Agora, ao vivo: ' + copy + RODAPE)
def acao(cod, dia, hora, nome, modo='AGENDA'):
    return dict(cod=cod, dia=dia, hora=hora, canal='GRUPO', modo=modo, peca='AÇÃO · trocar nome: ' + nome, arte=None, copy=nome)
def api(cod, dia, hora, tpl, modo='AGENDA', obs=''):
    return dict(cod=cod, dia=dia, hora=hora, canal='API', modo=modo, peca='API · ' + tpl + (' · ' + obs if obs else ''), arte=None, copy=tpl)
def g(cod, dia, hora, peca, arte, copy, modo='AGENDA'):
    return dict(cod=cod, dia=dia, hora=hora, canal='GRUPO', modo=modo, peca=peca, arte=arte, copy=copy)
AV = lambda chip, grande, sub, botao='ENTRE AGORA', cor='#ff3b30', fs=150, sTop=520: dict(cena='aovivo', seg=5.5, chip=chip, grande=grande, sub=sub, botao=botao, cor=cor, fs=fs, sTop=sTop)
LAR = '#ff7a1a'
R = [
 # ---------- DIA 1 · 18/12 (cronômetro 9h, começa 10h, almoço 12h08, encerramento 19h58) ----------
 acao('g-d1-n1', '18/12', '07:03', 'Holding Total · Dia 1'),
 api('api-d1-01', '18/12', '08:03', 'ht34_live_hoje'),
 g('g-d1-sala', '18/12', '09:03', 'A sala está aberta', AV('SALA ABERTA', 'Entre já', 'A Imersão começa às 10h', cor=LAR, fs=170),
   'A sala do Holding Total já está aberta. Começamos às 10h.\n\nEntre agora e chegue com calma: separe uma folha com dois lados, "Dúvidas" e "Insights". Você vai usar nos três dias.' + RODAPE),
 acao('g-d1-n2', '18/12', '09:51', 'Holding Total · estamos ao vivo'),
 g('g-d1-on', '18/12', '09:57', 'Começou · Dia 1', AV('AO VIVO', 'Começou', 'O primeiro dia está no ar', fs=190),
   'Começou! O primeiro dia do Holding Total está no ar.\n\nHoje é a base de tudo: o que é uma holding de verdade, quem paga por ela e como montar do jeito certo.' + RODAPE),
 api('api-d1-02', '18/12', '09:57', 'ht34_live_comecou'),
 api('api-d1-03', '18/12', '11:03', 'ht34_live_andamento'),
 tema('g-d1-t1', '18/12', '10:57', 'Os *7 clientes* que pagam por holding', 'Quem tem um imóvel é um possível cliente seu',
      'os 7 tipos de cliente que pagam por uma holding familiar.\n\nTodo mundo que tem pelo menos um imóvel no Brasil é um possível cliente seu. Agora você vai ver por quê.'),
 g('g-d1-almoco', '18/12', '12:08', 'Pausa para o almoço (ele avisa)', AV('PAUSA', 'Almoço', 'Voltamos com a sessão extra de dúvidas', botao=None, cor=LAR, fs=180),
   'Pausa para o almoço.\n\nNa volta tem sessão extra de dúvidas ao vivo, e depois eu entro nas 3 fases de uma holding. Aproveite para revisar as suas anotações.\n\nProf. Marcio', 'COMANDO'),
 acao('g-d1-n3', '18/12', '12:08', 'Holding Total · pausa para o almoço', 'COMANDO'),
 g('g-d1-volta', '18/12', '13:08', 'Voltamos (ele avisa)', AV('AO VIVO', 'Voltamos', 'Sessão extra de dúvidas no ar', fs=180),
   'Voltamos! A sessão extra de dúvidas está no ar.\n\nEntre agora para não perder a parte da tarde.' + RODAPE, 'COMANDO'),
 acao('g-d1-n4', '18/12', '13:08', 'Holding Total · estamos ao vivo', 'COMANDO'),
 api('api-d1-04', '18/12', '13:09', 'ht34_live_retorno', 'COMANDO', 'junto da volta do almoço'),
 tema('g-d1-t2', '18/12', '13:27', 'As *3 fases* de uma holding', 'Criar, passar os bens, proteger a família',
      'as 3 fases de uma holding, da criação da empresa à proteção da família.\n\nHolding familiar é um sistema, e não uma empresa.'),
 tema('g-d1-t3', '18/12', '14:42', 'Os bens na holding *sem ITBI*', 'E pelo valor da declaração de IR',
      'como passar os bens para a holding sem ITBI e pelo valor da declaração de imposto de renda.'),
 api('api-d1-05', '18/12', '15:27', 'ht34_live_andamento'),
 tema('g-d1-t4', '18/12', '16:15', 'As cláusulas que *protegem* a família', 'Quem manda, quem fica com o quê',
      'as cláusulas que protegem o patrimônio da família e o acordo entre os sócios: quem manda, quem fica com o quê e como alguém sai.', fs=78),
 tema('g-d1-t5', '18/12', '17:42', 'Por que a holding sai *mais barata*', 'Do que deixar tudo para o inventário',
      'por que a holding sai muito mais barata para o cliente do que deixar tudo para o inventário.'),
 tema('g-d1-t6', '18/12', '18:36', '*2%* de imposto, e não 8%', 'O estado certo para a holding',
      'como escolher o estado certo e pagar 2% de imposto em vez de 8%.\n\nÉ a parte das técnicas avançadas, a que faz o cliente dizer "eu quero".', fs=96),
 g('g-d1-fim', '18/12', '19:58', 'Encerramento do Dia 1 (ele avisa)', AV('DIA 1', 'Encerrado', 'Amanhã, às 10h, tem mais', botao=None, cor='#3ccf8e', fs=170),
   'Encerramos o primeiro dia. Obrigado por cada pergunta e cada insight no chat.\n\nAmanhã, a sala abre às 8h30, às 9h30 tem sessão extra de dúvidas e às 10h começamos: casos especiais, holding rural e de investimentos, e como ter clientes.\n\nProf. Marcio', 'COMANDO'),
 api('api-d1-06', '18/12', '20:57', 'ht34_live_amanha'),
 acao('g-d1-n5', '18/12', '21:03', 'Holding Total · Dia 2'),
 # ---------- DIA 2 · 19/12 (cronômetro 8h30, dúvidas 9h31, conteúdo 10h, almoço 12h52, PITCH 17h04 a 18h34: nada) ----------
 g('g-d2-hoje', '19/12', '08:03', 'É hoje · Dia 2', dict(cena='dia', seg=6, data='SÁBADO · 19/12 · 10H', dia='DIA 2', titulo='Do contato ao *contrato*', itens=['Casos especiais', 'Holding rural e investimentos', 'Como ter clientes'], botao='ENTRE NA SALA'),
   'Bom dia! Hoje é o segundo dia do Holding Total.\n\nDe manhã, casos que pedem cuidado e holding rural e de investimentos. À tarde, como ter clientes e como entregar a holding com processo e IA.\n\nA sala abre às 8h30 e às 9h30 tem sessão extra de dúvidas.' + RODAPE),
 api('api-d2-01', '19/12', '08:03', 'ht34_live_hoje'),
 acao('g-d2-n1', '19/12', '09:27', 'Holding Total · estamos ao vivo'),
 g('g-d2-on', '19/12', '09:27', 'Começou · Dia 2', AV('AO VIVO', 'Dia 2', 'Começamos com a sessão extra de dúvidas', fs=190),
   'Começou o segundo dia! Abrimos com a sessão extra de dúvidas, ao vivo.' + RODAPE),
 api('api-d2-02', '19/12', '09:27', 'ht34_live_comecou'),
 tema('g-d2-t1', '19/12', '10:21', 'Casos que pedem *cuidado*', 'Com a Dra. Elaine Montenegro',
      'casos reais que pedem cuidado, com a Dra. Elaine Montenegro: casamento, filhos fora do casamento, filhos menores e divórcio.'),
 tema('g-d2-t2', '19/12', '11:21', 'Holding para quem tem *investimentos*', 'Mesmo sem nenhum imóvel',
      'holding para quem tem investimentos, mesmo sem ter imóvel. É um cliente que muita gente deixa passar.', fs=78),
 api('api-d2-03', '19/12', '11:21', 'ht34_live_andamento'),
 tema('g-d2-t3', '19/12', '12:09', 'Holding *rural*', 'A terra e a família do produtor',
      'holding rural, para proteger a terra e a família do produtor.', fs=110, linha=560),
 g('g-d2-almoco', '19/12', '12:52', 'Pausa para o almoço (ele avisa)', AV('PAUSA', 'Almoço', 'Voltamos com a sessão extra de dúvidas', botao=None, cor=LAR, fs=180),
   'Pausa para o almoço.\n\nNa volta tem sessão extra de dúvidas e, à tarde, a contabilidade da holding e como ter clientes.\n\nProf. Marcio', 'COMANDO'),
 acao('g-d2-n2', '19/12', '12:52', 'Holding Total · pausa para o almoço', 'COMANDO'),
 g('g-d2-volta', '19/12', '13:52', 'Voltamos (ele avisa)', AV('AO VIVO', 'Voltamos', 'Sessão extra de dúvidas no ar', fs=180),
   'Voltamos! A sessão extra de dúvidas está no ar.' + RODAPE, 'COMANDO'),
 acao('g-d2-n3', '19/12', '13:52', 'Holding Total · estamos ao vivo', 'COMANDO'),
 api('api-d2-04', '19/12', '13:53', 'ht34_live_retorno', 'COMANDO', 'junto da volta do almoço'),
 tema('g-d2-t4', '19/12', '14:21', 'A *contabilidade* da holding', 'O que o contador precisa saber',
      'a contabilidade da holding: o que o contador precisa saber e onde está a economia de imposto.'),
 tema('g-d2-t5', '19/12', '15:12', 'Como ter *clientes*', 'Do primeiro contato ao contrato',
      'como ter clientes.\n\nCaptar cliente é a coisa mais fácil do mundo. O difícil é fazer esse cliente te pagar.', fs=110, linha=560),
 api('api-d2-05', '19/12', '15:12', 'ht34_live_andamento'),
 tema('g-d2-t6', '19/12', '15:57', 'A holding entregue com *IA*', 'Da primeira reunião à minuta',
      'como entregar a holding com processo e IA, da primeira reunião à minuta. É assim que o cliente sabe exatamente quando tudo termina.'),
 tema('g-d2-t7', '19/12', '16:51', 'Finalmente do *lado certo*', 'Você advoga para quem tem a caneta',
      'por que, na holding, você finalmente está do lado certo.'),
 tema('g-d2-t8', '19/12', '18:48', 'Patrimônio *fora do país*', 'Com um especialista convidado',
      'patrimônio fora do país, com um especialista convidado.'),
 g('g-d2-fim', '19/12', '19:39', 'Encerramento do Dia 2 (ele avisa)', AV('DIA 2', 'Encerrado', 'Amanhã é o último dia', botao=None, cor='#3ccf8e', fs=170),
   'Encerramos o segundo dia.\n\nAmanhã é o último: a sala abre às 9h, às 9h30 tem sessão extra de dúvidas e às 10h começamos. É o dia de transformar a holding em negócio.\n\nProf. Marcio', 'COMANDO'),
 api('api-d2-06', '19/12', '19:57', 'ht34_live_amanha'),
 acao('g-d2-n4', '19/12', '21:03', 'Holding Total · Dia 3'),
 # ---------- DIA 3 · 20/12 (cronômetro 9h, dúvidas 9h30, conteúdo 10h, consultoria e repitch 10h25 a 12h30: nada; encerramento 13h30) ----------
 g('g-d3-hoje', '20/12', '08:03', 'É hoje · Dia 3', dict(cena='dia', seg=6, data='DOMINGO · 20/12 · 10H', dia='DIA 3', titulo='Último dia', itens=['Sessão extra de dúvidas', 'O negócio de holding', 'O seu plano de 2027'], botao='ENTRE NA SALA'),
   'Bom dia! Hoje é o último dia do Holding Total.\n\nA sala abre às 9h e às 9h30 tem sessão extra de dúvidas. Depois, como transformar a holding em negócio.' + RODAPE),
 api('api-d3-01', '20/12', '08:03', 'ht34_live_hoje'),
 acao('g-d3-n1', '20/12', '09:27', 'Holding Total · estamos ao vivo'),
 g('g-d3-on', '20/12', '09:27', 'Começou · Dia 3', AV('AO VIVO', 'Dia 3', 'O último dia começou', fs=190),
   'Começou o último dia! Abrimos com a sessão extra de dúvidas, ao vivo.' + RODAPE),
 api('api-d3-02', '20/12', '09:27', 'ht34_live_comecou'),
 api('api-d3-03', '20/12', '10:03', 'ht34_live_andamento'),
 tema('g-d3-t1', '20/12', '10:54', 'Holding como *negócio*', 'Com mentalidade de empresário',
      'como transformar a holding em um negócio, com mentalidade de empresário.\n\nEmpresário pobre, empresa rica.'),
 g('g-d3-fim', '20/12', '13:00', 'Encerramento da Imersão (ele avisa)', AV('HOLDING TOTAL', 'Obrigado', 'Foram três dias de método', botao=None, cor='#3ccf8e', fs=170),
   'Encerramos o Holding Total. Obrigado por esses três dias.\n\nHolding familiar é método, não é improviso. Agora é com você.\n\nProf. Marcio', 'COMANDO'),
]
if __name__ == '__main__' and '--json' in sys.argv: print(json.dumps(R, ensure_ascii=False, indent=1))
