// REPLAY (12/11) v4: novo padrão visual pedido pelo Marcos Paulo (modelos "Faturando com Anúncios"): a mensagem vai na IMAGEM,
// tipografia condensada gigante que estoura a margem, card arredondado, selo do Seminário no topo, AO VIVO AGORA vermelho com thumb.
// Cores do PB (laranja #EF7D00 e preto). Fotos: cenas da família (Artlist) e recortes dos especialistas.
// Uso: node gera-arte-replay-v4.js <saida> <pasta das fotos> [ids...]   (estáticas em .jpg, animadas também em .mp4)
const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const [OUT, FOTOS] = process.argv.slice(2); const SO = process.argv.slice(4);
const chrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const RP = path.resolve(__dirname, '../../../referencias/fotos/recortes-pb');
fs.mkdirSync(OUT, { recursive: true });
for (const f of fs.readdirSync(FOTOS)) if (f.endsWith('.png')) fs.copyFileSync(path.join(FOTOS, f), path.join(OUT, f));
for (const f of ['bernadete_cardoso.png', 'anthony_sodre.png', 'bruno_couto.png']) fs.copyFileSync(path.join(RP, f), path.join(OUT, f));
const GENTE = { bernadete: { f: 'bernadete_cardoso.png', W: 1080, H: 1080, fx: 545, ft: 345, fh: 285 },
  anthony: { f: 'anthony_sodre.png', W: 906, H: 779, fx: 408, ft: 127, fh: 283 }, bruno: { f: 'bruno_couto.png', W: 1080, H: 1080, fx: 538, ft: 423, fh: 302 } };
// trio de especialistas: centros x, topo da cabeça y, altura do rosto, caixa
const trio = (ordem, xs, y0, face, bw, bh, bt = 50) => ordem.map((p, i) => { const q = GENTE[p], k = face / q.fh, x = xs[i];
  return `<div class="a" style="left:${x - bw / 2}px;top:${y0 - bt}px;width:${bw}px;height:${bh}px;overflow:hidden;z-index:${i === 1 ? 4 : 3}"><img class="a" src="${q.f}" style="left:${bw / 2 - q.fx * k}px;top:${bt - q.ft * k}px;width:${q.W * k}px;height:${q.H * k}px;-webkit-mask-image:linear-gradient(to bottom,#000 62%,transparent 98%)"></div>`; }).join('');
