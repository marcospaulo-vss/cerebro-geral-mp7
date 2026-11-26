"""Deixa a tela do sistema (tela.html do Seminário, que é a tela única) pronta para mais de um projeto: Seminário (sem-07) e HT34 (ht34).
Cada troca confere que o trecho aparece o número certo de vezes; se não, para sem gravar nada. Rodar uma vez: python3 -I patch_tela.py
O Seminário continua igual: os valores dele viram a entrada 'sem-07' de PJS."""
import json, os, sys
D = os.path.dirname(os.path.abspath(__file__))
TELA = os.path.join(D, '../../../elaine/sem-07-2026-12/painel/tela.html')
sys.path.insert(0, D); import plano
s = open(TELA, encoding='utf8').read()
if 'var PJS=' in s: sys.exit('a tela já tem PJS: nada a fazer')

def troca(a, b, n=1):
    global s
    c = s.count(a)
    if c != n: sys.exit(f'esperava {n}x e achei {c}x: {a[:90]!r}')
    s = s.replace(a, b)

FASES = json.dumps(plano.FASES, ensure_ascii=False)
PJS = ("var PAST_SEM=PAST,HT_FASES=" + FASES + ";\n"
       "var PJS={'sem-07':{d:'-dados',nome:'Seminário',ev:'2026-12-07',fim:'2026-12-11',cd:'2026-12-07T23:00:00Z',dt:'07 a 09/12, 19h30',enc:'1º encontro',"
       "EV:{'2026-12-07':'encontro','2026-12-08':'encontro','2026-12-09':'encontro'},SM:[['Aquecimento','23/11','29/11'],['Captação e contagem','30/11','06/12'],['Seminário e carrinho','07/12','13/12']],"
       "PAST:PAST_SEM,ini:'2026-11-23',fase0:'CPL 1',lg:'%%SEMH%%',alt:'Seminário de Estruturação Patrimonial',side:'07 a 09/12 · 19h30',antes:'ANTES DO SEMINÁRIO',cl:''},"
       "'ht34':{d:'-dados-ht34',nome:'HT34',ev:'2026-12-18',fim:'2026-12-20',cd:'2026-12-18T13:00:00Z',dt:'18 a 20/12, 10h',enc:'1º dia',"
       "EV:{'2026-12-03':'meteórico','2026-12-10':'meteórico','2026-12-15':'meteórico','2026-12-18':'imersão','2026-12-19':'imersão','2026-12-20':'imersão'},SM:[['Venda e Meteóricos','23/11','15/12'],['Ativação','16/12','17/12'],['Imersão e pitch','18/12','20/12']],"
       "PAST:HT_FASES,ini:'2026-11-23',fase0:'M1',lg:'%%HT%%',alt:'Holding Total',side:'HT34 · 18 a 20/12 · 10h',antes:'VENDA DE INGRESSOS',cl:'pj-ht'}};\n"
       "function PJ(){return PJS[PROJ]||PJS['sem-07']}\n"
       "function aplicaPJ(){var p=PJ();URL_D=RAIZ+p.d;PAST=p.PAST;document.body.classList.toggle('pj-ht',p.cl=='pj-ht');var l=$('pjlg'),t=$('pjdt');if(l){l.src=p.lg;l.alt=p.alt}if(t)t.textContent=p.side}\n")

# barra lateral: logo e datas do projeto
troca('<img src="%%SEMH%%" alt="Seminário de Estruturação Patrimonial"><span>07 a 09/12 · 19h30</span>',
      '<img id="pjlg" src="%%SEMH%%" alt="Seminário de Estruturação Patrimonial"><span id="pjdt">07 a 09/12 · 19h30</span>')
