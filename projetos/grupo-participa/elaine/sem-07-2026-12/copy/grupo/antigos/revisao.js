/* ---------- revisão compartilhada (db): status por mensagem em revisao/<código>, comentários em notas ---------- */
(async function(){
  var C=window.claude, db=null, user=null, eu=null, podeEscrever=true, REV={}, NOT=[], nomes={};
  function st(t){[].forEach.call(document.querySelectorAll('[data-st]'),function(e){e.textContent=t})}
  try{db=C&&C.use?await C.use('db'):null}catch(x){db=null}
  try{user=C&&C.use?await C.use('user'):null}catch(x){user=null}
  if(!db){st('abra pelo claude.ai, logado, para aprovar e comentar');return}
  try{eu=user?await user.id():null}catch(x){eu=null}
  try{var cw=user?await user.can('data.write'):null;if(cw===false)podeEscrever=false}catch(x){}
  function hab(){M.forEach(function(m){['ap-','rp-','en-'].forEach(function(k){var b=document.getElementById(k+m.c);if(b)b.disabled=!podeEscrever})})}
  hab();
  async function nome(id){if(!id||!user)return 'Alguém';if(nomes[id])return nomes[id];try{var ps=await user.profiles([id]);nomes[id]=(ps&&ps[id]&&ps[id].name)||'Alguém'}catch(x){nomes[id]='Alguém'}return nomes[id]}
  function quando(iso){var d=new Date(iso);if(isNaN(d))return '';var p=function(v){return ('0'+v).slice(-2)};return p(d.getDate())+'/'+p(d.getMonth()+1)+' '+p(d.getHours())+':'+p(d.getMinutes())}
  var pintando=false,denovo=false;
  async function pinta(){
    if(pintando){denovo=true;return}pintando=true;
    var ap=0,rp=0;
    for(var i=0;i<M.length;i++){var c=M[i].c,r=REV[c]||{},a=document.getElementById('ap-'+c),b=document.getElementById('rp-'+c),e=document.querySelector('[data-st="'+c+'"]');
      a.setAttribute('aria-pressed',String(r.status=='aprovado'));b.setAttribute('aria-pressed',String(r.status=='reprovado'));
      if(r.status=='aprovado')ap++;if(r.status=='reprovado')rp++;
      e.textContent=r.status?(r.status=='aprovado'?'Aprovado':'Reprovado')+' por '+(await nome(r.quem))+' · '+quando(r.em):'sem revisão ainda';
      var ul=document.querySelector('[data-ns="'+c+'"]'),mine=NOT.filter(function(n){return n.cod==c}),frag=document.createDocumentFragment();
      for(var j=0;j<mine.length;j++){var n=mine[j],li=document.createElement('li'),tg=document.createElement('span'),tx=document.createElement('span'),mt=document.createElement('span');
        tg.className='tg';tg.textContent={copy:'Copy',arte:'Arte',geral:'Geral'}[n.alvo]||'Geral';tx.textContent=String(n.texto||'');mt.className='mt';mt.textContent=(await nome(n.quem))+' · '+quando(n.em);
        li.appendChild(tg);li.appendChild(tx);li.appendChild(mt);frag.appendChild(li)}
      ul.textContent='';ul.appendChild(frag)}
    var rs=document.getElementById('resumo');rs.textContent='';
    [['Aprovadas',ap],['Reprovadas',rp],['Sem revisão',M.length-ap-rp],['Comentários',NOT.length]].forEach(function(x){var sp=document.createElement('span');sp.className='ch';var bb=document.createElement('b');bb.textContent=String(x[1]);sp.appendChild(document.createTextNode(x[0]+': '));sp.appendChild(bb);rs.appendChild(sp)});
    pintando=false;if(denovo){denovo=false;pinta()}
  }
  var t1=setTimeout(function(){st('não foi possível carregar a revisão agora')},10000);
  db.collection('revisao').onSnapshot(function(q){if(!q.metadata.fromCache)clearTimeout(t1);REV={};q.docs.forEach(function(d){REV[d.id]=d.data()});pinta()},function(e){clearTimeout(t1);st('revisão indisponível agora')});
  db.collection('notas').orderBy('em','asc').onSnapshot(function(q){NOT=q.docs.map(function(d){return d.data()});pinta()},function(e){});
  var gravando={};
  async function grava(c,status){if(gravando[c])return;gravando[c]=true;var r=REV[c]||{},novo=r.status==status?'':status;
    try{if(novo)await db.doc('revisao/'+c).set({status:novo,quem:eu,em:new Date().toISOString()});else await db.doc('revisao/'+c).delete()}
    catch(e){if(e&&e.code=='invalid_argument'){podeEscrever=false;hab();st('você só pode ver: peça acesso de Contribuidor')}}
    gravando[c]=false}
  M.forEach(function(m){var c=m.c;
    document.getElementById('ap-'+c).addEventListener('click',function(){grava(c,'aprovado')});
    document.getElementById('rp-'+c).addEventListener('click',function(){grava(c,'reprovado')});
    document.getElementById('en-'+c).addEventListener('click',async function(ev){var ta=document.getElementById('tx-'+c),t=ta.value.trim();if(!t)return;var b=ev.currentTarget;b.disabled=true;
      var al=(document.querySelector('input[name="al-'+c+'"]:checked')||{}).value||'geral';
      try{await db.collection('notas').add({cod:c,alvo:al,texto:t.slice(0,2000),quem:eu,em:new Date().toISOString()});ta.value=''}
      catch(e){if(e&&e.code=='invalid_argument'){podeEscrever=false;hab();st('você só pode ver: peça acesso de Contribuidor')}else if(e&&e.code=='quota_exceeded'){st('limite de comentários atingido')}}
      b.disabled=!podeEscrever});
  });
})();
