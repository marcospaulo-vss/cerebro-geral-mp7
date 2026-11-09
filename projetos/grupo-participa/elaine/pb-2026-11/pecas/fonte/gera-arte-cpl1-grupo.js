// Artes do grupo da CPL 1 (09/11), mesma pegada da linha do tempo do Falta 1 (pb_falta1_prog_c_v2): escuro, especialistas no alto com brilho laranja, logo, pílula, título largo, botão laranja.
// Rodízio de pessoas por arte (pedido do Marcos Paulo, 09/11): cada arte destaca 1 a 3 dos 5 especialistas do criativo oficial (mesmo ensaio), por zoom no recorte.
// Uma dinâmica por horário, texto tirado da copy aprovada na aba GRUPO. Uso: node gera-arte-cpl1-grupo.js <pasta-de-saida>
const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const saida = process.argv[2];
const chrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const pess = path.resolve(__dirname, '../../../referencias/marca-pb/especialistas-recorte-hq.png');
const RP = path.resolve(__dirname, '../../../referencias/fotos/recortes-pb');
// Modo pessoas do dia (09/11): só quem participa da noite, rodízio por arte. h = altura da foto no quadro; y = deslocamento; c = recorte do topo (fração) para igualar o enquadramento.
const GENTE = { deyse: { f: 'deyse_engel.png', h: 470, y: 60 }, anthony: { f: 'anthony_sodre.png', h: 470, y: 60 }, juliano: { f: 'juliano_santos.png', h: 600, y: 48 } };
const DIA = process.argv[3] ? process.argv[3].split(',') : null;
const logo = path.resolve(__dirname, '../../copy/api/imagens/pb_cont_1_ig.jpg');
const css = `*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1350px;overflow:hidden;font-family:Archivo,sans-serif;position:relative;color:#fff;background:#141414}
.abs{position:absolute}.c{left:0;width:1080px;text-align:center}.o{color:#EF7D00}
.w{font-stretch:125%;font-weight:900;text-transform:uppercase;letter-spacing:-2px;line-height:.92}
.logo{width:420px;height:105px;background:url(logo.jpg) -330px -85px/1080px 1350px;mix-blend-mode:lighten;filter:contrast(1.35) brightness(.92)}
.pess{background:url(pess.png) center top/100% auto no-repeat;-webkit-mask-image:linear-gradient(to bottom,#000 52%,transparent 82%),linear-gradient(to right,#000 86%,transparent 93%);-webkit-mask-composite:source-in}
.glow{border-radius:50%;background:radial-gradient(circle,rgba(239,125,0,.55) 0%,rgba(239,125,0,.18) 40%,transparent 70%)}
.btn{display:inline-block;background:#EF7D00;color:#141414;font-stretch:125%;font-weight:900;font-size:26px;padding:20px 40px;border-radius:10px;white-space:nowrap}
.lab{font-weight:800;font-size:19px;letter-spacing:3px;color:#9a9a9a}
.pill{display:inline-block;background:#DE4438;color:#fff;font-weight:800;font-size:20px;letter-spacing:3px;padding:10px 22px;border-radius:999px}
.pilo{display:inline-block;border:2px solid #EF7D00;color:#EF7D00;font-weight:800;font-size:20px;letter-spacing:3px;padding:9px 22px;border-radius:999px}
.dot{left:93px;width:22px;height:22px;border-radius:50%;background:#EF7D00;box-shadow:0 0 0 6px rgba(239,125,0,.25)}
.t{left:150px;width:860px}.t p{margin-top:6px;font-weight:600;font-size:30px;line-height:1.2}
.tema{left:90px;width:900px;text-align:center;font-weight:600;font-size:34px;line-height:1.22;color:#eee}
.card{left:90px;width:900px;background:#1e1e1e;border-left:5px solid #EF7D00;border-radius:0 12px 12px 0;padding:26px 34px}
.card .lab{color:#EF7D00}.card p{margin-top:8px;font-weight:600;font-size:32px;line-height:1.22}`;
const head = `<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,400..900&display=swap" rel="stylesheet"><style>${css}</style></head><body>`;
// P: centro horizontal de cada pessoa no recorte (fração da largura): loira, careca, centro, jovem, barba
const P = { loira: .145, careca: .317, centro: .5, jovem: .69, barba: .86 };
const quem = (nomes, z) => { const f = nomes.reduce((a, n) => a + P[n], 0) / nomes.length; return { f, z }; };
let ROD = { f: .5, z: 1 };
// Composição por arte (09/11): sempre o trio da noite, cada arte num arranjo (destaque, escada, linha, bloco). x = centro, s = escala, dy = descida, z = camada.
const topoDia = (t, h, g) => `<div class="abs glow" style="left:140px;top:${g}px;width:800px;height:800px"></div>
<div class="abs" style="left:0;top:${t}px;width:1080px;height:${h}px;overflow:hidden;-webkit-mask-image:linear-gradient(to bottom,#000 70%,transparent 97%)">${ROD.gente.map(({ p, x, s = 1, dy = 0, z = 2 }) => { const q = GENTE[p], hh = q.h * s, ww = hh * 0.95;
    return `<div class="abs" style="left:${x - ww / 2}px;top:${q.y + dy}px;width:${ww}px;height:${hh}px;background:url(${q.f}) center top/contain no-repeat;filter:contrast(1.05) saturate(.92);-webkit-mask-image:linear-gradient(to bottom,#000 72%,transparent 99%);z-index:${z}"></div>`; }).join('')}</div><div class="abs logo" style="left:330px;top:24px"></div>`;
