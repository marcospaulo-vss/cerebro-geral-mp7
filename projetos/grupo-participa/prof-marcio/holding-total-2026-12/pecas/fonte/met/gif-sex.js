// tipo: script · atualizado: 2026-12-11
// GIFs dos grupos antigos do Meteórico da base (Onda 3 HT34), no padrão aprovado em 08/12 (um modelo por horário, foto parada,
// só texto e elementos se mexem). Identidade do HT sem citar Holding Total: fundo escuro, laranja #ff7a1a, Montserrat.
// Saída: <id>.mp4 (1080x1350, 12 qps, 4 s, para gifPlayback no SendFlow) e <id>.jpg (último quadro).
// Uso: node gera-gif.js <saida> [ids...]   (N do 21h15: variável N=123)
const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const [s0, ...so] = process.argv.slice(2); const saida = path.resolve(s0); const H = __dirname, N = process.env.N || '0';
const chrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const FPS = 12, SEG = 4;
const base = `*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1350px;overflow:hidden;font-family:Montserrat,sans-serif;color:#fff;background:#0b0d0c;position:relative}
.o{color:#ff7a1a}.fundo{position:absolute;inset:0;background:radial-gradient(circle at 50% 30%,#2e3633 0,#161b19 50%,#0b0d0c 100%)}
.rod{position:absolute;left:60px;right:60px;bottom:46px;display:flex;justify-content:space-between;font-size:24px;letter-spacing:.12em;color:#9aa39f;font-weight:600}
@keyframes in{from{opacity:0;transform:translateY(40px)}to{opacity:1;transform:none}}@keyframes pop{0%{transform:scale(.3);opacity:0}70%{transform:scale(1.1);opacity:1}100%{transform:scale(1);opacity:1}}
@keyframes pulsa{0%,100%{transform:scale(1)}50%{transform:scale(1.05)}}@keyframes brilho{from{transform:translateX(-150%) skewX(-20deg)}to{transform:translateX(900%) skewX(-20deg)}}
.an{opacity:0;animation:in .6s ease-out forwards}`;
const rod = `<div class="rod"><span>PROF. MARCIO</span><span>SÓ PARA ALUNOS E EX-ALUNOS</span></div>`;
const av = (s, extra = '') => `<div style="width:${s}px;height:${s}px;border-radius:50%;overflow:hidden;background:#2e3633;flex:none;${extra}"><img src="DSC02022_t.png" style="width:${s * 1.5}px;margin-left:${-s * .25}px;margin-top:${s * .02}px"></div>`;
// Sexta 11/12 (dia do convite). Um modelo por horário, pedido do Marcos 11/12 00h4x ("precisa ser enviado com GIF").
// Quadrado 1080x1080 (11/12 01h2x): no WhatsApp o 4:5 com legenda longa aparecia cortado em cima e embaixo; o desenho 1080x1350 entra a 80%.
// e* = grupo atual (exclusivo "Holding em 2027"); a* = grupos antigos. Uso: node gif-sex.js <saida> [ids...]
const st = (c) => `<style>${c}</style><div class="fundo"></div>`;
const btn = (t, top, d = 2.2) => `<div style="position:absolute;left:140px;right:140px;top:${top}px;background:#ff7a1a;color:#0b0d0c;text-align:center;font-size:44px;font-weight:800;border-radius:70px;padding:28px;opacity:0;animation:pop .6s ${d}s forwards,pulsa 1s ${d + .7}s infinite">${t}</div>`;
const sub = (t, top, d = 1.6) => `<div class="an" style="position:absolute;left:60px;right:60px;top:${top}px;font-size:46px;font-weight:600;line-height:1.25;text-align:center;animation-delay:${d}s">${t}</div>`;
const big = (t, top, fs = 140, d = .2) => `<div class="an" style="position:absolute;left:60px;right:60px;top:${top}px;font-size:${fs}px;font-weight:800;line-height:.95;letter-spacing:-.04em;animation-delay:${d}s">${t}</div>`;
const cad = (top, d = 1) => `<div style="position:absolute;left:390px;top:${top}px;width:300px;height:330px"><div style="position:absolute;left:55px;top:0;width:190px;height:220px;border:30px solid #ff7a1a;border-bottom:0;border-radius:100px 100px 0 0;transform:translateY(-70px);animation:fecha .5s ${d}s ease-in forwards"></div><div style="position:absolute;left:0;top:130px;width:300px;height:200px;background:#ff7a1a;border-radius:30px"></div><div style="position:absolute;left:135px;top:190px;width:30px;height:70px;background:#0b0d0c;border-radius:15px"></div></div><style>@keyframes fecha{to{transform:translateY(0)}}</style>`;
const relogio = (top, de, ate, d = .6, dur = 2.4, cor = '#ff7a1a') => `<div style="position:absolute;left:340px;top:${top}px;width:400px;height:400px;border-radius:50%;border:16px solid ${cor};animation:pop .6s .1s both">
<div style="position:absolute;left:176px;top:60px;width:16px;height:132px;background:#fff;border-radius:8px;transform-origin:8px 132px;transform:rotate(${de}deg);animation:pt ${dur}s ${d}s ease-in-out forwards"></div>
<div style="position:absolute;left:174px;top:174px;width:20px;height:20px;border-radius:50%;background:#fff"></div></div><style>@keyframes pt{to{transform:rotate(${ate}deg)}}</style>`;
const P = {
// ===== GRUPO ATUAL (exclusivo) =====
// 07h33 cinco perguntas: os números de 1 a 5 acendem um a um.
e0733: st(`.n{position:absolute;top:640px;width:150px;height:150px;border-radius:26px;background:#1f2725;border:5px solid #3a4441;font-size:84px;font-weight:800;color:#5d6764;display:flex;align-items:center;justify-content:center;animation:acende .4s forwards}
@keyframes acende{to{background:#ff7a1a;border-color:#ff7a1a;color:#0b0d0c}}`) + big('<span class="o">5 perguntas</span><br>para a holding<br>que você já<br>entregou.', 110, 112)
 + [1,2,3,4,5].map((n,i)=>`<div class="n" style="left:${75+i*190}px;animation-delay:${.9+i*.35}s">${n}</div>`).join('')
 + sub('Às 9h eu mostro<br><span class="o">o que muda nas respostas.</span>', 900, 2.9) + rod,
// 08h33 porta fechou: cadeado fecha.
e0833: st('') + big('A porta<br><span class="o">fechou.</span>', 110, 170) + cad(520, 1) + sub('Às 9h o vídeo chega aqui.<br><span class="o">Deixe o celular por perto.</span>', 960, 1.8) + rod,
// 09h00 o vídeo: tela com play pulsando e barra correndo.
e0900: st(`.tela{position:absolute;left:90px;right:90px;top:430px;height:500px;border-radius:30px;background:#1f2725;border:5px solid #3a4441;overflow:hidden}
.pl{position:absolute;left:50%;top:50%;width:190px;height:190px;margin:-95px 0 0 -95px;border-radius:50%;background:#ff7a1a;animation:pop .6s .8s both,pulsa 1s 1.4s infinite}
.pl:after{content:"";position:absolute;left:72px;top:52px;border-left:70px solid #0b0d0c;border-top:44px solid transparent;border-bottom:44px solid transparent}
.br{position:absolute;left:0;bottom:0;height:16px;width:0;background:#ff7a1a;animation:enche 3s 1s linear forwards}@keyframes enche{to{width:70%}}`)
 + big('<span class="o">9h.</span> A resposta<br>chegou.', 100, 120) + `<div class="tela"><div class="pl"></div><div class="br"></div></div>` + sub('O que mudou no modelo de três células.<br><span class="o">Assista do começo.</span>', 990, 1.8) + rod,
// 09h07 o convite: ingresso sobe e o carimbo do Grupo de Orientação bate.
e0907: st(`.tk{position:absolute;left:90px;right:90px;top:1400px;background:#f4efe6;color:#0b0d0c;border-radius:30px;padding:50px;animation:sobe .8s .5s cubic-bezier(.2,1.2,.4,1) forwards}@keyframes sobe{to{top:400px}}
.tk b{display:block;font-size:84px;font-weight:800;letter-spacing:-.03em}.tk span{display:block;font-size:38px;font-weight:700;color:#5d6764;margin-top:10px}
.sel{position:absolute;left:520px;top:690px;width:440px;padding:22px;border:8px solid #ff7a1a;border-radius:20px;color:#ff7a1a;font-size:38px;font-weight:800;text-align:center;transform:rotate(-8deg) scale(3);opacity:0;animation:bate .4s 1.8s forwards}@keyframes bate{to{transform:rotate(-8deg) scale(1);opacity:1}}`)
 + big('O convite<br><span class="o">é seu.</span>', 100, 130) + `<div class="tk"><b>HOLDING TOTAL</b><span>18 a 20 de dezembro · ao vivo pelo Zoom</span></div><div class="sel">+ GRUPO DE ORIENTAÇÃO 2027</div>`
 + sub('Só para quem está neste grupo.<br><span class="o">Até as 19h.</span>', 1000, 2.4) + rod,
// 10h33 não viu às 9h: relógio anda das 9h às 10h30.
e1033: st('') + big('Não viu<br>às <span class="o">9h?</span>', 100, 150) + relogio(480, 270, 360 + 15) + sub('O vídeo segue no ar.<br><span class="o">Assista do começo.</span>', 960, 2.6) + rod,
// 14h07 três perguntas: perguntas em balão e as respostas carimbadas.
e1407: st(`.q{position:absolute;left:60px;right:60px;height:150px;border-radius:24px;background:#1f2c34;display:flex;align-items:center;padding:0 36px;font-size:40px;font-weight:700;opacity:0;animation:in .5s forwards}
.q i{font-style:normal;margin-left:auto;color:#0b0d0c;background:#ff7a1a;border-radius:40px;padding:10px 26px;font-size:36px;font-weight:800;opacity:0;animation:pop .4s forwards}`)
 + big('Três perguntas.<br><span class="o">Três respostas.</span>', 110, 100)
 + [['Sou do time ativo?','Serve'],['Ainda não atuo?','Consegue'],['E se eu não gostar?','Reembolso']].map(([q,r],k)=>`<div class="q" style="top:${440+k*190}px;animation-delay:${.6+k*.6}s">${q}<i style="animation-delay:${1+k*.6}s">${r}</i></div>`).join('')
 + sub('Grupo de Orientação 2027<br><span class="o">até as 19h.</span>', 1040, 2.8) + rod,
// 17h03 áudio: ondas de som.
e1703: st(`.w{position:absolute;bottom:0;width:44px;border-radius:22px;background:#ff7a1a;animation:onda .6s ease-in-out infinite alternate}@keyframes onda{from{height:40px}to{height:260px}}`)
 + big('A coisa que eu<br><span class="o">não falei</span><br>no vídeo.', 110, 120)
 + `<div style="position:absolute;left:100px;right:100px;top:560px;height:280px">${Array.from({length:14},(_,i)=>`<div class="w" style="left:${i*62}px;animation-delay:${(i%5)*.12}s"></div>`).join('')}</div>`
 + btn('▶ Ouça o áudio abaixo', 960, 1.4) + rod,
// 17h07 prazo 19h: barra esvaziando até 19h.
e1707: st(`.bar{position:absolute;left:60px;right:60px;top:700px;height:40px;border-radius:30px;background:#2e3633;overflow:hidden}.bar i{display:block;height:100%;width:100%;background:#ff7a1a;animation:esv 3s .6s ease-in forwards}@keyframes esv{to{width:6%}}
.bl{position:absolute;left:60px;right:60px;top:770px;display:flex;justify-content:space-between;font-size:32px;color:#9aa39f;font-weight:700}`)
 + big('Só até<br><span class="o">19h.</span>', 110, 200) + `<div class="bar"><i></i></div><div class="bl"><span>AGORA</span><span class="o">19H · SAI DA PÁGINA</span></div>`
 + sub('O lugar no Grupo de Orientação 2027<br><span class="o">não volta depois.</span>', 900, 2) + rod,
// 18h57 prorrogado: relógio corre até 23h59 e carimbo.
e1857: st(`.sel{position:absolute;left:150px;right:150px;top:930px;padding:24px;border:10px solid #ff7a1a;border-radius:24px;color:#ff7a1a;font-size:80px;font-weight:800;text-align:center;letter-spacing:.06em;transform:rotate(-6deg) scale(3);opacity:0;animation:bate .4s 2.4s forwards}@keyframes bate{to{transform:rotate(-6deg) scale(1);opacity:1}}`)
 + big('Estendi até<br><span class="o">23h59.</span>', 100, 140) + relogio(440, 0, 360 * 2 + 355, .5, 1.8) + `<div class="sel">PRORROGADO</div>` + rod,
// 21h03 faltam menos de 3 horas: contagem regressiva.
e2103: st(`.cnt{position:absolute;left:0;right:0;top:420px;text-align:center;font-size:250px;font-weight:800;letter-spacing:-.04em;color:#ff7a1a;font-variant-numeric:tabular-nums}`)
 + big('Faltam menos de', 150, 90) + `<div class="cnt" id="c">2:56:59</div>`
 + sub('Às 23h59 o Grupo de Orientação 2027<br><span class="o">sai da página.</span>', 840, 1.2) + btn('Garantir agora', 1060, 1.8) + rod
 + `<script>window.quadro=t=>{const s=2*3600+56*60+59-Math.floor(t/1000);document.getElementById('c').textContent=Math.floor(s/3600)+':'+String(Math.floor(s%3600/60)).padStart(2,'0')+':'+String(s%60).padStart(2,'0')}</script>`,
// 23h03 última hora.
e2303: st(`.cnt{position:absolute;left:0;right:0;top:470px;text-align:center;font-size:260px;font-weight:800;letter-spacing:-.04em;font-variant-numeric:tabular-nums;animation:pulsa 1s infinite}`)
 + big('Última<br><span class="o">hora.</span>', 100, 170) + `<div class="cnt o" id="c">56:59</div>`
 + sub('Às 23h59 sai da página<br><span class="o">e desta vez não volta.</span>', 860, 1) + rod
 + `<script>window.quadro=t=>{const s=56*60+59-Math.floor(t/1000);document.getElementById('c').textContent=String(Math.floor(s/60)).padStart(2,'0')+':'+String(s%60).padStart(2,'0')}</script>`,
// 23h59 encerrado.
e2359: st(`.ck{position:absolute;left:390px;top:470px;width:300px;height:300px;border-radius:50%;background:#ff7a1a;animation:pop .6s .6s both}.ck:after{content:"";position:absolute;left:92px;top:60px;width:80px;height:150px;border:solid #0b0d0c;border-width:0 34px 34px 0;transform:rotate(45deg)}`)
 + big('Encerrado.', 130, 150) + `<div class="ck"></div>` + sub('Obrigado por esta semana.<br><span class="o">Dia 18, às 10h, no Zoom.</span>', 880, 1.4) + rod,
// ===== GRUPOS ANTIGOS =====
// 07h03 bom dia: a porta fecha em 1h27.
a0703: st(`.bar{position:absolute;left:60px;right:60px;top:760px;height:34px;border-radius:30px;background:#2e3633;overflow:hidden}.bar i{display:block;height:100%;width:100%;background:#ff7a1a;animation:esv 3s .6s ease-in forwards}@keyframes esv{to{width:35%}}
.bl{position:absolute;left:60px;right:60px;top:820px;display:flex;justify-content:space-between;font-size:30px;color:#9aa39f;font-weight:700}`)
 + `<div class="an" style="position:absolute;left:60px;top:120px;font-size:54px;font-weight:600;color:#c9d0cd">Bom dia.</div>` + big('Hoje,<br><span class="o">9h.</span>', 220, 210, .4)
 + `<div class="bar"><i></i></div><div class="bl"><span>AGORA</span><span class="o">8H30 · A PORTA FECHA</span></div>` + btn('Entrar no grupo', 980, 2) + rod,
// 08h03 faltam 27 minutos: contagem.
a0803: st(`.cnt{position:absolute;left:0;right:0;top:300px;text-align:center;font-size:330px;font-weight:800;letter-spacing:-.05em;color:#ff7a1a;font-variant-numeric:tabular-nums}`)
 + big('Faltam', 110, 110) + `<div class="cnt" id="c">27:00</div>`
 + sub('Às 8h30 a porta do grupo fecha.<br><span class="o">Às 9h, o vídeo.</span>', 760, 1) + btn('Entrar agora', 1000, 1.6) + rod
 + `<script>window.quadro=t=>{const s=27*60-Math.floor(t/1000);document.getElementById('c').textContent=String(Math.floor(s/60)).padStart(2,'0')+':'+String(s%60).padStart(2,'0')}</script>`,
// 08h33 obrigado, porta fechou: avatares preenchem e cadeado.
a0833: st(`.p{position:absolute;width:110px;height:110px;border-radius:50%;background:#3a4441;opacity:0;animation:pop .3s forwards}`)
 + big('Obrigado a<br>cada um que<br><span class="o">entrou.</span>', 100, 120)
 + Array.from({length:12},(_,i)=>`<div class="p" style="left:${95+(i%6)*150}px;top:${520+Math.floor(i/6)*140}px;animation-delay:${.5+i*.08}s;${i%4==1?'background:#ff7a1a':''}"></div>`).join('')
 + sub('A porta fechou.<br><span class="o">Às 9h eu estou lá com vocês.</span>', 880, 1.8) + rod,
// 12h06 o convite para quem ficou fora: três células, a do meio atualizada; Holding Total 18 a 20/12.
a1206: st(`.cl{position:absolute;top:470px;width:290px;height:300px;border-radius:30px;background:#1f2725;border:5px solid #3a4441;display:flex;flex-direction:column;align-items:center;justify-content:center;opacity:0;animation:in .5s forwards}
.cl b{font-size:110px;font-weight:800;color:#5d6764;line-height:1}.cl span{font-size:28px;font-weight:700;color:#9aa39f;letter-spacing:.08em;margin-top:8px}
.m{animation:in .5s forwards,vira .5s 1.4s forwards}@keyframes vira{to{background:#ff7a1a;border-color:#ff7a1a}}.m b,.m span{animation:pr .1s 1.6s forwards}@keyframes pr{to{color:#0b0d0c}}`)
 + big('O que mudou<br>em agosto,<br><span class="o">ao vivo.</span>', 90, 110)
 + `<div class="cl" style="left:60px;animation-delay:.6s"><b>1</b><span>CÉLULA</span></div><div class="cl m" style="left:395px;animation-delay:.8s"><b>2</b><span>ATUALIZADA</span></div><div class="cl" style="left:730px;animation-delay:1s"><b>3</b><span>CÉLULA</span></div>`
 + sub('<b>Holding Total</b> · 18 a 20 de dezembro<br><span class="o">ao vivo pelo Zoom</span>', 830, 2) + btn('Quero me inscrever', 1040, 2.6) + rod,
// 14h21 três perguntas: cartas viram de "?" para a resposta.
a1421: st(`.c{position:absolute;top:470px;width:290px;height:400px;perspective:1200px}.f,.v{position:absolute;inset:0;border-radius:30px;display:flex;align-items:center;justify-content:center;text-align:center;backface-visibility:hidden;font-weight:800}
.f{background:#1f2725;border:5px solid #3a4441;font-size:170px;color:#ff7a1a;animation:f1 .6s forwards}.v{background:#ff7a1a;color:#0b0d0c;font-size:44px;padding:20px;transform:rotateY(180deg);animation:f2 .6s forwards}
@keyframes f1{to{transform:rotateY(-180deg)}}@keyframes f2{to{transform:rotateY(0)}}`)
 + big('As três<br>perguntas<br><span class="o">de sempre.</span>', 90, 110)
 + [['Sou do time ativo','Serve.'],['Já fiz o HT','Vale de novo.'],['E se eu não gostar','Reembolso.']].map(([q,r],k)=>`<div class="c" style="left:${60+k*335}px"><div class="f" style="animation-delay:${1.2+k*.5}s">?</div><div class="v" style="animation-delay:${1.2+k*.5}s">${r}</div></div>`).join('')
 + sub('Ao vivo, sem gravação.<br><span class="o">18 a 20 de dezembro.</span>', 940, 2.8) + rod,
// 16h12 cinco perguntas para a holding entregue: lista com caixinhas marcando.
a1612: st(`.l{position:absolute;left:90px;right:60px;height:86px;display:flex;align-items:center;font-size:40px;font-weight:700;opacity:0;animation:in .4s forwards}
.l i{flex:none;width:66px;height:66px;border-radius:14px;border:5px solid #ff7a1a;margin-right:30px;position:relative}.l i:after{content:"";position:absolute;left:18px;top:2px;width:18px;height:38px;border:solid #ff7a1a;border-width:0 9px 9px 0;transform:rotate(45deg) scale(0);animation:ok .3s forwards;animation-delay:inherit}
@keyframes ok{to{transform:rotate(45deg) scale(1)}}`)
 + big('Sua holding<br>passa nas<br><span class="o">5 perguntas?</span>', 90, 110)
 + ['Função de cada célula','Patrimônio separado do risco','Atos separados, com critério','Doação de quotas','Longe da linha do fisco'].map((t,k)=>`<div class="l" style="top:${490+k*104}px;animation-delay:${.7+k*.4}s"><i style="animation-delay:${1+k*.4}s"></i>${t}</div>`).join('')
 + sub('<span class="o">Holding Total · 18 a 20/12</span>', 1060, 3) + rod,
// 17h21 o preferido e o preterido: "preterido" riscado vira "preferido".
a1721: st(`.w{position:absolute;left:60px;right:60px;top:560px;text-align:center;font-size:150px;font-weight:800;letter-spacing:-.04em}
.x1{color:#5d6764;animation:some .3s 2s forwards}.x1:after{content:"";position:absolute;left:10%;top:52%;height:16px;width:0;background:#ff7a1a;animation:risca .6s 1.2s forwards}@keyframes risca{to{width:80%}}@keyframes some{to{opacity:0}}
.x2{color:#ff7a1a;opacity:0;animation:pop .5s 2.2s forwards}`)
 + big('Quando o cliente<br>chegar em janeiro,<br>você vai ser o', 110, 84)
 + `<div class="w x1">preterido</div><div class="w x2">preferido</div>` + sub('com o desenho de agora?', 820, 2.8) + rod,
// 21h09 resumo da noite: lua e cartão-resumo.
a2109: st(`.lua{position:absolute;right:90px;top:100px;width:170px;height:170px;border-radius:50%;box-shadow:-40px 10px 0 0 #ff7a1a;animation:pop .7s .2s both}
.r{position:absolute;left:60px;right:60px;height:110px;border-bottom:3px solid #2e3633;display:flex;align-items:center;justify-content:space-between;font-size:44px;font-weight:700;opacity:0;animation:in .4s forwards}.r span{color:#9aa39f;font-size:34px}`)
 + big('O resumo<br><span class="o">da noite.</span>', 110, 130)
 + [['Holding Total','imersão'],['18 a 20/12','sex a dom'],['10h às 18h','ao vivo'],['Zoom','sem gravação']].map(([a,b],k)=>`<div class="r" style="top:${450+k*120}px;animation-delay:${.7+k*.35}s">${a}<span>${b}</span></div>`).join('')
 + btn('Começar 2027 com o desenho atual', 1000, 2.4).replace('font-size:44px','font-size:36px') + rod,
};
fs.mkdirSync(saida, { recursive: true }); fs.copyFileSync(path.join(H, 'DSC02022_t.png'), path.join(saida, 'DSC02022_t.png'));
for (const [id, corpo] of Object.entries(P)) {
  if (so.length && !so.includes(id)) continue;
  const tmp = fs.mkdtempSync(path.join(saida, id + '_')); const n = FPS * SEG;
  for (let k = 0; k < n; k++) {
    const t = Math.round(k * 1000 / FPS);
    const html = `<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@500;600;700;800&display=block" rel="stylesheet"><style>${base}html,body{height:1080px!important;background:radial-gradient(circle at 50% 35%,#2e3633 0,#161b19 50%,#0b0d0c 100%)!important}.fundo{display:none}</style></head><body><div style="position:absolute;left:108px;top:0;width:1080px;height:1350px;transform:scale(.8);transform-origin:0 0">${corpo}</div>
<script>document.fonts.ready.then(()=>{document.getAnimations().forEach(a=>{a.pause();a.currentTime=${t}});window.quadro&&window.quadro(${t})})</script></body></html>`;
    const f = path.join(saida, id + '_f.html'); fs.writeFileSync(f, html);
    execFileSync(chrome, ['--headless=new', '--disable-gpu', '--hide-scrollbars', '--allow-file-access-from-files', '--window-size=1080,1080', '--virtual-time-budget=4000', '--screenshot=' + path.join(tmp, String(k).padStart(3, '0') + '.png'), 'file://' + f], { stdio: 'ignore' });
  }
  execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-framerate', String(FPS), '-i', path.join(tmp, '%03d.png'), '-vf', 'format=yuv420p', '-c:v', 'libx264', '-crf', '21', '-movflags', '+faststart', '-an', path.join(saida, id + '.mp4')]);
  execFileSync('sips', ['-s', 'format', 'jpeg', '-s', 'formatOptions', '88', path.join(tmp, String(n - 1).padStart(3, '0') + '.png'), '--out', path.join(saida, id + '.jpg')], { stdio: 'ignore' });
  fs.rmSync(tmp, { recursive: true }); fs.unlinkSync(path.join(saida, id + '_f.html')); console.log(id);
}
