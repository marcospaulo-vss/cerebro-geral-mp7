/* HT34 Disparos no modelo do Seminário (pedido do Marcos 18/12 11h: "tudo de mensageria dessa forma no sistema, Dia 1, Dia 2, Dia 3"):
   fases à esquerda (Véspera, Dia 1, Dia 2, Dia 3 e as anteriores), à direita o caminho de cartões ligados do dia (hora, peça, situação, números, custo).
   Reaproveita abaCanal/trilha/noPeca do Seminário: põe a data/hora (q) em cada linha, lê a situação igual ao resto do HT34
   (ENVIADO 10:01 = enviado; agendado com horário já passado = saiu pelo horário, como no "Dia em colunas") e abre no Dia de hoje. */
var HTCN={api:'API',grupo:'GRUPO',email:'E-MAIL'};
function htCanal(G){var c=HTCN[sub.disp]||'API',ag=(G.agora||'').slice(0,16),hj=ag.slice(0,10),L=((G.agenda||{}).linhas||[]).map(function(l){var o={};for(var k in l)o[k]=l[k];if(!o.q)o.q=hmQ(o);var s=hmSt(o.status);o.status=s=='AGENDADO'&&o.q&&o.q<=ag?'ENVIADO':s;['env','ent','lid','cli'].forEach(function(k){if(o[k]!==undefined)o[k]=hmI(o[k])});if(o.lid>o.ent)delete o.lid;return o});
if(!FC[c]){var hoje=L.filter(function(l){return l.canal==c&&l.q.slice(0,10)==hj}),x=hoje.filter(function(l){return /^DIA \d/.test(l.etapa)})[0]||hoje[0]||L.filter(function(l){return l.canal==c&&l.q.slice(0,10)>hj}).sort(function(a,b){return a.q<b.q?-1:1})[0];if(x)FC[c]=x.etapa}
var G2={};for(var k in G)G2[k]=G[k];G2.agenda={};for(var k2 in G.agenda)G2.agenda[k2]=G.agenda[k2];G2.agenda.linhas=L;return abaCanal(G2,c)}
/* no HT34 a planilha não liga peça a template: sem o selo "Template não criado" */
var htStTpl0=stTpl;stTpl=function(l){return PROJ=='ht34'?null:htStTpl0(l)};