# PJS logo depois da lista de pastas do Seminário
troca("['CPL 5','CPL 5 · 11/12']];\n", "['CPL 5','CPL 5 · 11/12']];\n" + PJS)
# datas do topo, contagem e rodapé da barra
troca("ini=(G.metas||{}).ini||'2026-11-23',ev='2026-12-07'", "ini=(G.metas||{}).ini||PJ().ini,ev=PJ().ev")
troca("for(;t0<=D1('2026-12-11');t0+=864e5)", "for(;t0<=D1(PJ().fim);t0+=864e5)")
troca("Date.parse('2026-12-07T23:00:00Z')-Date.now()", "Date.parse(PJ().cd)-Date.now()")
troca("Math.round((Date.parse('2026-12-07T12:00:00Z')-Date.parse(G.agora.slice(0,10)+'T12:00:00Z'))/864e5)", "Math.round((Date.parse(PJ().ev+'T12:00:00Z')-Date.parse(G.agora.slice(0,10)+'T12:00:00Z'))/864e5)")
troca("(ft==1?'dia':'dias')+' para o 1º encontro</span>'", "(ft==1?'dia':'dias')+' para o '+PJ().enc+'</span>'")
troca("<span>07 a 09/12, 19h30</", "<span>'+PJ().dt+'</")
troca("+' para o<br>1º encontro':falta==0?'é o 1º encontro'", "+' para o<br>'+PJ().enc:falta==0?'é o '+PJ().enc")
# agenda, conteúdo e pastas
troca("var EV={'2026-12-07':'encontro','2026-12-08':'encontro','2026-12-09':'encontro'};", "var EV=PJ().EV;")
troca("SM=[['Aquecimento','23/11','29/11'],['Captação e contagem','30/11','06/12'],['Seminário e carrinho','07/12','13/12']]", "SM=PJ().SM")
troca("(dia<'2026-12-07'?' Para marcar, preencha uma linha da seção ANTES DO SEMINÁRIO na aba", "(dia<PJ().ev?' Para marcar, preencha uma linha da seção '+PJ().antes+' na aba")
troca("return f?f[0]:'CPL 1'}", "return f?f[0]:PJ().fase0}")
troca("function fases(G,c){", "function fases(G,c){if(PROJ=='ht34')return PAST.filter(function(p){return !c||G.agenda.linhas.some(function(l){return l.canal==c&&l.etapa==p[0]})});")
troca("function faseC(e){return ", "function faseC(e){return /^M\\d$/.test(e)||/^DIA /.test(e)?'bom':/ATIVA|CONFIRM/.test(e)?'atencao':/ISCA|INDICA/.test(e)?'azul':")
# nomes que diziam "Seminário" fixo
troca("<span>Gasto deste Seminário <b>", "<span>Gasto deste '+PJ().nome+' <b>")
troca("caixa('Verba do Seminário'", "caixa('Verba do '+PJ().nome")
troca("caixa('Grupos do Seminário'", "caixa('Grupos do '+PJ().nome")
troca(":'Grupos do Seminário',", ":'Grupos do '+PJ().nome,")
troca("E(g?g.n:'Grupo do Seminário')", "E(g?g.n:'Grupo do '+PJ().nome)")
troca("<span>quem se inscreveu neste Seminário</span>", "<span>quem está neste '+PJ().nome+'</span>")
troca("'dados deste Seminário'", "'dados deste '+PJ().nome", 2)
# o fluxo de e-mail desenhado é o do Seminário
troca("function fluxoEmail(G){", "function fluxoEmail(G){if(PROJ=='ht34')return '<div class=\"vz\">O fluxo de e-mail do HT34 aparece aqui quando a confirmação de compra for montada no AC.</div>';")
# tela inicial: o HT34 abre o painel; dados certos para cada projeto
troca("ht33:['ht','Holding Total','Novembro de 2026']};", "ht33:['ht','Holding Total','Novembro de 2026'],ht34:['ht','Holding Total','Dezembro de 2026']};")
troca("if(p.id=='sem-07'){entraProj('sem-07');return}", "if(PJS[p.id]){entraProj(p.id);return}")
troca("function entraProj(id){PROJ=id;", "function entraProj(id){var u0=URL_D;PROJ=id;aplicaPJ();if(u0!=URL_D){D=null;X=null;FX=null;GR=null;assin='';fSel='';cSel='';selD='';dia='';gT=0;aba='geral';$('m').innerHTML='<div class=\"vz\" style=\"margin:40px\">Carregando o '+E(PJ().nome)+'.</div>';busca1()}")
troca("var velho=0;function busca1(){return pega({}).then(function(j){", "var velho=0;function busca1(){var u0=URL_D;return pega({}).then(function(j){if(u0!=URL_D)return;")
troca("function desenhoBusca(){pega({fluxo:'1'}).then(function(j){if(j.api){", "function desenhoBusca(){var u0=URL_D;pega({fluxo:'1'}).then(function(j){if(u0==URL_D&&j.api){")
troca("pega({grupos:'1'}).then(function(j){if(j.grupos){", "var u0=URL_D;pega({grupos:'1'}).then(function(j){if(u0==URL_D&&j.grupos){")
troca("T=m[1];PROJ=m[2]||''}", "T=m[1];PROJ=PJS[m[2]]?m[2]:'';aplicaPJ()}")
# cores do HT (concepção, seção 1: noite, grafite, papel, kraft, laranja e brasa)
troca("</style></head><body>", "\n/* HT34: identidade do Holding Total */\n"
      "body.pj-ht{--plano:#0c0b0a;--sup:#1b1917;--sup2:#221f1c;--sup3:#2c2824;--linha:#332e29;--base:#4a423a;--txt:#ede6d8;--txt2:#cfc6b6;--mudo:#9a8f7f;--lar:#fb7d04;--lar2:#c4a073;--mar:#a34708;--so:0 26px 60px -34px rgba(251,125,4,.6);--so2:0 30px 80px -24px rgba(251,125,4,.75)}"
      "body.pj-ht .tr{background:#100e0c}body.pj-ht .mc img{max-height:54px;width:auto}\n</style></head><body>")

open(TELA, 'w', encoding='utf8').write(s)
print('tela pronta para sem-07 e ht34')