const topo = (t = 140, h = 520, g = -40) => { if (ROD.gente) return topoDia(t, h, g); const { f, z } = ROD, w = 1080 * z, x = Math.round(540 - f * w), y = z > 1 ? 14 : 0;
  const lado = z > 1 ? ',linear-gradient(to right,transparent 4%,#000 24%,#000 76%,transparent 96%)' : ',linear-gradient(to right,#000 86%,transparent 93%)';
  return `<div class="abs glow" style="left:140px;top:${g}px;width:800px;height:800px"></div>
<div class="abs" style="left:0;top:${t}px;width:1080px;height:${h}px;background:url(pess.png) ${x}px ${y}px/${w}px auto no-repeat;-webkit-mask-image:linear-gradient(to bottom,#000 ${z > 1 ? 70 : 52}%,transparent ${z > 1 ? 96 : 82}%)${lado};-webkit-mask-composite:source-in"></div><div class="abs logo" style="left:330px;top:24px"></div>`; };
const DIA_ROD = {
  hoje: [{ p: 'anthony', x: 250, s: .9, dy: 50 }, { p: 'juliano', x: 830, s: .9, dy: 50 }, { p: 'deyse', x: 540, s: 1.12, z: 3 }],
  video: [{ p: 'anthony', x: 290, s: .92, dy: 40 }, { p: 'deyse', x: 790, s: .92, dy: 40 }, { p: 'juliano', x: 540, s: 1.12, z: 3 }],
  '1hora': [{ p: 'juliano', x: 890, s: .82, dy: 85, z: 1 }, { p: 'deyse', x: 640, s: .95, dy: 45 }, { p: 'anthony', x: 340, s: 1.15, z: 3 }],
  aovivo: [{ p: 'juliano', x: 220, dy: 30 }, { p: 'deyse', x: 540, dy: 30 }, { p: 'anthony', x: 860, dy: 30 }],
  tempo: [{ p: 'deyse', x: 210, s: .82, dy: 85, z: 1 }, { p: 'anthony', x: 460, s: .95, dy: 45 }, { p: 'juliano', x: 760, s: 1.15, z: 3 }],
  amanha: [{ p: 'deyse', x: 360, s: .98, dy: 35 }, { p: 'juliano', x: 720, s: .98, dy: 35 }, { p: 'anthony', x: 540, s: 1.08, z: 3 }] };
