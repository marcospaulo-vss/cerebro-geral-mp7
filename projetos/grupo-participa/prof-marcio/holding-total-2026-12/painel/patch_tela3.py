"""Abas próprias do HT34 (venda de ingresso, estrutura aprovada em 27/11): Visão geral de vendas, Fluxos, Meteóricos, Compradores e Evento.
O código fica em ht_tela.js e ht_tela.css e entra na tela única entre marcas; rodar de novo troca o bloco. O Seminário não muda.
Uso: python3 -I patch_tela3.py"""
import os, sys
D = os.path.dirname(os.path.abspath(__file__))
TELA = os.path.join(D, '../../../elaine/sem-07-2026-12/painel/tela.html')
s = open(TELA, encoding='utf8').read()
JA, JB, CA, CB = '/* HT34 abas: início */', '/* HT34 abas: fim */', '/* HT34 abas css: início */', '/* HT34 abas css: fim */'
for a, b in ((JA, JB), (CA, CB)):
    if a in s: s = s[:s.index(a)] + s[s.index(b) + len(b):]

def troca(a, b, n=1):
    global s
    if b in s and a not in s: return  # já trocado
    c = s.count(a)
    if c != n: sys.exit(f'esperava {n}x e achei {c}x: {a[:90]!r}')
    s = s.replace(a, b)

js = open(os.path.join(D, 'ht_tela.js'), encoding='utf8').read().strip()
css = open(os.path.join(D, 'ht_tela.css'), encoding='utf8').read().strip()
i = s.index('function aplicaPJ(){'); j = s.index('\n', i) + 1
s = s[:j] + JA + '\n' + js + '\n' + JB + '\n' + s[j:]
k = s.index('/* HT34 cores: início */') if '/* HT34 cores: início */' in s else s.index('</style>')
s = s[:k] + CA + '\n' + css + '\n' + CB + '\n' + s[k:]
# a barra de abas muda com o projeto
troca("if(t)t.textContent=p.side}", "if(t)t.textContent=p.side;poeNav()}")
# painel do HT nas abas novas
# visão geral do HT = a do Seminário (linha do tempo), com o funil de venda no lugar da jornada da API (pedido dele em 27/11)
troca("filtro(G)+jornada(G,d)", "filtro(G)+(PROJ=='ht34'?caixa('Funil da venda de ingressos','da página ao check-in no Óbvio',htFunil(HT(G))):jornada(G,d))")
# cores: as do Seminário também no HT (ele não gostou das cores do HT, 27/11); fica só o logo do HT
troca("antes:'VENDA DE INGRESSOS',cl:'pj-ht'", "antes:'VENDA DE INGRESSOS',cl:''")
troca("aba=='agenda'?seg('agenda',[['cal','Calendário'],['dia','Diário de disparos']]):''", "aba=='agenda'?seg('agenda',[['cal','Calendário'],['dia','Diário de disparos']]):''")
# abrir na hora: guarda os dados de cada projeto e já busca os outros enquanto a tela de projetos está aberta
troca("D=j;aplicaOV();", "D=j;CACHE[u0]=j;aplicaOV();")
troca("if(u0==URL_D&&j.api){FX=j;", "if(j.api)FXC[u0]=j;if(u0==URL_D&&j.api){FX=j;")
troca("aba='geral';$('m').innerHTML='<div class=\"vz\" style=\"margin:40px\">Carregando o '+E(PJ().nome)+'.</div>';busca1()}", "aba='geral';D=CACHE[URL_D]||null;FX=FXC[URL_D]||null;if(D)aplicaOV();else $('m').innerHTML='<div class=\"vz\" style=\"margin:40px\">Carregando o '+E(PJ().nome)+'.</div>';busca1()}")
troca("function hub(", "function hub(){preBusca();return hub0.apply(this,arguments)}function hub0(")
troca("if(T||k)busca();else{acesso('entrar');busca()}})();", "if(T||k){preBusca();busca()}else{acesso('entrar');busca()}})();")
troca("var y=window.scrollY;$('m').innerHTML=o;", "if(PROJ=='ht34'){if(aba=='flux')o+=htFluxos(G);if(aba=='mete')o+=htMete(G);if(aba=='comp')o+=htComp(G);if(aba=='evt')o+=htEvt(G)}var y=window.scrollY;$('m').innerHTML=o;")
troca("G.liga,aba==", "G.liga,G.ht,aba==")
# aba API do HT = os fluxos (fluxograma em árvore, recuperação, compra), no mesmo desenho do onboarding do Seminário
troca("if(PROJ=='ht34')return '<div class=\"vz\">O onboarding por API do HT34 (confirmação da compra, grupo e formulário) aparece aqui quando o fluxo for montado. Prazo: 27/11 12h.</div>';", "if(PROJ=='ht34')return htFluxos(G);")
troca("seg('email',[['fluxo','Onboarding']", "seg('email',[['fluxo',PROJ=='ht34'?'Automação':'Onboarding']")
troca("if(aba=='email')o+=sub.email=='fluxo'?fluxoEmail(G):", "if(aba=='email')o+=sub.email=='fluxo'?(PROJ=='ht34'?htEmailAut(G):fluxoEmail(G)):")
troca("seg('api',[['onb','Onboarding']", "seg('api',[['onb',PROJ=='ht34'?'Automação':'Onboarding']")
# números dos cartões e botões do HT: da planilha FLUXO DA ISCA (aba RESUMO)
troca("function pc(d,c){return d.pecas.filter(", "function pc(d,c){if(PROJ=='ht34'){var mm=((d0()||{}).isca||{}).msgs||{},ff=FX&&FX.api&&FX.api[c]||{},nn=(ff.soma||[c]).reduce(function(a,k){return a+(mm[k]||0)},0);return {env:nn,ent:null,lid:null,cli:null,fal:null,pen:0,custo:0,mot:[]}}return d.pecas.filter(")
troca("function nb(b,d){return{", "function nb(b,d){if(PROJ=='ht34')return (((d0()||{}).isca||{}).botoes||{})[b]||0;return{")
troca("Q=function(a,b){return P(a,b)||'·'}", "Q=function(a,b){return a==null?'·':P(a,b)||'·'}")
# linha do tempo: no HT, cada dia mostra quantas mensagens tem (barra) e abre a lista do dia
troca("G.agenda.linhas.forEach(function(l){if(l.q)tem[l.q.slice(0,10)]=1});\nvar g=", "G.agenda.linhas.forEach(function(l){if(l.q)tem[l.q.slice(0,10)]=1});var NM={};if(PROJ=='ht34'){G.agenda.linhas.forEach(function(l){if(l.q){var kq=l.q.slice(0,10);NM[kq]=(NM[kq]||0)+1}});mx=Math.max.apply(0,dias.map(function(x){return NM[x]||0}).concat([1]))}\nvar g=")
troca("var cx=(i+.5)*st,n=0,", "var cx=(i+.5)*st,n=PROJ=='ht34'?(NM[x]||0):0,")
troca("+F(n)+' inscritos</title>", "+F(n)+(PROJ=='ht34'?(n==1?' mensagem':' mensagens'):' inscritos')+'</title>")
# na lista do dia, tocar numa mensagem do HT abre a peça no canal (o HT não tem a aba Aprovação)
troca("'<button data-jp=\"'+E(l.cod)+'\" data-jc=\"'+E(l.canal)+'\" data-je=\"'+E(l.etapa)+'\"><time>", "'<button data-jp=\"'+E(l.cod)+'\" data-jc=\"'+E(l.canal)+'\" data-je=\"'+E(l.etapa)+'\" data-jl=\"'+E(l.linha)+'\"><time>")
troca("else{fechaJ();aba='apro';", "else if(PROJ=='ht34'){fechaJ();abreNo('peca|'+a.jc+'|'+a.jl)}else{fechaJ();aba='apro';")
open(TELA, 'w', encoding='utf8').write(s)
print('abas do HT34 na tela')

