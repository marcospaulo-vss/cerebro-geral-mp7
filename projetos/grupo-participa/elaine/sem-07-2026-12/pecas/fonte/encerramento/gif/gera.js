// tipo: script · atualizado: 2026-12-12
// GIFs do encerramento do carrinho (12 a 15/12), um modelo por horário. Base: noite5/gif/gera.js
// GIFs do Dia 5 (encontro no Zoom 17h, 11/12). Base: noite4/gif/gera.js
// GIFs do Dia 4 do sem-07 (nova oportunidade). Pedido do MP (10/12): "o GIF está tudo a mesma coisa, bora diferenciar".
// Um modelo por horário (padrão aprovado em 08/12, gerador do ALP gif-dia2): calendário, enquete, dúvidas chegando, cartas, encaminhar,
// notificação do YouTube, contagem, avatar ao vivo, barra, chat da live, agradecimento. Foto parada, só texto e elementos se mexem.
// Uso: node gera.js <saida> [ids...]  →  sem_07_n4_<id>.mp4 (1080x1350, 12 qps, 4 s) e .jpg
const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const [saida, ...so] = process.argv.slice(2); const H = __dirname;
const R = path.resolve(H, '../../../../');  // sem-07-2026-12
const FOT = path.resolve(R, '../referencias/fotos'), MAR = path.join(R, 'painel/marca');
const chrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const FPS = 12, SEG = 4;
const base = `@font-face{font-family:N;src:url(neuetra-400.woff2);font-weight:400}@font-face{font-family:N;src:url(neuetra-500.woff2);font-weight:500}
@font-face{font-family:N;src:url(neuetra-700.woff2);font-weight:700 900}
*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1350px;overflow:hidden;font-family:N,sans-serif;color:#fff;background:#141c26;position:relative}
.o{color:#ee7d31}.se{font-family:"Instrument Serif",serif;font-style:italic;font-weight:400}
.logo{position:absolute;width:86px;height:86px;background:url(sem-simbolo.svg) center/contain no-repeat;filter:brightness(0) invert(1)}
.rod{position:absolute;bottom:46px;font-size:24px;line-height:1.15;letter-spacing:.04em}.rod b{font-weight:700}
@keyframes in{from{opacity:0;transform:translateY(40px)}to{opacity:1;transform:none}}@keyframes pop{0%{transform:scale(.3);opacity:0}70%{transform:scale(1.1);opacity:1}100%{transform:scale(1);opacity:1}}
@keyframes pulsa{0%,100%{opacity:1}50%{opacity:.25}}@keyframes brilho{from{transform:translateX(-150%) skewX(-20deg)}to{transform:translateX(1200%) skewX(-20deg)}}
.an{opacity:0;animation:in .6s ease-out forwards}`;
const rod = (c = '#fff') => `<div class="rod" style="left:60px;color:${c}"><b>ELAINE</b><br>MONTENEGRO</div><div class="rod" style="right:60px;text-align:right;color:${c}"><b>ESTRUTURAÇÃO</b><br>PATRIMONIAL DA FAMÍLIA</div>`;
const av = (s, f = 'f2.jpg', x = '') => `<div style="width:${s}px;height:${s}px;border-radius:50%;background:url(${f}) center 18%/140%;flex:none;${x}"></div>`;
const P = {
// EG01 · prazo estendido: calendário vira de QUINTA para TERÇA 15/12
sem_07_enc_eg01: `<style>body{background:#f3efe8;color:#141c26}.cal{position:absolute;left:170px;top:150px;width:740px;height:700px;background:#fff;border-radius:34px;box-shadow:0 30px 70px rgba(20,28,38,.25);overflow:hidden;text-align:center}
.cal .top{background:#12372a;color:#fff;font-weight:700;font-size:44px;letter-spacing:.18em;padding:34px}.cal .d{font-size:300px;font-weight:900;line-height:1;margin-top:30px}.cal .w{font-size:46px;font-weight:700;letter-spacing:.14em;color:#3c4550}
.fl{position:absolute;left:170px;top:150px;width:740px;height:700px;background:#fff;border-radius:34px;text-align:center;transform-origin:top;animation:vira .8s .5s ease-in forwards;box-shadow:0 10px 30px rgba(0,0,0,.15)}
.fl .top{background:#3c4550;color:#fff;font-weight:700;font-size:44px;letter-spacing:.18em;padding:34px;border-radius:34px 34px 0 0}.fl .d{font-size:300px;font-weight:900;line-height:1;margin-top:30px;color:#9aa}
@keyframes vira{to{transform:perspective(1400px) rotateX(-100deg);opacity:0}}
.st{position:absolute;left:400px;top:690px;transform:rotate(-10deg) scale(3);opacity:0;border:8px solid #ee7d31;color:#ee7d31;font-weight:900;font-size:44px;letter-spacing:.08em;padding:14px 26px;border-radius:14px;background:#fff;white-space:nowrap;animation:carimbo .35s 1.6s ease-in forwards}
@keyframes carimbo{to{transform:rotate(-10deg) scale(1);opacity:1}}
.t{position:absolute;left:60px;right:60px;top:940px;text-align:center;font-size:66px;font-weight:700;line-height:1.1}</style>
<div class="cal"><div class="top">SESSÃO ABERTA ATÉ</div><div class="d">15</div><div class="w">TERÇA · DEZEMBRO</div></div>
<div class="fl"><div class="top">DEZEMBRO</div><div class="d">10</div></div>
<div class="st">PRAZO ESTENDIDO</div>
<div class="t an" style="animation-delay:2.2s">Eu ouvi vocês. <span class="se o">Tem mais tempo.</span></div>${rod('#141c26')}`,
// EG02 · quem decide com você: dois avatares de conversa
sem_07_enc_eg02: `<style>.ft{position:absolute;inset:0;background:url(f2.jpg) center 15%/cover}.sh{position:absolute;inset:0;background:linear-gradient(180deg,rgba(20,28,38,.05) 25%,rgba(20,28,38,.97) 62%)}
.b{position:absolute;left:60px;max-width:760px;background:#d9fdd3;color:#111b21;font-size:40px;font-weight:500;padding:22px 30px;border-radius:26px 26px 26px 6px;opacity:0;animation:pop .45s forwards}
.b.r{left:auto;right:60px;background:#fff;border-radius:26px 26px 6px 26px}
.h{position:absolute;left:60px;right:60px;top:1050px;font-size:72px;font-weight:900;line-height:1.02}</style>
<div class="ft"></div><div class="sh"></div>
<div class="b" style="top:640px;animation-delay:.4s">Amor, vamos ver isso juntos?</div>
<div class="b r" style="top:780px;animation-delay:1.3s">Vamos. Domingo a gente assiste. 💛</div>
<div class="h an" style="animation-delay:2.1s">Quem decide <span class="se o">com você?</span></div>${rod()}`,
// EG03 · boa noite: agenda que se preenche
sem_07_enc_eg03: `<style>body{background:#0f1a2b}.lua{position:absolute;right:120px;top:110px;width:150px;height:150px;border-radius:50%;box-shadow:-34px 16px 0 0 #f3d27a;animation:pop .6s .2s both}
.h{position:absolute;left:60px;top:140px;font-size:92px;font-weight:900;line-height:1}
.it{position:absolute;left:60px;right:60px;background:#18263b;border-radius:28px;padding:34px 40px;opacity:0;animation:in .6s forwards}
.it small{display:block;color:#ee7d31;font-weight:700;font-size:34px;letter-spacing:.1em}.it b{display:block;font-size:52px;margin-top:8px;line-height:1.1}
.ck{position:absolute;right:40px;top:40px;width:70px;height:70px;border-radius:50%;background:#25d366;color:#fff;font-size:46px;display:flex;align-items:center;justify-content:center;opacity:0;animation:pop .35s forwards}</style>
<div class="lua"></div><div class="h an">Anote na<br><span class="se o">sua agenda.</span></div>
<div class="it" style="top:460px;animation-delay:.8s"><small>DOMINGO · 9H ÀS 21H</small><b>Melhores momentos dos três encontros</b><div class="ck" style="animation-delay:1.6s">✓</div></div>
<div class="it" style="top:740px;animation-delay:1.4s"><small>TERÇA · 19H30</small><b>Live de encerramento, ao vivo comigo</b><div class="ck" style="animation-delay:2.2s">✓</div></div>${rod()}`,
// EG05 · testamento: folha com carimbo "não evita o inventário"
sem_07_enc_eg05: `<style>body{background:#f3efe8;color:#141c26}.fo{position:absolute;left:200px;top:120px;width:680px;height:760px;background:#fff;border-radius:18px;box-shadow:0 30px 70px rgba(20,28,38,.22);padding:70px 60px;animation:in .6s both}
.fo h3{font-size:58px;font-weight:900;letter-spacing:.14em;text-align:center;margin-bottom:50px}.fo i{display:block;height:18px;border-radius:9px;background:#e4e0d8;margin:26px 0}
.st{position:absolute;left:230px;top:430px;transform:rotate(-12deg) scale(3);opacity:0;border:9px solid #c0392b;color:#c0392b;font-weight:900;font-size:50px;letter-spacing:.06em;padding:16px 26px;border-radius:14px;background:#fffc;text-align:center;line-height:1.05;animation:carimbo .35s 1.3s ease-in forwards}
@keyframes carimbo{to{transform:rotate(-12deg) scale(1);opacity:1}}
.h{position:absolute;left:60px;right:60px;top:960px;text-align:center;font-size:70px;font-weight:900;line-height:1.05}</style>
<div class="fo"><h3>TESTAMENTO</h3><i></i><i style="width:85%"></i><i></i><i style="width:70%"></i><i></i><i style="width:90%"></i><i style="width:60%"></i></div>
<div class="st">NÃO EVITA<br>O INVENTÁRIO</div>
<div class="h an" style="animation-delay:2s">"Já fiz testamento."<br><span class="se o">E a família?</span></div>${rod('#141c26')}`,
// EG06 · caso Rafael: o valor do apartamento escorre no inventário
sem_07_enc_eg06: `<style>body{background:#141c26}.cs{position:absolute;left:390px;top:150px;width:300px;height:300px;animation:pop .6s .1s both}
.cs:before{content:"";position:absolute;left:0;top:0;border-left:150px solid transparent;border-right:150px solid transparent;border-bottom:120px solid #ee7d31}
.cs:after{content:"";position:absolute;left:30px;top:120px;width:240px;height:170px;background:#ee7d31;border-radius:0 0 10px 10px}
.lb{position:absolute;left:0;right:0;top:500px;text-align:center;font-size:40px;font-weight:700;letter-spacing:.14em;color:#9fb0c2}
.br{position:absolute;left:90px;right:90px;top:580px;height:70px;border-radius:35px;background:#2a3542;overflow:hidden}.br i{display:block;height:100%;width:100%;background:#fff;animation:cai 1.6s .8s ease-in forwards}@keyframes cai{to{width:52%}}
.pc{position:absolute;left:0;right:0;top:680px;text-align:center;font-size:150px;font-weight:900;font-variant-numeric:tabular-nums}
.h{position:absolute;left:60px;right:60px;top:920px;text-align:center;font-size:70px;font-weight:900;line-height:1.05}</style>
<div class="cs"></div><div class="lb">O APARTAMENTO DO RAFAEL</div><div class="br"><i></i></div><div class="pc" id="n">100%</div>
<div class="h an" style="animation-delay:2.4s">Quase metade <span class="se o">ficou pelo caminho.</span></div>${rod()}
<script>window.quadro=t=>{const k=Math.min(1,Math.max(0,(t-800)/1600));document.getElementById('n').textContent=Math.round(100-48*k*k)+'%'}</script>`,
// EG07 · ano que vem eu resolvo: o ano vai virando sozinho
sem_07_enc_eg07: `<style>body{background:#f3efe8;color:#141c26}.q{position:absolute;left:60px;right:60px;top:120px;text-align:center;font-size:62px;font-weight:700;line-height:1.1}
.cal{position:absolute;left:290px;top:360px;width:500px;height:440px;background:#fff;border-radius:30px;box-shadow:0 30px 70px rgba(20,28,38,.22);overflow:hidden;text-align:center}
.cal .top{background:#12372a;color:#fff;font-weight:700;font-size:38px;letter-spacing:.18em;padding:26px}.cal .y{font-size:190px;font-weight:900;line-height:1;margin-top:50px;font-variant-numeric:tabular-nums}
.h{position:absolute;left:60px;right:60px;top:900px;text-align:center;font-size:72px;font-weight:900;line-height:1.05}</style>
<div class="q an">"Ano que vem eu resolvo, Doutora."</div>
<div class="cal"><div class="top">ADIADO PARA</div><div class="y" id="n">2027</div></div>
<div class="h an" style="animation-delay:2.6s">Este ano <span class="se o">tem data.</span></div>${rod('#141c26')}
<script>window.quadro=t=>{document.getElementById('n').textContent=2027+Math.min(4,Math.floor(Math.max(0,t-700)/400))}</script>`,
// EG08 · última hora: relógio 60:00 até as 21h
sem_07_enc_eg08: `<style>.ft{position:absolute;inset:0;background:url(f3.jpg) center 15%/cover}.sh{position:absolute;inset:0;background:linear-gradient(180deg,rgba(20,28,38,.05) 25%,rgba(20,28,38,.97) 62%)}
.tg{position:absolute;left:60px;top:660px;background:#c0392b;color:#fff;font-weight:900;font-size:36px;letter-spacing:.1em;padding:12px 24px;border-radius:12px;animation:pulsa 1s infinite}
.n{position:absolute;left:60px;top:730px;font-size:210px;font-weight:900;font-variant-numeric:tabular-nums;color:#ee7d31}
.h{position:absolute;left:60px;right:60px;top:1000px;font-size:62px;font-weight:900;line-height:1.05}</style>
<div class="ft"></div><div class="sh"></div><div class="tg">ÚLTIMA HORA</div><div class="n" id="n">60:00</div>
<div class="h an" style="animation-delay:.6s">Sai do ar às 21h. <span class="se o">Assista com a família.</span></div>${rod()}
<script>window.quadro=t=>{const s=3600-Math.floor(t/1000);document.getElementById('n').textContent=String(Math.floor(s/60)).padStart(2,'0')+':'+String(s%60).padStart(2,'0')}</script>`,
// EG09 · convite para a live de terça: foto, selo AO VIVO pulsando, data grande
sem_07_enc_eg09: `<style>.ft{position:absolute;inset:0;background:url(f1.jpg) center 15%/cover}.sh{position:absolute;inset:0;background:linear-gradient(180deg,rgba(20,28,38,.05) 28%,rgba(20,28,38,.97) 62%)}
.tg{position:absolute;left:60px;top:690px;display:flex;align-items:center;gap:16px;background:#c0392b;color:#fff;font-weight:900;font-size:34px;letter-spacing:.1em;padding:12px 26px;border-radius:12px}.tg i{width:22px;height:22px;border-radius:50%;background:#fff;animation:pulsa 1s infinite}
.d{position:absolute;left:60px;top:770px;font-size:150px;font-weight:900;line-height:.95;color:#ee7d31}
.h{position:absolute;left:60px;right:60px;top:1080px;font-size:58px;font-weight:700;line-height:1.08}</style>
<div class="ft"></div><div class="sh"></div><div class="tg an" style="animation-delay:.2s"><i></i>LIVE DE ENCERRAMENTO</div>
<div class="d an" style="animation-delay:.5s">TERÇA<br>19H30</div><div class="h an" style="animation-delay:1s">Amanhã eu volto <span class="se o">ao vivo.</span></div>${rod()}`,
// EG13 · amanhã é o último dia: calendário 14 vira 15 com selo ÚLTIMO DIA
sem_07_enc_eg13: `<style>body{background:#0f1a2b}.lua{position:absolute;right:120px;top:100px;width:130px;height:130px;border-radius:50%;box-shadow:-30px 14px 0 0 #f3d27a;animation:pop .6s .1s both}
.cal{position:absolute;left:290px;top:300px;width:500px;height:520px;background:#fff;border-radius:34px;overflow:hidden;text-align:center;color:#141c26;box-shadow:0 30px 70px rgba(0,0,0,.4)}
.cal .t{background:#c0392b;color:#fff;font-size:46px;font-weight:900;letter-spacing:.12em;padding:26px 0}.cal .n{font-size:300px;font-weight:900;line-height:1.25;font-variant-numeric:tabular-nums}
.sl{position:absolute;left:0;right:0;top:850px;text-align:center}.sl span{display:inline-block;background:#ee7d31;color:#141c26;font-weight:900;font-size:50px;letter-spacing:.08em;padding:14px 34px;border-radius:14px;animation:pop .6s 2.2s both}
.h{position:absolute;left:60px;right:60px;top:1000px;text-align:center;font-size:66px;font-weight:900;line-height:1.05}</style>
<div class="lua"></div><div class="cal"><div class="t">DEZEMBRO</div><div class="n" id="n">14</div></div><div class="sl"><span>ÚLTIMO DIA</span></div>
<div class="h an" style="animation-delay:.4s">Amanhã <span class="se o">a gente fecha juntos.</span></div>${rod()}
<script>window.quadro=t=>{document.getElementById('n').textContent=t<1800?'14':'15'}</script>`,
// EG11 · fevereiro e sete dias: dois cartões com check
sem_07_enc_eg11: `<style>body{background:#f3efe8;color:#141c26}.h{position:absolute;left:60px;right:60px;top:110px;font-size:96px;font-weight:900;line-height:1}
.c{position:absolute;left:60px;right:60px;height:300px;background:#fff;border-radius:34px;box-shadow:0 24px 60px rgba(20,28,38,.18);display:flex;align-items:center;gap:40px;padding:0 50px;opacity:0;animation:in .6s forwards}
.c .n{flex:none;width:170px;height:170px;border-radius:30px;background:#12372a;color:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;font-weight:900;font-size:76px;line-height:1}.c .n small{font-size:26px;letter-spacing:.12em}
.c p{font-size:48px;font-weight:700;line-height:1.12}</style>
<div class="h an">Sem pressa <span class="se o">e sem risco.</span></div>
<div class="c" style="top:420px;animation-delay:.7s"><div class="n"><small>AGENDA</small>FEV</div><p>As Sessões são em fevereiro, depois das festas.</p></div>
<div class="c" style="top:770px;animation-delay:1.5s"><div class="n">7<small>DIAS</small></div><p>Para cancelar, sem precisar falar comigo.</p></div>${rod('#141c26')}`,
// EG12 · Família Unida: presente que abre
sem_07_enc_eg12: `<style>body{background:#7a1f1f}.cx{position:absolute;left:340px;top:330px;width:400px;height:330px;background:#c9a227;border-radius:16px;animation:pop .6s .2s both}
.cx:before{content:"";position:absolute;left:170px;top:0;width:60px;height:100%;background:#fff3}.tp{position:absolute;left:310px;top:250px;width:460px;height:100px;background:#e0b93a;border-radius:16px;animation:abre .7s 1s ease-in forwards}
@keyframes abre{to{transform:translateY(-120px) rotate(-14deg)}}
.lz{position:absolute;left:0;right:0;top:700px;color:#f3d27a;text-align:center;font-size:56px;font-weight:900;letter-spacing:.06em;opacity:0;animation:in .5s 1.5s forwards}
.h{position:absolute;left:60px;right:60px;top:820px;text-align:center;font-size:78px;font-weight:900;line-height:1.02}.s{position:absolute;left:60px;right:60px;top:1040px;text-align:center;font-size:44px;font-weight:500}</style>
<div class="cx"></div><div class="tp"></div><div class="lz">FAMÍLIA UNIDA</div>
<div class="h an" style="animation-delay:1.9s">Para a mesa de <span class="se o">fim de ano.</span></div>
<div class="s an" style="animation-delay:2.5s">Para compartilhar com quem você ama.</div>${rod()}`,
// EG15 · este ano é diferente: 2026 carimbado com data
sem_07_enc_eg15: `<style>body{background:#141c26}.y{position:absolute;left:0;right:0;top:220px;text-align:center;font-size:300px;font-weight:900;letter-spacing:-.03em;color:#2a3542}
.y b{color:#fff;opacity:0;animation:in .6s .9s forwards}
.st{position:absolute;left:250px;top:560px;transform:rotate(-8deg) scale(3);opacity:0;border:8px solid #ee7d31;color:#ee7d31;font-weight:900;font-size:48px;letter-spacing:.08em;padding:14px 26px;border-radius:14px;white-space:nowrap;animation:carimbo .35s 1.5s ease-in forwards}
@keyframes carimbo{to{transform:rotate(-8deg) scale(1);opacity:1}}
.h{position:absolute;left:60px;right:60px;top:860px;text-align:center;font-size:70px;font-weight:900;line-height:1.05}</style>
<div class="y">202<b>6</b></div><div class="st">A REFORMA PÔS DATA</div>
<div class="h an" style="animation-delay:2.1s">Este ano <span class="se o">é diferente.</span></div>${rod()}`,
// EG22 · obrigada: foto + barra das últimas horas
sem_07_enc_eg22: `<style>.ft{position:absolute;inset:0;background:url(f1.jpg) center 15%/cover}.sh{position:absolute;inset:0;background:linear-gradient(180deg,rgba(20,28,38,.05) 30%,rgba(20,28,38,.97) 66%)}
.h{position:absolute;left:60px;right:60px;top:820px;font-size:110px;font-weight:900;line-height:.95}
.br{position:absolute;left:60px;right:60px;top:1080px;height:26px;border-radius:13px;background:#2a3542;overflow:hidden}.br i{display:block;height:100%;width:100%;background:#ee7d31;animation:esv 3s .6s linear forwards}@keyframes esv{to{width:12%}}
.s{position:absolute;left:60px;top:1130px;font-size:38px;font-weight:700;letter-spacing:.06em}</style>
<div class="ft"></div><div class="sh"></div><div class="h an" style="animation-delay:.3s">Obrigada.<br><span class="se o">Últimas horas.</span></div>
<div class="br"><i></i></div><div class="s an" style="animation-delay:1s">A SESSÃO FECHA HOJE À NOITE</div>`,
// EG23 · últimos minutos: contagem 30:00 até 23h59
sem_07_enc_eg23: `<style>.ft{position:absolute;inset:0;background:url(f2.jpg) center 15%/cover}.sh{position:absolute;inset:0;background:linear-gradient(180deg,rgba(20,28,38,.05) 25%,rgba(20,28,38,.97) 64%)}
.n{position:absolute;left:0;right:0;top:740px;text-align:center;font-size:220px;font-weight:900;letter-spacing:-.02em;font-variant-numeric:tabular-nums;color:#ee7d31}
.h{position:absolute;left:60px;right:60px;top:1010px;text-align:center;font-size:60px;font-weight:700;line-height:1.1}</style>
<div class="ft"></div><div class="sh"></div><div class="n" id="n">30:00</div>
<div class="h an" style="animation-delay:.6s">Fecha às 23h59. <span class="se o">Últimos minutos.</span></div>${rod()}
<script>window.quadro=t=>{const s=1800-Math.floor(t/1000);document.getElementById('n').textContent=String(Math.floor(s/60)).padStart(2,'0')+':'+String(s%60).padStart(2,'0')}</script>`,
// EG16 · faltam poucas horas: relógio com ponteiros correndo até 19h30
sem_07_enc_eg16: `<style>body{background:#f3efe8;color:#141c26}.rl{position:absolute;left:290px;top:120px;width:500px;height:500px;border-radius:50%;background:#fff;border:18px solid #141c26;box-shadow:0 30px 70px rgba(20,28,38,.2);animation:pop .6s .1s both}
.rl b{position:absolute;left:50%;top:50%;width:14px;margin-left:-7px;border-radius:7px;background:#141c26;transform-origin:50% 100%}.rl .hr{height:150px;margin-top:-150px;animation:gh 4s linear both}.rl .mi{height:200px;margin-top:-200px;width:10px;margin-left:-5px;background:#ee7d31;animation:gm 4s linear both}
@keyframes gh{from{transform:rotate(120deg)}to{transform:rotate(225deg)}}@keyframes gm{from{transform:rotate(0)}to{transform:rotate(1080deg)}}.rl i{position:absolute;left:50%;top:50%;width:34px;height:34px;margin:-17px;border-radius:50%;background:#141c26}
.h{position:absolute;left:60px;right:60px;top:700px;text-align:center;font-size:112px;font-weight:900;line-height:.95}.s{position:absolute;left:60px;right:60px;top:960px;text-align:center;font-size:52px;font-weight:700;line-height:1.1}</style>
<div class="rl"><b class="hr"></b><b class="mi"></b><i></i></div><div class="h an" style="animation-delay:.5s">HOJE, <span class="o">19H30</span></div>
<div class="s an" style="animation-delay:1.1s">Faltam poucas horas.<br><span class="se o">Chame quem decide com você.</span></div>${rod('#141c26')}`,
// EG17 · 1 hora: notificação do YouTube chegando, sino balançando
sem_07_enc_eg17: `<style>.ft{position:absolute;inset:0;background:url(f2.jpg) center 15%/cover}.sh{position:absolute;inset:0;background:linear-gradient(180deg,rgba(20,28,38,.1) 20%,rgba(20,28,38,.97) 60%)}
.nt{position:absolute;left:60px;right:60px;top:90px;background:#fff;color:#141c26;border-radius:28px;padding:30px 34px;display:flex;gap:26px;align-items:center;box-shadow:0 20px 50px rgba(0,0,0,.35);animation:desce .7s .3s both}
@keyframes desce{from{transform:translateY(-300px);opacity:0}to{transform:none;opacity:1}}.yt{width:96px;height:68px;border-radius:18px;background:#e62117;position:relative;flex:none}.yt:after{content:"";position:absolute;left:38px;top:20px;border-left:28px solid #fff;border-top:14px solid transparent;border-bottom:14px solid transparent}
.nt p{font-size:34px;line-height:1.2}.nt b{font-weight:900}.si{position:absolute;right:80px;top:330px;font-size:120px;animation:bal .5s 1s 6 both;transform-origin:50% 10%}@keyframes bal{0%,100%{transform:rotate(0)}25%{transform:rotate(18deg)}75%{transform:rotate(-18deg)}}
.n{position:absolute;left:60px;top:740px;font-size:190px;font-weight:900;line-height:.9;color:#ee7d31}.h{position:absolute;left:60px;right:60px;top:1010px;font-size:60px;font-weight:700;line-height:1.08}</style>
<div class="ft"></div><div class="sh"></div><div class="nt"><div class="yt"></div><p><b>Dra. Elaine Montenegro</b><br>ao vivo hoje, às 19h30</p></div><div class="si">🔔</div>
<div class="n an" style="animation-delay:.9s">1 HORA</div><div class="h an" style="animation-delay:1.4s">Pegue um café e <span class="se o">venha com as suas dúvidas.</span></div>${rod()}`,
// EG18 · 10 minutos: contagem 10:00 sobre a foto
sem_07_enc_eg18: `<style>.ft{position:absolute;inset:0;background:url(f3.jpg) center 15%/cover}.sh{position:absolute;inset:0;background:linear-gradient(180deg,rgba(20,28,38,.05) 25%,rgba(20,28,38,.97) 62%)}
.tg{position:absolute;left:60px;top:660px;background:#ee7d31;color:#141c26;font-weight:900;font-size:36px;letter-spacing:.1em;padding:12px 24px;border-radius:12px}
.n{position:absolute;left:60px;top:730px;font-size:230px;font-weight:900;font-variant-numeric:tabular-nums;color:#fff}
.h{position:absolute;left:60px;right:60px;top:1010px;font-size:62px;font-weight:900;line-height:1.05}</style>
<div class="ft"></div><div class="sh"></div><div class="tg">COMEÇA EM</div><div class="n" id="n">10:00</div>
<div class="h an" style="animation-delay:.6s">Já estou <span class="se o">me preparando.</span></div>${rod()}
<script>window.quadro=t=>{const s=600-Math.floor(t/1000);document.getElementById('n').textContent=String(Math.floor(s/60)).padStart(2,'0')+':'+String(s%60).padStart(2,'0')}</script>`,
// EG19 · estamos ao vivo: tela do player com selo AO VIVO e contador de pessoas subindo
sem_07_enc_eg19: `<style>body{background:#0b0f14}.pl{position:absolute;left:60px;right:60px;top:140px;height:540px;border-radius:26px;background:url(f1.jpg) center 18%/cover;overflow:hidden;box-shadow:0 30px 70px rgba(0,0,0,.5);animation:pop .6s .1s both}
.pl .tg{position:absolute;left:26px;top:26px;display:flex;align-items:center;gap:12px;background:#e62117;color:#fff;font-weight:900;font-size:30px;letter-spacing:.08em;padding:8px 18px;border-radius:10px}.pl .tg i{width:16px;height:16px;border-radius:50%;background:#fff;animation:pulsa 1s infinite}
.pl .vw{position:absolute;left:26px;bottom:26px;background:rgba(0,0,0,.65);color:#fff;font-weight:700;font-size:30px;padding:8px 18px;border-radius:10px}.pl .bar{position:absolute;left:0;right:0;bottom:0;height:8px;background:#e62117}
.h{position:absolute;left:60px;right:60px;top:780px;text-align:center;font-size:120px;font-weight:900;line-height:.95}.s{position:absolute;left:60px;right:60px;top:1040px;text-align:center;font-size:50px;font-weight:700}</style>
<div class="pl"><div class="tg"><i></i>AO VIVO</div><div class="vw" id="v">👁 assistindo agora</div><div class="bar"></div></div>
<div class="h an" style="animation-delay:.5s">ESTAMOS<br><span class="o">AO VIVO</span></div><div class="s an" style="animation-delay:1.1s">Entre agora e <span class="se o">mande a sua dúvida.</span></div>${rod()}`,
// EG20 · a Sessão está aberta: cadeado que abre durante o encontro
sem_07_enc_eg20: `<style>body{background:#12372a}.tg{position:absolute;left:60px;top:90px;display:flex;align-items:center;gap:14px;background:#e62117;color:#fff;font-weight:900;font-size:32px;letter-spacing:.1em;padding:10px 22px;border-radius:12px}.tg i{width:18px;height:18px;border-radius:50%;background:#fff;animation:pulsa 1s infinite}
.cd{position:absolute;left:390px;top:300px;width:300px;height:240px;border-radius:30px;background:#ee7d31;animation:pop .6s .2s both}.cd:after{content:"";position:absolute;left:130px;top:80px;width:40px;height:70px;border-radius:20px;background:#12372a}
.ar{position:absolute;left:440px;top:150px;width:200px;height:210px;border:34px solid #f3efe8;border-bottom:none;border-radius:100px 100px 0 0;transform-origin:166px 210px;animation:abre .7s 1.2s ease-out both}@keyframes abre{to{transform:translateY(-40px) rotate(28deg)}}
.h{position:absolute;left:60px;right:60px;top:660px;text-align:center;font-size:104px;font-weight:900;line-height:.98}.s{position:absolute;left:60px;right:60px;top:930px;text-align:center;font-size:48px;font-weight:700;line-height:1.15}</style>
<div class="tg an" style="animation-delay:.1s"><i></i>AO VIVO AGORA</div><div class="ar"></div><div class="cd"></div>
<div class="h an" style="animation-delay:1.6s">A Sessão<br><span class="se o">está aberta.</span></div><div class="s an" style="animation-delay:2.1s">Agenda em fevereiro · 7 dias para cancelar</div>${rod()}`,
// EG21 · decidir junto: três cadeiras ao redor da mesa, a família se reúne
sem_07_enc_eg21: `<style>body{background:#f3efe8;color:#141c26}.ms{position:absolute;left:240px;top:330px;width:600px;height:300px;border-radius:50%;background:#c9a227;box-shadow:0 26px 60px rgba(20,28,38,.25);animation:pop .6s .1s both}
.p{position:absolute;width:150px;height:150px;border-radius:50%;background:#12372a;display:flex;align-items:center;justify-content:center;font-size:80px;opacity:0;animation:pop .6s both}
.ms i{position:absolute;left:250px;top:105px;font-size:90px;animation:pop .6s 2.2s both;font-style:normal}
.h{position:absolute;left:60px;right:60px;top:760px;text-align:center;font-size:100px;font-weight:900;line-height:.98}.s{position:absolute;left:60px;right:60px;top:1010px;text-align:center;font-size:48px;font-weight:700}</style>
<div class="ms"><i>💛</i></div><div class="p" style="left:160px;top:250px;animation-delay:.7s">👩</div><div class="p" style="left:465px;top:140px;animation-delay:1.1s">👨</div><div class="p" style="left:770px;top:250px;animation-delay:1.5s">👧</div>
<div class="h an" style="animation-delay:1.8s">Decida<br><span class="se o">em família.</span></div><div class="s an" style="animation-delay:2.4s">Com o Família Unida, a conversa continua em casa.</div>${rod('#141c26')}`,
};
fs.mkdirSync(saida, { recursive: true });
const cp = (a, b) => fs.copyFileSync(a, path.join(saida, b));
cp(path.join(FOT, 'elaine_estudio_sorriso_1.jpg'), 'f1.jpg'); cp(path.join(FOT, 'elaine_estudio_sorriso_2.jpg'), 'f2.jpg'); cp(path.join(FOT, 'elaine_estudio_sorriso_3.jpg'), 'f3.jpg');
for (const w of ['400', '500', '700']) cp(path.join(MAR, `neuetra-${w}.woff2`), `neuetra-${w}.woff2`); cp(path.join(MAR, 'sem-simbolo.svg'), 'sem-simbolo.svg');
for (const [id, corpo] of Object.entries(P)) {
  if (so.length && !so.includes(id)) continue;
  const tmp = fs.mkdtempSync(path.join(saida, id + '_')); const n = FPS * SEG;
  for (let k = 0; k < n; k++) {
    const t = Math.round(k * 1000 / FPS);
    const html = `<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&display=block" rel="stylesheet"><style>${base}</style></head><body>${corpo}
<script>document.fonts.ready.then(()=>{document.getAnimations().forEach(a=>{a.pause();a.currentTime=${t}});window.quadro&&window.quadro(${t})})</script></body></html>`;
    const f = path.join(saida, id + '_f.html'); fs.writeFileSync(f, html);
    execFileSync(chrome, ['--headless=new', '--disable-gpu', '--hide-scrollbars', '--allow-file-access-from-files', '--window-size=1080,1350', '--virtual-time-budget=4000', '--screenshot=' + path.join(tmp, String(k).padStart(3, '0') + '.png'), 'file://' + f], { stdio: 'ignore' });
  }
  execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-framerate', String(FPS), '-i', path.join(tmp, '%03d.png'), '-vf', 'format=yuv420p', '-c:v', 'libx264', '-crf', '21', '-movflags', '+faststart', '-an', path.join(saida, id + '.mp4')]);
  execFileSync('sips', ['-s', 'format', 'jpeg', '-s', 'formatOptions', '88', path.join(tmp, String(n - 1).padStart(3, '0') + '.png'), '--out', path.join(saida, id + '.jpg')], { stdio: 'ignore' });
  fs.rmSync(tmp, { recursive: true }); fs.unlinkSync(path.join(saida, id + '_f.html')); console.log(id);
}
