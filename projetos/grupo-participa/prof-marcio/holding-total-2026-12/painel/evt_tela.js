/* Disparos › Evento do HT34 (patch_evento.py, 18/12, pedido do Marcos): um dia por vez (Véspera, Dia 1, 2, 3) e três colunas lado a lado,
   API | Grupo | E-mail, cada mensagem separada com a copy, a arte e se já saiu. Dados: d0().evt34 (sobe_evento.py). Peça agendada vira "saiu" quando passa a hora. */
function evHoje(V){var h=new Date(Date.now()-3*3600e3).toISOString(),d=h.slice(8,10)+'/'+h.slice(5,7),ds=V.dias.map(function(x){return x[0]});return ds.indexOf(d)>=0?d:d<ds[0]?ds[0]:ds[ds.length-1]}
function evK(x){return x.k=='ag'&&x.ts<=Date.now()/1e3?'foi':x.k}
function evCard(x,prox){var k=evK(x),p=k=='ok'?pil('bom','✓ '+x.st):k=='foi'?pil('bom','✓ saiu '+x.h):k=='ag'?pil('azul','agendada'):k=='cmd'?pil('atencao','espera você avisar'):pil('critico',x.st||'não agendada');
var c=(x.partes||[]).map(function(q){return '<div class="evp">'+(q.lb?'<small>'+E(q.lb)+'</small>':'')+(q.vid?'<video src="'+E(q.vid)+'" muted loop playsinline controls preload="none"></video>':q.img?'<img loading="lazy" src="'+E(q.img)+'" alt="">':'')+'<pre>'+E(q.txt)+'</pre></div>'}).join('');
return '<article class="evc'+(prox?' evx':'')+(k=='ok'||k=='foi'?' evok':'')+(x.cls=='acao'?' eva':'')+'"><header><b>'+E(x.h)+'</b>'+p+(prox?'<em>próxima</em>':'')+'</header><h4>'+E(x.titulo)+'</h4><p>'+E(x.quem)+'</p>'+(c?'<details><summary>Ver a mensagem</summary>'+c+'</details>':'')+'</article>'}
function htEvento(G){var V=(d0()||{}).evt34;if(!V||!V.itens)return caixa('Régua do evento','','<div class="vz">Lendo a régua do evento.</div>');
if(!sub.evd||!V.dias.some(function(x){return x[0]==sub.evd}))sub.evd=evHoje(V);
var now=Date.now()/1e3,I=V.itens.filter(function(x){return x.d==sub.evd}),px=V.itens.filter(function(x){return (x.k=='ag'||x.k=='cmd')&&x.ts>now})[0],n={foi:0,ag:0,cmd:0};
I.forEach(function(x){var k=evK(x);if(k=='ok'||k=='foi')n.foi++;else if(k=='ag')n.ag++;else if(k=='cmd')n.cmd++});
var col=function(nome,cor,L){return '<div class="evcol"><h3 style="--k:'+cor+'">'+nome+'<span>'+L.length+'</span></h3>'+(L.length?L.map(function(x){return evCard(x,x===px)}).join(''):'<div class="vz">Nada neste dia.</div>')+'</div>'},
so=function(c){return I.filter(function(x){return x.canal==c}).sort(function(a,b){return a.ts-b.ts})};
return '<div class="hmf evd">'+seg('evd',V.dias.map(function(x){return [x[0],x[1]+' <small>'+x[0]+'</small>']}))+'</div>'
+'<div class="tl vtl">'+hmK('Já saíram',F(n.foi),'neste dia')+hmK('Agendadas',F(n.ag),'saem sozinhas no horário')+hmK('Esperam você',F(n.cmd),'almoço, volta e encerramento: me avise',n.cmd?'#fab219':'')+'</div>'
+'<div class="evg">'+col('API <small>WhatsApp individual</small>','#3ccf8e',so('API'))+col('Grupo <small>SendFlow</small>','#ff7400',so('GRUPO'))
+'<div class="evcol"><h3 style="--k:#8b98a5">E-mail<span>0</span></h3><article class="evc"><h4>Sem e-mail neste evento</h4><p>'+E(V.email||'')+'</p></article></div></div>'
+'<div class="hrow"><span>Régua lida em '+E(V.agora)+' · peça agendada vira "saiu" sozinha quando passa a hora</span></div>'}
