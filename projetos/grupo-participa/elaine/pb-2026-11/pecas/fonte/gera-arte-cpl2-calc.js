// Artes do CPL 2 (10/11) com o motivo do dia: a calculadora do inventário (ditado do Marcos Paulo às 11h05: "usa bastante imagem: uma calculadora,
// alguém preocupado com o inventário, calculando"; estimular o chat). Padrão PB: fundo escuro, Archivo larga, laranja, pouco texto, 2 CTAs.
// Uso: node gera-arte-cpl2-calc.js <saida>
const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const saida = process.argv[2];
const chrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const logo = path.resolve(__dirname, '../../copy/api/imagens/pb_cont_1_ig.jpg');
const css = `*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1350px;overflow:hidden;font-family:Archivo,sans-serif;position:relative;color:#fff;background:#141414}
.abs{position:absolute}.o{color:#EF7D00}
.w{font-stretch:125%;font-weight:900;text-transform:uppercase;letter-spacing:-1px;line-height:1.02;text-align:center}
.logo{width:420px;height:105px;background:url(logo.jpg) -330px -85px/1080px 1350px;mix-blend-mode:lighten;filter:contrast(1.35) brightness(.92)}
.glow{border-radius:50%;background:radial-gradient(circle,rgba(239,125,0,.42) 0%,rgba(239,125,0,.12) 42%,transparent 70%)}
.pill{display:inline-block;background:#DE4438;color:#fff;font-weight:800;font-size:24px;letter-spacing:3px;padding:12px 26px;border-radius:999px}
.calc{border-radius:44px;background:linear-gradient(160deg,#3a3a3a,#1d1d1d 60%);box-shadow:0 40px 80px rgba(0,0,0,.6),inset 0 2px 0 rgba(255,255,255,.12);padding:34px}
.visor{border-radius:20px;background:linear-gradient(180deg,#0f1a12,#0a120c);border:3px solid #2b2b2b;height:130px;display:flex;align-items:center;justify-content:flex-end;padding:0 30px;
 font-family:'Share Tech Mono',monospace;font-size:62px;white-space:nowrap;overflow:hidden;color:#ff9a2e;text-shadow:0 0 18px rgba(255,140,0,.55)}
.keys{display:grid;grid-template-columns:repeat(4,1fr);gap:16px;margin-top:26px}
.k{height:70px;border-radius:18px;background:#2c2c2c;box-shadow:inset 0 -4px 0 rgba(0,0,0,.4);display:flex;align-items:center;justify-content:center;font-weight:700;font-size:34px;color:#ddd}
.k.op{background:#4a3520;color:#ffb35c}.k.eq{background:#EF7D00;color:#141414}
.tag{display:inline-block;background:#fff;color:#141414;font-weight:900;font-stretch:115%;font-size:28px;padding:14px 24px;border-radius:12px;transform:rotate(-4deg);box-shadow:0 10px 30px rgba(0,0,0,.5)}
.linha{font-weight:600;font-size:34px;line-height:1.28;text-align:center;color:#e8e8e8}
.cta{display:inline-flex;align-items:center;gap:12px;font-stretch:120%;font-weight:900;font-size:25px;padding:22px 28px;border-radius:12px;white-space:nowrap}
.c1{background:#EF7D00;color:#141414}.c2{border:3px solid #EF7D00;color:#fff;background:rgba(239,125,0,.08)}`;
const head = `<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,400..900&family=Share+Tech+Mono&display=swap" rel="stylesheet"><style>${css}</style></head><body>`;
const teclas = ['7','8','9','÷','4','5','6','×','1','2','3','−','0',',','%','='].map(t => `<div class="k${'÷×−%'.includes(t) ? ' op' : ''}${t === '=' ? ' eq' : ''}">${t}</div>`).join('');
const calc = (x, y, w, rot, visor) => `<div class="abs calc" style="left:${x}px;top:${y}px;width:${w}px;transform:rotate(${rot}deg)"><div class="visor">${visor}</div><div class="keys">${teclas}</div></div>`;
const ARTES = {
  // 12h (grupo PB e antigos, API do é hoje e e-mail): quem faz o encontro + a calculadora + 2 CTAs
  hoje: `<div class="abs glow" style="left:90px;top:300px;width:900px;height:900px"></div>
<div class="abs logo" style="left:330px;top:26px"></div>
<div class="abs" style="left:0;width:1080px;top:150px;text-align:center"><span class="pill">● HOJE · 19H30 · AO VIVO NO YOUTUBE</span></div>
<div class="abs w" style="left:60px;width:960px;top:230px;font-size:70px">QUANTO A SUA FAMÍLIA <span class="o">PERDERIA</span> NO INVENTÁRIO?</div>
${calc(310, 465, 440, -3, '<span style="font-size:44px">R$ ???.???,??</span>')}
<div class="abs" style="left:700px;top:640px"><span class="tag">🎁 SÓ PARA QUEM<br>ESTIVER AO VIVO</span></div>
<div class="abs linha" style="left:60px;width:960px;top:1030px">A calculadora do inventário mostra <b>no centavo</b>.<br><span style="font-size:27px;color:#bdbdbd">Com Elaine Montenegro, Bruno Couto e Maione</span></div>
<div class="abs" style="left:0;width:1080px;top:1170px;display:flex;justify-content:center;gap:22px"><span class="cta c1">🔔 ATIVE O LEMBRETE</span><span class="cta c2">💬 COMENTE: ESTOU INDO</span></div>`,
  // 13h30 (grupo PB e antigos): você sabe o seu número? + enquete
  enquete: `<div class="abs glow" style="left:-160px;top:380px;width:900px;height:900px"></div>
<div class="abs logo" style="left:330px;top:26px"></div>
<div class="abs w" style="left:60px;width:960px;top:160px;font-size:84px">VOCÊ SABE O<br><span class="o">SEU NÚMERO</span>?</div>
${calc(110, 420, 450, 4, 'R$ ?')}
<div class="abs" style="left:640px;top:470px;width:380px;display:flex;flex-direction:column;gap:20px;font-weight:700;font-size:31px;color:#cfcfcf">
<div>+ imposto</div><div>+ custas</div><div>+ honorários</div><div>+ avaliação dos bens</div><div style="border-top:3px solid #EF7D00;padding-top:16px;color:#EF7D00;font-stretch:120%;font-weight:900;font-size:40px">= ?</div></div>
<div class="abs" style="left:640px;top:830px"><span class="tag">🎁 HOJE, 19H30<br>SÓ AO VIVO</span></div>
<div class="abs linha" style="left:60px;width:960px;top:1030px">Hoje a calculadora do inventário mostra<br>esse valor <b>no centavo</b>.</div>
<div class="abs" style="left:0;width:1080px;top:1170px;display:flex;justify-content:center;gap:22px"><span class="cta c1">🗳️ RESPONDA A ENQUETE</span><span class="cta c2">🔔 ATIVE O LEMBRETE</span></div>`,
};

