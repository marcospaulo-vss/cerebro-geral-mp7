"""HTMLs dos e-mails da Live 2 (28/10) do PB, no modelo do gera-email-aquecimento.py (mesmas funções email e botao).
Dra. Elaine em primeira pessoa, citando só quem participa (Ana Vieira, 28/10). Copy em aquecimento/2026-10-28-live-2.md.
é hoje e falta 1 hora: no grupo → live · fora VIP → grupo VIP · fora GERAL → grupo GERAL. Ao vivo: todos → live.
Uso: python3 -I gera-email-live2.py <pasta-de-saida>"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
ns = {'sys': type('S', (), {'argv': ['', sys.argv[1]]})}
exec(open(os.path.join(AQUI, 'gera-email-aquecimento.py')).read().split('agenda = ')[0], ns)
email, botao, P, out = ns['email'], ns['botao'], ns['P'], sys.argv[1]
LIVE = 'https://www.youtube.com/watch?v=c_mM1GfBEcg'
GRUPO = {'mql': 'https://sndflw.com/i/patrimonio-brasil', 'geral': 'https://sndflw.com/i/leLpKuo5JJnax63biG07'}
TEMA = 'Como falar de herança com a família sem virar briga?'
N3 = 'a Deyse Engel Brandt, o Anthony Sodré e o Renan Martins'
p = lambda t: f'<p style="{P}">{t}</p>'

hoje_live = (p('Olá, %FIRSTNAME%,') + p('Toda família tem uma conversa que fica para depois: o que acontece com o patrimônio quando os pais não estiverem mais aqui.') +
             p('E quase sempre a primeira dúvida é a mesma: "como eu falo disso com o meu marido, a minha esposa, os meus filhos, sem virar briga?"') +
             p(f'Hoje, às 19h30 (horário de Brasília), nós estaremos ao vivo na live do Patrimônio Brasil com {N3}, para falar exatamente disso.') +
             p('Se puder, assista com quem decide junto com você.') + botao(LIVE, 'ASSISTIR À LIVE') +
             p('P.S.: Esta é a segunda das quatro lives antes do Seminário Patrimônio Brasil, em 9, 10 e 11 de novembro.'))
hoje_grupo = lambda g: (p('Olá, %FIRSTNAME%,') + p(f'Hoje, às 19h30 (horário de Brasília), nós estaremos ao vivo na live do Patrimônio Brasil com {N3}. O tema: <b>{TEMA}</b>') +
             p('Antes disso, um ponto da sua inscrição: <b>o seu acesso ao grupo de participantes ainda está pendente.</b>') +
             p('É no grupo que os participantes recebem os avisos e os materiais de cada encontro, até as aulas do seminário, em 9, 10 e 11 de novembro. Leva poucos segundos.') +
             botao(GRUPO[g], 'CONCLUIR MEU ACESSO AO GRUPO'))
hora_live = (p('%FIRSTNAME%, daqui a 1 hora nós estaremos ao vivo.') + p(f'<b>19h30 (horário de Brasília):</b> {TEMA}') +
             p(f'Com {N3}. Se puder, chame para assistir quem decide junto com você.') + botao(LIVE, 'ASSISTIR À LIVE'))
hora_grupo = lambda g: (p(f'%FIRSTNAME%, falta 1 hora para a live do Patrimônio Brasil com {N3}, às 19h30 (horário de Brasília).') +
             p('O seu acesso ao grupo de participantes ainda não foi concluído. Faltam poucos dias para as aulas de 9, 10 e 11 de novembro, e é pelo grupo que os participantes recebem os avisos e os materiais de cada encontro.') +
             botao(GRUPO[g], 'CONCLUIR MEU ACESSO AO GRUPO'))
aovivo = (p(f'%FIRSTNAME%, começou. Nós estamos ao vivo agora com {N3}.') + p(f'<b>Tema:</b> {TEMA}') + botao(LIVE, 'ENTRAR NA LIVE AGORA') +
          p(f'Se o botão não abrir, copie este link: {LIVE}'))
pecas = {
 'l2_e3_live': email('É hoje', 'A conversa que toda família adia.', 'pb_aq_live2_hoje_conv2.jpg', 'LIVE 2 · HOJE, 19H30', 'Como falar de herança sem virar briga', hoje_live),
 'l2_e3_grupo_mql': email('É hoje', 'Hoje, 19h30: como falar de herança sem virar briga.', 'pb_aq_live2_hoje_conv2.jpg', 'LIVE 2 · HOJE, 19H30', 'O seu acesso ao grupo está pendente', hoje_grupo('mql')),
 'l2_e3_grupo_geral': email('É hoje', 'Hoje, 19h30: como falar de herança sem virar briga.', 'pb_aq_live2_hoje_conv2.jpg', 'LIVE 2 · HOJE, 19H30', 'O seu acesso ao grupo está pendente', hoje_grupo('geral')),
 'l2_e4_live': email('Falta 1 hora', 'Às 19h30, ao vivo no YouTube.', 'pb_aq_live2_1hora_conv2.jpg', 'FALTA 1 HORA', 'Às 19h30, ao vivo no YouTube', hora_live),
 'l2_e4_grupo_mql': email('Falta 1 hora', 'Live às 19h30 com Deyse Engel Brandt, Anthony Sodré e Renan Martins.', 'pb_aq_live2_1hora_conv2.jpg', 'FALTA 1 HORA', 'O seu acesso ao grupo ainda não foi concluído', hora_grupo('mql')),
 'l2_e4_grupo_geral': email('Falta 1 hora', 'Live às 19h30 com Deyse Engel Brandt, Anthony Sodré e Renan Martins.', 'pb_aq_live2_1hora_conv2.jpg', 'FALTA 1 HORA', 'O seu acesso ao grupo ainda não foi concluído', hora_grupo('geral')),
 'l2_e5_aovivo': email('Ao vivo agora', 'Estamos ao vivo agora, no YouTube.', 'pb_aq_live2_aovivo_conv2.jpg', 'AO VIVO AGORA', 'Começou: estamos ao vivo', aovivo),
}
for nome, html in pecas.items():
    open(os.path.join(out, nome + '.html'), 'w').write(html); print(nome)
