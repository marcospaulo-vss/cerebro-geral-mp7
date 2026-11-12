// REPLAY (12/11) v5: segue os modelos do Marcos Paulo de verdade (12/11 12h): QUASE SÓ TEXTO, palavras gigantes que ocupam
// a largura toda e estouram a margem (LIBERADO, É AMANHÃ, AO VIVO AGORA), fundo chapado, selo no topo, um card com a info.
// Foto só na thumb do AO VIVO AGORA. Cada linha grande é ajustada pela largura (fit). 1080 × 1080.
// Uso: node gera-arte-replay-v5.js <saida> <pasta das fotos> [ids...]
const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const [OUT, FOTOS] = process.argv.slice(2); const SO = process.argv.slice(4);
const chrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const RP = path.resolve(__dirname, '../../../referencias/fotos/recortes-pb');
fs.mkdirSync(OUT, { recursive: true });
for (const f of ['b_aovivo.png']) fs.copyFileSync(path.join(FOTOS, f), path.join(OUT, f));
for (const f of ['bernadete_cardoso.png', 'anthony_sodre.png', 'bruno_couto.png']) fs.copyFileSync(path.join(RP, f), path.join(OUT, f));
const GENTE = { bernadete: { f: 'bernadete_cardoso.png', W: 1080, H: 1080, fx: 545, ft: 345, fh: 285 },
  anthony: { f: 'anthony_sodre.png', W: 906, H: 779, fx: 408, ft: 127, fh: 283 }, bruno: { f: 'bruno_couto.png', W: 1080, H: 1080, fx: 538, ft: 423, fh: 302 } };
const trio = (ordem, xs, y0, face, bw, bh, bt) => ordem.map((p, i) => { const q = GENTE[p], k = face / q.fh, x = xs[i];
  return `<div class="a" style="left:${x - bw / 2}px;top:${y0 - bt}px;width:${bw}px;height:${bh}px;overflow:hidden;z-index:${i === 1 ? 4 : 3}"><img class="a" src="${q.f}" style="left:${bw / 2 - q.fx * k}px;top:${bt - q.ft * k}px;width:${q.W * k}px;height:${q.H * k}px;-webkit-mask-image:linear-gradient(to bottom,#000 62%,transparent 98%)"></div>`; }).join('');