# estratégia nova (27/11): um Meteórico só e a oferta nos grupos; fases e datas do HT vêm do plano.py
import json, re
sys.path.insert(0, D); import plano
s = open(TELA, encoding='utf8').read()
s, k1 = re.subn(r"var PAST_SEM=PAST,HT_FASES=\[.*?\];\n", lambda m: "var PAST_SEM=PAST,HT_FASES=" + json.dumps(plano.FASES, ensure_ascii=False) + ";\n", s, count=1)
s, k2 = re.subn(r"EV:\{'2026-12-03':'meteórico'[^}]*\}", "EV:{'2026-11-27':'oferta','2026-12-07':'meteórico','2026-12-10':'bônus','2026-12-14':'meteórico','2026-12-18':'imersão','2026-12-19':'imersão','2026-12-20':'imersão'}", s, count=1)
s, k3 = re.subn(r"SM:\[\['Venda e Meteóricos','23/11','15/12'\]", "SM:[['Oferta e Meteórico','23/11','15/12']", s, count=1)
s = s.replace("fase0:'M1',lg:'%%HT%%'", "fase0:'OFERTA',lg:'%%HT%%'")
if not (k1 and (k2 or "'2026-11-27':'oferta'" in s)): sys.exit('não achei HT_FASES ou EV do HT')
open(TELA, 'w', encoding='utf8').write(s)
print('fases do HT atualizadas')