const CSS = `*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1080px;overflow:hidden;background:#0b0a09;font-family:Barlow,sans-serif;color:#fff}
.a{position:absolute}.o{color:#EF7D00}.r{color:#E3262E}
.card{left:34px;top:34px;width:1012px;height:1012px;border-radius:52px;overflow:hidden}
.c{font-family:'Barlow Condensed';font-weight:800;text-transform:uppercase;line-height:.86;white-space:nowrap;letter-spacing:-1px}
.lock{left:0;width:1080px;top:86px;display:flex;flex-direction:column;align-items:center;z-index:9}
.pill{border:3px solid currentColor;border-radius:999px;padding:5px 22px 4px;font-weight:700;font-size:20px;letter-spacing:7px}
.lock .l1{font-family:'Barlow Condensed';font-weight:800;font-size:72px;line-height:.88;margin-top:10px}
.lock .l2{font-family:'Barlow Condensed';font-weight:800;font-size:72px;line-height:.88}
.grad{background:linear-gradient(180deg,#fff 0%,#e9e9e9 55%,#cfcfcf 100%);-webkit-background-clip:text;color:transparent}
.chip{display:inline-flex;align-items:center;gap:22px;background:linear-gradient(180deg,#fff,#e6e6e6);color:#141414;border-radius:24px;padding:26px 40px;box-shadow:0 10px 40px rgba(0,0,0,.35)}
.bar{width:3px;align-self:stretch;background:#EF7D00}
.cta{display:inline-flex;align-items:center;gap:14px;font-weight:800;font-size:34px;letter-spacing:1px;text-transform:uppercase}
.btn{background:#EF7D00;color:#141414;border-radius:16px;padding:22px 40px}`;
const HEAD = `<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Barlow:wght@500;600;700;800&family=Barlow+Condensed:wght@700;800;900&display=swap" rel="stylesheet"><style>${CSS}</style></head><body>`;
const lock = (c1 = '#EF7D00', c2 = '#fff', pc = '#fff', top = 86) => `<div class="a lock" style="top:${top}px"><span class="pill" style="color:${pc}">SEMINÁRIO</span><span class="l1" style="color:${c1}">PATRIMÔNIO</span><span class="l2" style="color:${c2}">BRASIL</span></div>`;
const bell = '<svg width="40" height="40" viewBox="0 0 24 24" fill="currentColor"><path d="M12 22a2.5 2.5 0 0 0 2.45-2h-4.9A2.5 2.5 0 0 0 12 22zm7-6V11a7 7 0 0 0-5.5-6.84V3.5a1.5 1.5 0 0 0-3 0v.66A7 7 0 0 0 5 11v5l-2 2v1h18v-1z"/></svg>';
const chat = '<svg width="40" height="40" viewBox="0 0 24 24" fill="currentColor"><path d="M4 4h16a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2H8l-4 4V6a2 2 0 0 1 2-2z" transform="translate(-2 0)"/></svg>';
const clock = '<svg width="44" height="44" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4"><circle cx="12" cy="12" r="9.5"/><path d="M12 7v5l3.5 2"/></svg>';
const send = '<svg width="56" height="56" viewBox="0 0 24 24" fill="none" stroke="#141414" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M22 2 11 13"/><path d="M22 2 15 22l-4-9-9-4z"/></svg>';
// cada peça: html (com a função render(t) em JS) e duração (0 = estática)
const P = {
 // 11h30 · É HOJE (modelo 5): família à esquerda, É HOJE gigante à direita
 hoje: { dur: 0, html: `<img class="a" src="n_hoje.png" style="left:-250px;top:0;width:1080px;height:1080px;object-fit:cover;object-position:50% 50%;filter:brightness(1.15)">
  <div class="a" style="left:0;top:0;width:1080px;height:1080px;background:linear-gradient(90deg,rgba(11,10,9,0) 30%,rgba(11,10,9,.8) 50%,#0b0a09 62%),linear-gradient(0deg,rgba(11,10,9,.9) 0%,rgba(11,10,9,0) 22%)"></div>
  <div class="a" style="left:470px;top:110px;width:560px;display:flex;flex-direction:column;align-items:center">
   <span class="pill" style="color:#fff">SEMINÁRIO</span><span class="c o" style="font-size:72px;margin-top:10px">PATRIMÔNIO</span><span class="c" style="font-size:72px">BRASIL</span>
   <span class="c grad" style="font-size:250px;margin-top:40px">É HOJE</span>
   <div style="margin-top:26px;display:flex;align-items:center;gap:18px;background:rgba(255,255,255,.08);border:2px solid rgba(255,255,255,.18);border-radius:18px;padding:16px 26px"><span class="c o" style="font-size:52px">DE NOVO</span><span style="color:#fff">${clock}</span><span class="c" style="font-size:52px">19H30</span></div>
   <span style="margin-top:22px;font-weight:600;font-size:30px;text-align:center;line-height:1.25;color:#e7e7e7">Não viu ontem? Assista hoje,<br>com a família.</span></div>
  <div class="a" style="left:0;width:1080px;top:948px;text-align:center"><span class="cta btn">${chat} NO CHAT, COMENTE <span style="color:#fff">EU VOU</span></span></div>` },
 // 12h30 · enquete (modelo 1): card laranja, DÚVIDA? gigante estourando
 enquete: { dur: 0, html: `<div class="a card" style="background:radial-gradient(ellipse at 50% 30%,#ff9a2e 0%,#EF7D00 45%,#c95f00 100%)"></div>
  ${lock('#141414', '#fff', '#fff')}
  <div class="a c" style="left:0;width:1080px;text-align:center;top:405px;font-size:118px;color:#141414">QUAL É A SUA</div>
  <div class="a c grad" style="left:-60px;width:1200px;text-align:center;top:505px;font-size:330px;text-shadow:none">DÚVIDA?</div>
  <div class="a" style="left:0;width:1080px;top:830px;text-align:center"><span class="c" style="font-size:58px">RESPONDA A ENQUETE 👇</span></div>
  <div class="a" style="left:0;width:1080px;top:905px;text-align:center;font-weight:700;font-size:30px;color:#2a1600">Hoje, 19h30, os especialistas respondem ao vivo</div>` },
 // 15h · com a família (modelo 2): card escuro, texto estourando, caixa laranja com ícone
 familia: { dur: 0, html: `<div class="a card" style="background:#141110"><img class="a" src="n_familia.png" style="left:0;top:0;width:1012px;height:1012px;object-fit:cover;opacity:.42"><div class="a" style="left:0;top:0;width:1012px;height:1012px;background:linear-gradient(180deg,#141110 8%,rgba(20,17,16,.55) 45%,#141110 92%)"></div></div>
  ${lock()}
  <div class="a c grad" style="left:-40px;width:1160px;text-align:center;top:360px;font-size:190px">HOJE É PARA</div>
  <div class="a c o" style="left:0;width:1080px;text-align:center;top:530px;font-size:150px">ASSISTIR JUNTO</div>
  <div class="a" style="left:170px;top:770px;width:740px;height:300px;background:#EF7D00;border-radius:34px"></div>
  <div class="a" style="left:470px;top:705px;width:140px;height:140px;border-radius:50%;background:#fff;display:flex;align-items:center;justify-content:center;box-shadow:0 8px 30px rgba(0,0,0,.35)">${send}</div>
  <div class="a" style="left:170px;width:740px;top:870px;text-align:center;color:#141414;font-family:'Barlow Condensed';font-weight:800;font-size:46px;line-height:1.02">MANDE O LINK PARA QUEM<br>DECIDE COM VOCÊ ❤️</div>` },
 // 17h · sua pergunta ao vivo (especialistas)
 duvidas: { dur: 0, html: `<img class="a" src="b_duvidas.png" style="left:0;top:0;width:1080px;height:1080px;object-fit:cover;opacity:.55">
  <div class="a" style="left:0;top:0;width:1080px;height:1080px;background:linear-gradient(180deg,#0b0a09 30%,rgba(11,10,9,.35) 60%,rgba(11,10,9,.9) 92%)"></div>
  ${lock('#EF7D00', '#fff', '#fff', 60)}
  <div class="a c grad" style="left:-40px;width:1160px;text-align:center;top:300px;font-size:200px">SUA PERGUNTA</div>
  <div class="a c o" style="left:0;width:1080px;text-align:center;top:470px;font-size:120px">RESPONDIDA AO VIVO</div>
  ${trio(['anthony', 'bernadete', 'bruno'], [250, 540, 830], 700, 165, 360, 330)}
  <div class="a" style="left:0;width:1080px;top:960px;text-align:center;z-index:6"><span class="cta btn">${chat} HOJE, 19H30 · ESCREVA NO CHAT</span></div>` },
 // 18h30 · falta 1 hora (modelo 3 "É AMANHÃ")
 '1hora': { dur: 0, html: `<div class="a card" style="background:#141110"></div>${lock()}
  <div class="a c o" style="left:-70px;width:1220px;text-align:center;top:330px;font-size:345px">FALTA 1H</div>
  <div class="a" style="left:0;width:1080px;top:690px;text-align:center"><div class="chip"><span class="c o" style="font-size:64px">19H30</span><span class="bar"></span><span style="font-weight:700;font-size:31px;line-height:1.15;text-align:left">O encontro de ontem de novo,<br><b>com as dúvidas respondidas ao vivo</b></span></div></div>
  <div class="a" style="left:0;width:1080px;top:880px;text-align:center"><span class="cta" style="font-size:36px">${bell} ATIVE O LEMBRETE · COMENTE <span class="o">&nbsp;AGUARDANDO</span></span></div>` },
 // 19h · a sala está aberta (modelo 7, foto cheia)
 sala: { dur: 0, html: `<div class="a" style="left:0;top:0;width:1080px;height:1080px;background:#EF7D00"></div>
  <div class="a card" style="left:22px;top:22px;width:1036px;height:1036px"><img class="a" src="n_sala.png" style="left:0;top:-170px;width:1036px;height:1036px;object-fit:cover;object-position:50% 40%;filter:brightness(1.3)"><div class="a" style="left:0;top:0;width:1036px;height:1036px;background:linear-gradient(180deg,rgba(11,10,9,0) 25%,rgba(11,10,9,.55) 52%,#0b0a09 72%)"></div></div>
  <div class="a c" style="left:0;width:1080px;text-align:center;top:575px;font-size:180px">A SALA ESTÁ</div>
  <div class="a c o" style="left:0;width:1080px;text-align:center;top:725px;font-size:180px">ABERTA</div>
  <div class="a" style="left:0;width:1080px;top:905px;text-align:center"><span class="cta" style="background:#141414;border-radius:16px;padding:18px 34px;border:2px solid #333">ENTRE AGORA E ESCREVA <span class="o">&nbsp;CHEGUEI</span></span></div>` },
 // 19h30 · AO VIVO AGORA (modelos 4, 6, 8 e 9): thumb com os especialistas + AO VIVO AGORA alternando vermelho e branco
 aovivo: { dur: 4, fin: 3.0, html: `<div class="a" style="left:0;top:0;width:1080px;height:1080px;background:#E3262E"></div>
  <div class="a card" style="left:34px;top:34px;background:#0c0d12"></div>
  <div class="a" style="left:190px;top:80px;width:700px;height:394px;border-radius:26px;overflow:hidden;border:3px solid rgba(255,255,255,.85)">
   <img class="a" src="b_aovivo.png" style="left:0;top:0;width:700px;height:394px;object-fit:cover;object-position:50% 70%"><div class="a" style="left:0;top:0;width:700px;height:394px;background:linear-gradient(90deg,rgba(10,10,12,.92) 0%,rgba(10,10,12,.5) 50%,rgba(10,10,12,.1) 100%)"></div>
   ${trio(['bernadete', 'anthony', 'bruno'], [430, 545, 645], 175, 105, 230, 240, 40)}
   <div class="a" style="left:18px;top:16px;background:#EF7D00;color:#141414;font-weight:800;font-size:20px;border-radius:8px;padding:5px 12px">ENCONTRO 3</div>
   <div class="a" style="left:18px;top:56px;font-weight:600;font-size:18px;color:#ddd">📅 12/11 &nbsp;⏰ 19H30</div>
   <div class="a" id="tb" style="right:16px;top:16px;background:#E3262E;color:#fff;font-weight:800;font-size:18px;border-radius:6px;padding:4px 10px">AO VIVO</div>
   <div class="a c" style="left:26px;top:200px;font-size:60px;line-height:.9">A ESTRUTURA<br><span class="o">QUE PROTEGE</span><br>A FAMÍLIA</div></div>
  <div class="a" style="left:0;width:1080px;top:540px;display:flex;justify-content:center;align-items:center;gap:26px"><span id="dot" style="width:46px;height:46px;border-radius:50%;background:#E3262E"></span><span id="w1" class="c r" style="font-size:250px">AO VIVO</span></div>
  <div id="w2" class="a c" style="left:0;width:1080px;text-align:center;top:770px;font-size:300px">AGORA</div>
  <script>window.render=t=>{const a=Math.floor(t/0.5)%2;const W1=document.getElementById('w1'),W2=document.getElementById('w2');W1.style.color=a?'#fff':'#E3262E';W2.style.color=a?'#E3262E':'#fff';
   document.getElementById('dot').style.opacity=0.25+0.75*Math.abs(Math.cos(Math.PI*t*1.2));document.getElementById('dot').style.background=a?'#fff':'#E3262E';document.getElementById('tb').style.opacity=Math.floor(t/0.35)%2?1:.45;
   const s=1+0.025*Math.sin(t*Math.PI*2);W2.style.transform='scale('+s+')';}</script>` },
 // 19h45 · VOCÊ ESTÁ ATRASADO (modelo 7) com a família assistindo
 atrasado: { dur: 4, fin: 3.0, html: `<div class="a" style="left:0;top:0;width:1080px;height:1080px;background:#EF7D00"></div>
  <div class="a card" style="left:22px;top:22px;width:1036px;height:1036px"><img id="ph" class="a" src="n_aovivo.png" style="left:0;top:-170px;width:1036px;height:1036px;object-fit:cover;object-position:50% 62%;filter:brightness(1.3)"><div class="a" style="left:0;top:0;width:1036px;height:1036px;background:linear-gradient(180deg,rgba(11,10,9,0) 25%,rgba(11,10,9,.55) 50%,#0b0a09 70%)"></div></div>
  <div class="a c" style="left:0;width:1080px;text-align:center;top:560px;font-size:175px">VOCÊ ESTÁ</div>
  <div id="at" class="a c o" style="left:0;width:1080px;text-align:center;top:705px;font-size:200px">ATRASADO</div>
  <div class="a" style="left:0;width:1080px;top:905px;text-align:center"><span id="ch" class="cta" style="background:#141414;border-radius:16px;padding:18px 34px;border:2px solid #333;font-size:38px">O ENCONTRO&nbsp;<u class="o">JÁ COMEÇOU!</u></span></div>
  <script>window.render=t=>{document.getElementById('ph').style.transform='scale('+(1.03+0.03*t/4)+')';const p=Math.pow(Math.abs(Math.sin(t*Math.PI*1)),6);
   document.getElementById('at').style.transform='scale('+(1+0.05*p)+')';document.getElementById('at').style.textShadow='0 0 '+(10+40*p)+'px rgba(239,125,0,.65)';}</script>` },
 // 20h15 · AINDA DÁ TEMPO com o casal de mãos dadas, barra correndo
 tempo: { dur: 4, fin: 2.2, html: `<div class="a" style="left:0;top:0;width:1080px;height:1080px;background:#EF7D00"></div>
  <div class="a card" style="left:22px;top:22px;width:1036px;height:1036px"><img id="ph" class="a" src="n_tempo.png" style="left:0;top:-170px;width:1036px;height:1036px;object-fit:cover;object-position:50% 55%;filter:brightness(1.3)"><div class="a" style="left:0;top:0;width:1036px;height:1036px;background:linear-gradient(180deg,rgba(11,10,9,0) 25%,rgba(11,10,9,.55) 50%,#0b0a09 70%)"></div></div>
  <div class="a c" style="left:0;width:1080px;text-align:center;top:540px;font-size:190px">AINDA DÁ</div>
  <div id="tp" class="a c o" style="left:0;width:1080px;text-align:center;top:695px;font-size:230px">TEMPO</div>
  <div class="a" style="left:190px;top:915px;width:700px;height:16px;border-radius:9px;background:#333"><div id="pb" style="height:16px;border-radius:9px;background:#EF7D00;width:30%"></div></div>
  <div class="a" style="left:0;width:1080px;top:948px;text-align:center;font-weight:800;font-size:32px;letter-spacing:1px">AS RESPOSTAS ESTÃO ACONTECENDO AGORA · ENTRE</div>
  <script>window.render=t=>{document.getElementById('ph').style.transform='scale('+(1.03+0.03*t/4)+')';document.getElementById('pb').style.width=(30+60*((t%4)/4))+'%';
   const p=Math.pow(Math.abs(Math.sin(t*Math.PI*1.5)),8);document.getElementById('tp').style.transform='scale('+(1+0.04*p)+')';}</script>` },
 // Sessão (modelo 10, só texto) · só com ordem
 sessao: { dur: 0, html: `<div class="a" style="left:0;top:0;width:1080px;height:1080px;background:radial-gradient(ellipse at 50% 40%,#2a0d00 0%,#120804 55%,#050302 100%)"></div>${lock()}
  <div class="a c" style="left:0;width:1080px;text-align:center;top:370px;font-size:132px;color:#EF7D00">IMPORTANTE:</div>
  <div class="a c" style="left:0;width:1080px;text-align:center;top:490px;font-size:118px">SESSÃO DE VIABILIDADE</div>
  <div class="a c grad" style="left:-40px;width:1160px;text-align:center;top:600px;font-size:270px">ATÉ 23H59</div>
  <div class="a" style="left:0;width:1080px;top:880px;text-align:center;font-weight:600;font-size:32px;line-height:1.3;color:#e8e8e8">A condição de hoje para falar com um especialista<br>sobre o patrimônio da sua família</div>` },
 // API 12h · versão com a cena da sacada (mesmo layout do É HOJE)
 apihoje: { dur: 0, html: null },
};
P.apihoje.html = P.hoje.html.replace('n_hoje.png', 'n_apihoje.png').replace('object-position:30% 50%', 'object-position:62% 50%');
const rec = (id, html, dur, fin) => {
  const f = path.join(OUT, `v4_${id}.html`); fs.writeFileSync(f, HEAD + html + '<script>window.render=window.render||(()=>{});</script></body></html>');
  const shot = (t, o) => { execFileSync(chrome, ['--headless=new', '--disable-gpu', '--hide-scrollbars', '--window-size=1080,1080', '--virtual-time-budget=9000', '--screenshot=' + o, `file://${f}?t=${t}`], { stdio: 'ignore' }); };
  // estático: injeta render(fin) no carregamento
  fs.writeFileSync(f, fs.readFileSync(f, 'utf8').replace('</body>', `<script>render(${fin || 0})</script></body>`));
  const png = path.join(OUT, `pb_rep4_${id}.png`); shot(fin || 0, png);
  execFileSync('sips', ['-s', 'format', 'jpeg', '-s', 'formatOptions', '90', png, '--out', path.join(OUT, `pb_rep4_${id}.jpg`)], { stdio: 'ignore' });
  console.log('ok', id);
};
for (const [id, p] of Object.entries(P)) { if (SO.length && !SO.includes(id)) continue; rec(id, p.html, p.dur, p.fin); }