const RODIZIO = { hoje: quem(['loira', 'careca'], 1.85), video: quem(['centro', 'jovem'], 1.85), '1hora': quem(['jovem', 'barba'], 1.85), aovivo: quem(['careca', 'centro', 'jovem'], 1.45), tempo: quem(['careca', 'centro'], 1.85), amanha: quem(['loira', 'careca', 'centro', 'jovem', 'barba'], 1) };
const btn = (txt, top = 1250) => `<div class="abs c" style="top:${top}px"><span class="btn">${txt}</span></div>`;
const tema1 = 'Será que a sua família precisa de <span class="o">estruturação patrimonial</span>?';
const A = {
 // 09h · é hoje
 hoje: () => `${head}${topo()}
<div class="abs c" style="top:620px"><span class="pill">SEGUNDA · 09/11 · 19H30</span></div>
<div class="abs c w" style="top:680px;font-size:150px;letter-spacing:-4px">É <span class="o">HOJE</span></div>
<div class="abs c lab" style="top:840px;color:#ddd">TRANSMISSÃO 1 · AO VIVO NO YOUTUBE</div>
<div class="abs card" style="top:895px"><div class="lab">O TEMA DE HOJE</div><p>${tema1}</p></div>
<div class="abs c" style="top:1150px;font-weight:600;font-size:27px;color:#bbb">O que o inventário tira de quem fica: em <b class="o">dinheiro</b>, em <b class="o">tempo</b> e em <b class="o">briga</b>.</div>
${btn('ATIVE O LEMBRETE')}</body></html>`,
 // 14h · vídeo do dia (reserva, se o vídeo não chegar)
 video: () => `${head}${topo()}
<div class="abs c" style="top:620px"><span class="pilo">HOJE · 19H30 · TRANSMISSÃO 1</span></div>
<div class="abs c w" style="top:690px;font-size:74px">O QUE UMA VIDA<br>INTEIRA <span class="o">CONSTRUIU</span></div>
<div class="abs c" style="top:860px;font-weight:600;font-size:36px;color:#ddd">pode ir se perdendo em silêncio,<br>sem que ninguém perceba.</div>
<div class="abs card" style="top:990px"><div class="lab">HOJE, 19H30 (BRASÍLIA)</div><p>${tema1}</p></div>
${btn('ASSISTA E ATIVE O LEMBRETE')}</body></html>`,
 // 18h30 · falta 1 hora
 '1hora': () => `${head}${topo()}
<div class="abs c" style="top:620px"><span class="pill">HOJE · 19H30</span></div>
<div class="abs c w" style="top:680px;font-size:118px">FALTA <span class="o">1 HORA</span></div>
<div class="abs tema" style="top:830px;font-size:42px;font-weight:700;color:#fff">Se algo acontecesse amanhã, a sua família <span class="o">saberia o que fazer</span>?</div>
<div class="abs c" style="top:1000px;font-weight:500;font-size:30px;line-height:1.3;color:#bbb">Muitas só encontram essa resposta no pior momento.<br>Hoje, às 19h30, você encontra <b style="color:#fff">com tempo de agir</b>.</div>
${btn('ATIVE O LEMBRETE', 1180)}</body></html>`,
 // 19h30 · estamos ao vivo
 aovivo: () => `${head}${topo(120, 600, -60)}
<div class="abs c" style="top:660px"><span class="pill" style="font-size:24px;padding:12px 28px">● AO VIVO AGORA</span></div>
<div class="abs c w" style="top:730px;font-size:112px">ESTAMOS<br><span class="o">AO VIVO</span></div>
<div class="abs tema" style="top:950px">${tema1}</div>
<div class="abs c" style="top:1080px;font-weight:500;font-size:28px;color:#bbb">Para a sua família nunca precisar aprender isso do jeito mais difícil.</div>
${btn('ENTRE AGORA')}</body></html>`,
 // 20h15 · ainda dá tempo
 tempo: () => `${head}${topo(140, 460, -80)}
<div class="abs c" style="top:560px"><span class="pill">● AO VIVO AGORA</span></div>
<div class="abs c w" style="top:620px;font-size:92px;white-space:nowrap">AINDA <span class="o">DÁ TEMPO</span></div>
<div class="abs c" style="top:735px;font-weight:600;font-size:30px;color:#ddd">Ainda vem o caso de uma família, contado do começo ao fim:</div>
<div class="abs" style="left:103px;top:820px;width:2px;height:270px;background:linear-gradient(#EF7D00,rgba(239,125,0,.2))"></div>
${['como estava', 'o que perdeu', 'o que poderia ter sido diferente'].map((x, k) => `<div class="abs dot" style="top:${832 + k * 110}px"></div><div class="abs t" style="top:${818 + k * 110}px"><p style="font-size:40px;font-weight:700">${k == 2 ? '<span class="o">' + x + '</span>' : x}</p></div>`).join('')}
${btn('ENTRE AGORA AO VIVO')}</body></html>`,
 // 21h45 · depois da transmissão
 amanha: () => `${head}${topo()}
<div class="abs c" style="top:620px"><span class="pilo">AMANHÃ · TERÇA · 10/11 · 19H30</span></div>
<div class="abs c w" style="top:690px;font-size:70px;white-space:nowrap">OBRIGADO <span class="o">POR HOJE</span></div>
<div class="abs c" style="top:800px;font-weight:600;font-size:30px;color:#ddd">Amanhã vem a parte boa.</div>
<div class="abs card" style="top:870px"><div class="lab">TRANSMISSÃO 2</div><p>Como evitar o <span class="o">inventário</span> e proteger o seu patrimônio, com os pais no controle do que construíram</p></div>
<div class="abs c" style="top:1135px;font-weight:600;font-size:27px;color:#bbb">E, ao vivo, você descobre <b style="color:#fff">o número da sua família</b> na nossa calculadora.</div>
${btn('ATIVE O LEMBRETE DE AMANHÃ')}</body></html>`};
fs.mkdirSync(saida, { recursive: true }); fs.copyFileSync(pess, path.join(saida, 'pess.png')); fs.copyFileSync(logo, path.join(saida, 'logo.jpg'));
for (const q of Object.values(GENTE)) fs.copyFileSync(path.join(RP, q.f), path.join(saida, q.f));
for (const k of Object.keys(A)) {
  ROD = DIA ? { gente: DIA_ROD[k] } : (RODIZIO[k] || { f: .5, z: 1 }); const html = A[k]();
  const id = `pb_cpl1_grupo_${k}_${DIA ? 'd1' : 'r'}`, f = path.join(saida, id + '.html'); fs.writeFileSync(f, html);
  const o2 = path.join(saida, id + '@2x.png'), out = path.join(saida, id + '.jpg');
  execFileSync(chrome, ['--headless=new', '--disable-gpu', '--hide-scrollbars', '--window-size=1080,1350', '--force-device-scale-factor=2', '--virtual-time-budget=12000', '--screenshot=' + o2, 'file://' + f], { stdio: 'ignore' });
  execFileSync('sips', ['-s', 'format', 'jpeg', '-s', 'formatOptions', '93', '-z', '1350', '1080', o2, '--out', out], { stdio: 'ignore' });
  console.log(out);
}