// Demais peças do dia (pedido de 10/11 13h: toda a mensageria no modelo da calculadora). Composição alterna: calculadora à esquerda, à direita ou ao centro.
const pill = (t, cor) => `<div class="abs" style="left:0;width:1080px;top:150px;text-align:center"><span class="pill" style="background:${cor || '#DE4438'}">${t}</span></div>`;
const ctas = (...c) => `<div class="abs" style="left:0;width:1080px;top:1170px;display:flex;justify-content:center;gap:22px">${c.map((x, i) => `<span class="cta ${i ? 'c2' : 'c1'}">${x}</span>`).join('')}</div>`;
const visorSm = t => `<span style="font-size:44px">${t}</span>`;
const lado = (pos, visor, tag, side) => pos === 'c'
  ? `${calc(320, 470, 440, -2, visor)}${tag ? `<div class="abs" style="left:690px;top:640px"><span class="tag">${tag}</span></div>` : ''}`
  : `${calc(pos === 'e' ? 110 : 530, 470, 440, pos === 'e' ? 4 : -4, visor)}<div class="abs" style="left:${pos === 'e' ? 610 : 70}px;top:500px;width:400px;display:flex;flex-direction:column;gap:22px">${side}</div>`;
const ladoTxt = t => `<div style="font-weight:700;font-size:34px;line-height:1.3;color:#e2e2e2">${t}</div>`;
Object.assign(ARTES, {
  numero: `<div class="abs glow" style="left:90px;top:300px;width:900px;height:900px"></div><div class="abs logo" style="left:330px;top:26px"></div>${pill('● HOJE · 19H30 · AO VIVO')}
<div class="abs w" style="left:60px;width:960px;top:235px;font-size:84px">QUAL É O<br><span class="o">SEU NÚMERO</span>?</div>
${lado('c', 'R$ ?', '🎁 REVELADO<br>SÓ AO VIVO')}
<div class="abs linha" style="left:60px;width:960px;top:1030px">Quanto o inventário tiraria da sua família, <b>no centavo</b>.</div>
${ctas('💬 COMENTE: QUERO MEU NÚMERO', '🔔 ATIVE O LEMBRETE')}`,
  familia: `<div class="abs glow" style="left:-160px;top:380px;width:900px;height:900px"></div><div class="abs logo" style="left:330px;top:26px"></div>${pill('● HOJE · 19H30 · ENCONTRO 2')}
<div class="abs w" style="left:60px;width:960px;top:235px;font-size:70px">ESSE NÚMERO É DE<br><span class="o">QUEM VAI FICAR</span></div>
${lado('e', visorSm('R$ ???.???,??'), '', ladoTxt('Marido, esposa,<br>filhos:') + ladoTxt('quem decide junto<br>precisa ver<br><span class="o">esse número</span>.') + '<div style="font-size:80px">❤️</div>')}
<div class="abs linha" style="left:60px;width:960px;top:1030px">Chame quem decide junto com você. <b>Só ao vivo.</b></div>
${ctas('🔥 REAJA SE VAI ASSISTIR', '📲 MANDE PARA A FAMÍLIA')}`,
  '1hora': `<div class="abs glow" style="left:240px;top:330px;width:900px;height:900px"></div><div class="abs logo" style="left:330px;top:26px"></div>${pill('⏳ FALTA 1 HORA · 19H30', '#EF7D00')}
<div class="abs w" style="left:60px;width:960px;top:235px;font-size:62px">DAQUI A POUCO VOCÊ DESCOBRE <span class="o">O SEU NÚMERO</span></div>
${lado('d', visorSm('R$ ???.???,??'), '', ladoTxt('A calculadora<br>do inventário') + ladoTxt('mostra quanto a<br>sua família perderia,<br><span class="o">no centavo</span>.') + '<div><span class="tag">🎁 SÓ AO VIVO</span></div>')}
${ctas('🔔 ATIVE O LEMBRETE', '💬 COMENTE: AGUARDANDO')}`,
  sala: `<div class="abs glow" style="left:90px;top:300px;width:900px;height:900px"></div><div class="abs logo" style="left:330px;top:26px"></div>${pill('🪑 A SALA ESTÁ ABERTA', '#EF7D00')}
<div class="abs w" style="left:60px;width:960px;top:235px;font-size:60px">ENTRE AGORA E GARANTA<br><span class="o">A CALCULADORA</span></div>
${lado('c', visorSm('R$ ???.???,??'), '🎁 SÓ PARA QUEM<br>ESTIVER AO VIVO')}
<div class="abs linha" style="left:60px;width:960px;top:1030px">Começa às <b>19h30</b>. Escreva no chat que chegou.</div>
${ctas('▶ ENTRE AGORA', '💬 ESCREVA: CHEGUEI')}`,
  aovivo: `<div class="abs glow" style="left:-160px;top:380px;width:900px;height:900px"></div><div class="abs logo" style="left:330px;top:26px"></div>${pill('● AO VIVO AGORA · ENCONTRO 2')}
<div class="abs w" style="left:60px;width:960px;top:235px;font-size:64px">COMEÇOU! DESCUBRA<br><span class="o">O SEU NÚMERO</span></div>
${lado('e', visorSm('calculando...'), '', ladoTxt('Como evitar o<br>inventário e proteger<br>o seu patrimônio.') + '<div><span class="tag">🎁 CALCULADORA<br>SÓ AO VIVO</span></div>')}
${ctas('▶ ENTRE AGORA AO VIVO')}`,
  tempo: `<div class="abs glow" style="left:240px;top:330px;width:900px;height:900px"></div><div class="abs logo" style="left:330px;top:26px"></div>${pill('⏱️ AINDA DÁ TEMPO · AO VIVO')}
<div class="abs w" style="left:60px;width:960px;top:235px;font-size:60px">A CALCULADORA<br><span class="o">AINDA VAI</span> SER LIBERADA</div>
${lado('d', visorSm('R$ ???.???,??'), '', ladoTxt('Entre agora e veja<br><span class="o">o número da sua<br>família</span>.') + '<div><span class="tag">🎁 SÓ PARA QUEM<br>ESTÁ AO VIVO</span></div>')}
${ctas('▶ ENTRE AGORA')}`,
  amanha: `<div class="abs glow" style="left:90px;top:300px;width:900px;height:900px"></div><div class="abs logo" style="left:330px;top:26px"></div>${pill('AMANHÃ · 19H30 · ENCONTRO 3', '#EF7D00')}
<div class="abs w" style="left:60px;width:960px;top:235px;font-size:58px">VOCÊ JÁ SABE O NÚMERO.<br><span class="o">AMANHÃ, A SOLUÇÃO.</span></div>
${lado('c', visorSm('R$ ✓'), '🔒 A FERRAMENTA<br>QUE PROTEGE')}
<div class="abs linha" style="left:60px;width:960px;top:1030px">A ferramenta que protege o seu patrimônio <b>de vez</b>.</div>
${ctas('🔔 ATIVE O LEMBRETE DE AMANHÃ')}`,
});

const SO = process.argv.slice(3);
fs.mkdirSync(saida, { recursive: true }); fs.copyFileSync(logo, path.join(saida, 'logo.jpg'));
for (const [k, corpo] of Object.entries(ARTES)) {
  if (SO.length && !SO.includes(k)) continue;
  const id = `pb_cpl2_${k}_calc`, f = path.join(saida, id + '.html'); fs.writeFileSync(f, head + corpo + '</body></html>');
  const o2 = path.join(saida, id + '@2x.png'), out = path.join(saida, id + '.jpg');
  execFileSync(chrome, ['--headless=new', '--disable-gpu', '--hide-scrollbars', '--window-size=1080,1350', '--force-device-scale-factor=2', '--virtual-time-budget=12000', '--screenshot=' + o2, 'file://' + f], { stdio: 'ignore' });
  execFileSync('sips', ['-s', 'format', 'jpeg', '-s', 'formatOptions', '93', '-z', '1350', '1080', o2, '--out', out], { stdio: 'ignore' });
  console.log(out);
}