const CSS = `*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1080px;overflow:hidden;background:#0b0a09;font-family:Barlow,sans-serif;color:#fff}
.a{position:absolute}.card{left:34px;top:34px;width:1012px;height:1012px;border-radius:56px;overflow:hidden}
.mid{position:absolute;left:0;width:1080px;top:70px;height:940px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:14px}
.big{position:relative;width:1080px;text-align:center;font-family:'Barlow Condensed';font-weight:800;text-transform:uppercase;line-height:.82;white-space:nowrap;letter-spacing:-2px}
.big span{display:inline-block}
.grad{background:linear-gradient(180deg,#fff 0%,#f1f1f1 50%,#cfcfcf 100%);-webkit-background-clip:text;color:transparent}
.lock{left:0;width:1080px;display:flex;flex-direction:column;align-items:center}
.pill{border:3px solid currentColor;border-radius:999px;padding:5px 24px 4px;font-weight:700;font-size:21px;letter-spacing:8px}
.l{font-family:'Barlow Condensed';font-weight:800;font-size:76px;line-height:.86}
.chip{display:inline-flex;align-items:center;gap:24px;background:linear-gradient(180deg,#fff,#e4e4e4);color:#141414;border-radius:26px;padding:26px 42px;box-shadow:0 10px 40px rgba(0,0,0,.35)}
.bar{width:3px;align-self:stretch;background:#EF7D00}
.cta{display:inline-flex;align-items:center;gap:16px;font-weight:800;text-transform:uppercase;letter-spacing:1px}`;
const HEAD = `<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Barlow:wght@500;600;700;800&family=Barlow+Condensed:wght@700;800;900&display=swap" rel="stylesheet"><style>${CSS}</style></head><body>`;
// fit: cada .big[data-w] ganha font-size para ocupar data-w px de largura
const FIT = `<script>function fit(){document.querySelectorAll('.big[data-w]').forEach(e=>{const s=e.querySelector('span');let f=100;s.style.fontSize=f+'px';const w=s.getBoundingClientRect().width;e.style.fontSize=Math.min(+(e.dataset.max||330),f*(+e.dataset.w)/w)+'px';s.style.fontSize='';});}
document.fonts.ready.then(()=>{fit();window.__ok=1;});</script>`;
// 12/11 12h15 (Marcos Paulo): sem o selo do Patrimônio Brasil nas artes
const lock = () => '';
const lockOld = (c1, c2, pc, top = 70) => `<div class="a lock" style="top:${top}px;z-index:9"><span class="pill" style="color:${pc}">SEMINÁRIO</span><span class="l" style="color:${c1};margin-top:10px">PATRIMÔNIO</span><span class="l" style="color:${c2}">BRASIL</span></div>`;
const big = (txt, top, w, style = '', cls = '', max = 330) => `<div class="big ${cls}" data-w="${Math.min(w, 1010)}" data-max="${max}" style="${style}"><span>${txt}</span></div>`;
const M = (...x) => `<div class="mid">${x.join('')}</div>`;
const bell = '<svg width="46" height="46" viewBox="0 0 24 24" fill="currentColor"><path d="M12 22a2.5 2.5 0 0 0 2.45-2h-4.9A2.5 2.5 0 0 0 12 22zm7-6V11a7 7 0 0 0-5.5-6.84V3.5a1.5 1.5 0 0 0-3 0v.66A7 7 0 0 0 5 11v5l-2 2v1h18v-1z"/></svg>';
const clock = '<svg width="56" height="56" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4"><circle cx="12" cy="12" r="9.5"/><path d="M12 7v5l3.5 2"/></svg>';
const send = '<svg width="64" height="64" viewBox="0 0 24 24" fill="none" stroke="#141414" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M22 2 11 13"/><path d="M22 2 15 22l-4-9-9-4z"/></svg>';
const DARK = '<div class="a card" style="background:#14100d"></div>';
const ORANGE = '<div class="a card" style="background:radial-gradient(ellipse at 50% 30%,#ff9b30 0%,#EF7D00 50%,#c65c00 100%)"></div>';
const chipH = (a, b) => `<div class="chip" style="margin-top:22px"><span style="font-family:'Barlow Condensed';font-weight:800;font-size:66px;color:#EF7D00">${a}</span><span class="bar"></span><span style="font-weight:800;font-size:34px;line-height:1.12;text-align:left">${b}</span></div>`;
const ctaH = (h, fs = 40, st = '') => `<div style="margin-top:22px"><span class="cta" style="font-size:${fs}px;${st}">${h}</span></div>`;
const FRAME = c => `<div class="a" style="left:0;top:0;width:1080px;height:1080px;background:${c}"></div><div class="a card" style="left:22px;top:22px;width:1036px;height:1036px;background:#14100d"></div>`;
const P = {
 hoje: { html: `${DARK}${lock('#EF7D00', '#fff', '#fff')}${M(big('É HOJE', 0, 1010, 'color:#EF7D00', '', 360), chipH('19H30', 'O ENCONTRO DE ONTEM<br>DE NOVO, PARA A FAMÍLIA'), ctaH('💬 COMENTE <span style="color:#EF7D00">&nbsp;EU VOU</span>'))}` },
 enquete: { html: `${ORANGE}${lock('#141414', '#fff', '#fff')}${M(big('QUAL É A SUA', 0, 820, 'color:#141414'), big('DÚVIDA?', 0, 1010, '', 'grad', 360), `<div style="margin-top:20px;font-family:'Barlow Condensed';font-weight:800;font-size:68px">RESPONDA A ENQUETE 👇</div>`, `<div style="font-weight:800;font-size:31px;color:#2a1500">OS ESPECIALISTAS RESPONDEM HOJE, 19H30</div>`)}` },
 familia: { html: `${DARK}${lock('#EF7D00', '#fff', '#fff')}${M(big('ASSISTA COM A', 0, 960, '', 'grad'), big('FAMÍLIA', 0, 1010, 'color:#EF7D00', '', 330),
   `<div style="position:relative;margin-top:70px;width:760px;background:#EF7D00;border-radius:34px;padding:86px 30px 30px;text-align:center;color:#141414;font-family:'Barlow Condensed';font-weight:800;font-size:50px;line-height:1"><div style="position:absolute;left:310px;top:-70px;width:140px;height:140px;border-radius:50%;background:#fff;display:flex;align-items:center;justify-content:center;box-shadow:0 8px 30px rgba(0,0,0,.35)">${send}</div>MANDE O LINK PARA QUEM<br>DECIDE COM VOCÊ · 19H30</div>`)}` },
 duvidas: { html: `${DARK}${lock('#EF7D00', '#fff', '#fff')}${M(big('SUA PERGUNTA', 0, 1010, '', 'grad'), big('RESPONDIDA', 0, 1010, 'color:#EF7D00'), big('AO VIVO', 0, 720, 'color:#EF7D00'), ctaH('HOJE, 19H30 · ESCREVA NO CHAT ✍️', 38))}` },
 '1hora': { html: `${DARK}${lock('#EF7D00', '#fff', '#fff')}${M(big('FALTA 1H', 0, 1010, 'color:#EF7D00', '', 380), chipH('19H30', 'O ENCONTRO DE ONTEM DE NOVO<br>+ SUAS DÚVIDAS AO VIVO'), ctaH(bell + ' COMENTE <span style="color:#EF7D00">&nbsp;AGUARDANDO</span>'))}` },
 sala: { html: `${FRAME('#EF7D00')}${lock('#EF7D00', '#fff', '#fff')}${M(big('A SALA ESTÁ', 0, 960, '', 'grad'), big('ABERTA', 0, 1010, 'color:#EF7D00', '', 380), ctaH('ENTRE E ESCREVA <span style="color:#EF7D00">&nbsp;CHEGUEI</span>', 42))}` },
 aovivo: { dur: 4, fin: 0.2, html: `<div class="a" style="left:0;top:0;width:1080px;height:1080px;background:#E3262E"></div><div class="a card" style="background:#0c0d12"></div>
  <div class="a" style="left:200px;top:72px;width:680px;height:382px;border-radius:26px;overflow:hidden;border:3px solid rgba(255,255,255,.85);z-index:5">
   <img class="a" src="b_aovivo.png" style="left:0;top:0;width:680px;height:382px;object-fit:cover;object-position:50% 70%"><div class="a" style="left:0;top:0;width:680px;height:382px;background:linear-gradient(90deg,rgba(10,10,12,.95) 0%,rgba(10,10,12,.55) 52%,rgba(10,10,12,.1) 100%)"></div>
   ${trio(['bernadete', 'anthony', 'bruno'], [415, 530, 630], 170, 102, 225, 235, 40)}
   <div class="a" style="left:18px;top:16px;background:#EF7D00;color:#141414;font-weight:800;font-size:20px;border-radius:8px;padding:5px 12px">ENCONTRO 3</div>
   <div class="a" style="left:18px;top:56px;font-weight:600;font-size:18px;color:#ddd">📅 12/11 &nbsp;⏰ 19H30</div>
   <div class="a" id="tb" style="right:16px;top:16px;background:#E3262E;color:#fff;font-weight:800;font-size:18px;border-radius:6px;padding:4px 10px">AO VIVO</div>
   <div class="a" style="left:24px;top:190px;font-family:'Barlow Condensed';font-weight:800;font-size:60px;line-height:.9">A ESTRUTURA<br><span style="color:#EF7D00">QUE PROTEGE</span><br>A FAMÍLIA</div></div>
  <div class="mid" style="top:480px;height:560px;gap:0">
   <div class="big" data-w="880" data-max="300"><span><span id="dot" style="display:inline-block;width:.15em;height:.15em;border-radius:50%;background:#E3262E;vertical-align:.28em;margin-right:.1em"></span><span id="w1" style="color:#E3262E">AO VIVO</span></span></div>
   <div class="big" data-w="900" data-max="330"><span id="w2">AGORA</span></div></div>
  <script>window.render=t=>{const a=Math.floor(t/0.5)%2;w1.style.color=a?'#fff':'#E3262E';w2.style.color=a?'#E3262E':'#fff';dot.style.background=a?'#fff':'#E3262E';dot.style.opacity=.3+.7*Math.abs(Math.cos(Math.PI*t*1.2));tb.style.opacity=Math.floor(t/.35)%2?1:.45;};</script>` },
 atrasado: { dur: 4, fin: 0.6, html: `${FRAME('#EF7D00')}${lock('#EF7D00', '#fff', '#fff')}${M(big('VOCÊ ESTÁ', 0, 900, '', 'grad'), `<div class="big" data-w="1010" data-max="340" style="color:#EF7D00"><span id="at">ATRASADO</span></div>`, ctaH('O ENCONTRO <u style="color:#EF7D00;margin-left:12px">JÁ COMEÇOU!</u>', 46, 'background:#fff;color:#141414;border-radius:18px;padding:20px 40px'))}
  <script>window.render=t=>{const p=Math.pow(Math.abs(Math.sin(t*Math.PI)),6);at.style.display='inline-block';at.style.transform='scale('+(1+.05*p)+')';at.style.textShadow='0 0 '+(10+50*p)+'px rgba(239,125,0,.7)';};</script>` },
 tempo: { dur: 4, fin: 2.4, html: `${FRAME('#EF7D00')}${lock('#EF7D00', '#fff', '#fff')}${M(big('AINDA DÁ', 0, 820, '', 'grad'), `<div class="big" data-w="900" data-max="380" style="color:#EF7D00"><span id="tp">TEMPO</span></div>`,
   `<div style="margin-top:34px;width:760px;height:22px;border-radius:12px;background:#3a2c22"><div id="pb" style="height:22px;border-radius:12px;background:#EF7D00;width:30%"></div></div>`, ctaH('AS RESPOSTAS ESTÃO NO AR · ENTRE', 38))}
  <script>window.render=t=>{pb.style.width=(25+70*((t%4)/4))+'%';const p=Math.pow(Math.abs(Math.sin(t*Math.PI*1.5)),8);tp.style.display='inline-block';tp.style.transform='scale('+(1+.04*p)+')';};</script>` },
 sessao: { html: `<div class="a" style="left:0;top:0;width:1080px;height:1080px;background:radial-gradient(ellipse at 50% 45%,#3a1400 0%,#160904 55%,#050302 100%)"></div>${lock('#EF7D00', '#fff', '#fff')}${M(big('IMPORTANTE:', 0, 800, 'color:#EF7D00'), big('SESSÃO DE VIABILIDADE', 0, 900), big('ATÉ 23H59', 0, 1010, '', 'grad', 300), `<div style="margin-top:22px;font-weight:600;font-size:34px;color:#eee">A condição de hoje para falar com um especialista</div>`)}` },
 // 12/11 16h50 (Marcos Paulo): pitch da Sessão a R$ 1.497 até 23h59, para API e grupo (só sai com ordem)
 pitch: { html: `${FRAME('#EF7D00')}${M(big('SESSÃO DE VIABILIDADE', 0, 900, 'color:#EF7D00'), `<div style="margin-top:10px;font-weight:700;font-size:40px;letter-spacing:6px;color:#ddd">CONDIÇÃO DE HOJE</div>`, big('R$ 1.497', 0, 960, '', 'grad', 380), big('SÓ ATÉ 23H59', 0, 820, 'color:#EF7D00', '', 200), ctaH('GARANTA A SUA SESSÃO ➜', 44, 'background:#EF7D00;color:#fff;border-radius:18px;padding:22px 44px'))}` },
};
P.apihoje = P.hoje;
const shot = (f, o, fin) => { fs.writeFileSync(f, fs.readFileSync(f, 'utf8').replace('</body>', `<script>document.fonts.ready.then(()=>setTimeout(()=>{if(window.render)render(${fin || 0})},50))</script></body>`));
  execFileSync(chrome, ['--headless=new', '--disable-gpu', '--hide-scrollbars', '--window-size=1080,1080', '--virtual-time-budget=9000', '--screenshot=' + o, 'file://' + f], { stdio: 'ignore' }); };
for (const [id, p] of Object.entries(P)) { if (SO.length && !SO.includes(id)) continue;
  const f = path.join(OUT, `v5_${id}.html`); fs.writeFileSync(f, HEAD + p.html + FIT + '</body></html>');
  const png = path.join(OUT, `pb_rep5_${id}.png`); shot(f, png, p.fin);
  execFileSync('sips', ['-s', 'format', 'jpeg', '-s', 'formatOptions', '90', png, '--out', path.join(OUT, `pb_rep5_${id}.jpg`)], { stdio: 'ignore' }); console.log('ok', id); }
