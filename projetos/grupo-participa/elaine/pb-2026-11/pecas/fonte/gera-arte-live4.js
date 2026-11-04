// Live 4 (04/11): gera-arte-live-convidados.js com "faltam 5 dias" no rodapé (pedido do Marcos Paulo). Arte das lives de aquecimento do PB com as pessoas da live, versão clean (28/10): logo PATRIMÔNIO BRASIL no topo
// (da base), selo "LIVE DE AQUECIMENTO", o momento numa linha curta, o tema como título, as pessoas lado a lado e centralizadas, sem moldura,
// com um desfoque suave de fundo atrás delas e o nome embaixo, e o seminário no rodapé. Identidade do criativo oficial (branco, laranja, Archivo).
// Recortes: recorta-pessoa.swift (Vision do macOS) sobre as fotos "Diamante LED - <nome>" do Drive e as fotos da Elaine em referencias/fotos.
// Uso: node gera-arte-live-convidados.js <pasta-de-saida> <live: 2 a 4> <momento: hoje | 1hora | aovivo> <foto>=<Nome>[=zoom[=desceY]] ...
//   zoom: largura da foto em relação à caixa da pessoa (padrão 1) · desceY: px do topo da caixa até a foto; sem ele a foto fica apoiada na base
const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const [saida, live, momento, ...pessoas] = process.argv.slice(2);
const FALTA = 'FALTAM <span>5 DIAS</span> PARA O SEMINÁRIO';
const chrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const base = path.resolve(__dirname, '../../../referencias/marca-pb/criativo-especialistas.png');
const id = `pb_aq_live${live}_${momento}_f5`;  // v4 (28/10 15h55): clean, só quem está na live (3 pessoas, maiores); nome novo para não pegar cache do gist e do WhatsApp
const temas = {
  '2': 'Como falar de <em>herança</em> com a família sem virar briga?',
  '3': 'Testamento, doação ou seguro de vida evitam o <em>inventário</em>?',
  '4': 'Como a <em>reforma tributária</em> muda o imposto que seus filhos vão pagar?',
};
const linha = { hoje: 'HOJE · 19H30 · AO VIVO NO YOUTUBE', '1hora': 'FALTA 1 HORA · 19H30 · AO VIVO NO YOUTUBE', aovivo: '● AO VIVO AGORA NO YOUTUBE' }[momento];
const aovivo = momento === 'aovivo';
fs.mkdirSync(saida, { recursive: true });
fs.copyFileSync(base, path.join(saida, 'base.png'));
const n = pessoas.length, W = n <= 3 ? 380 : 310, PASSO = n <= 3 ? 330 : 240, x0 = Math.round((1080 - (W + (n - 1) * PASSO)) / 2);
const fotos = pessoas.map((p, i) => {
  const [arq, nome, zoom = '1', desce] = p.split('=');
  const partes = nome.split(' '), k = nome.startsWith('Dra.') ? 2 : 1;
  const f = `p${i}${path.extname(arq)}`; fs.copyFileSync(arq, path.join(saida, f));
  const z = parseFloat(zoom);
  return `<div class="p" style="left:${x0 + i * PASSO}px;z-index:${n === 3 ? (i === 1 ? 3 : 2) : (i === 1 || i === 2 ? 3 : 2)}"><div class="ft"><img src="${f}" style="width:${z * 100}%;left:${-(z - 1) * 50}%;${desce === undefined ? 'bottom:0' : `top:${desce}px`}"></div></div>
<div class="nm" style="left:${x0 + i * PASSO - 20}px"><b>${partes.slice(0, k).join(' ')}</b>${partes.slice(k).join(' ')}</div>`;
}).join('');

const html = `<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@500;600;700;800;900&display=swap" rel="stylesheet">
<style>
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1350px;overflow:hidden;font-family:Archivo,sans-serif;color:#1D1D1B;background:#fff;position:relative}
.bg{position:absolute;left:0;top:0;width:1080px;height:1350px;clip-path:inset(0 0 1150px 0)}
.arco{position:absolute;border:5px solid #EF7D00;border-radius:50%;opacity:.9}
.topo{position:absolute;left:0;width:1080px;top:232px;display:flex;flex-direction:column;align-items:center;text-align:center}
.selo{display:inline-block;border:2px solid #EF7D00;color:#BC3709;font-weight:800;font-size:20px;letter-spacing:4px;padding:9px 22px;border-radius:999px}
.linha{margin-top:22px;font-weight:800;font-size:22px;letter-spacing:4px;color:${aovivo ? '#D3261A' : '#6b6b68'}}
.tema{margin-top:16px;width:960px;margin-left:0;font-weight:800;font-size:50px;line-height:1.1;letter-spacing:-1.5px}
.tema em{font-style:normal;color:#EF7D00}
.glow{position:absolute;left:100px;top:600px;width:880px;height:420px;border-radius:50%;background:radial-gradient(ellipse at center,#FBDDBE 0%,#FDEBDA 45%,rgba(255,255,255,0) 72%);filter:blur(30px)}
.p{position:absolute;top:545px;width:${W}px;height:450px}
.ft{position:relative;width:100%;height:100%;overflow:hidden;-webkit-mask-image:linear-gradient(#000 62%,transparent 97%)}
.ft img{position:absolute;height:auto}
.nm{position:absolute;top:990px;width:${W + 40}px;text-align:center;font-weight:600;font-size:19px;line-height:1.25;color:#6b6b68}
.nm b{display:block;font-weight:900;font-size:23px;color:#1D1D1B}
.rod{position:absolute;left:0;width:1080px;text-align:center}
.fio{position:absolute;top:1120px;left:465px;width:150px;height:3px;background:#EF7D00;border-radius:2px}
.r1{top:1146px;font-weight:900;font-size:30px;letter-spacing:.5px}
.r1 span{color:#EF7D00}
.r2{top:1192px;font-weight:600;font-size:22px;letter-spacing:2px;color:#6b6b68}
</style></head><body>
<div class="arco" style="left:-330px;top:520px;width:440px;height:440px"></div>
<div class="arco" style="right:-340px;top:430px;width:460px;height:460px"></div>
<div class="arco" style="left:-230px;bottom:-260px;width:420px;height:420px"></div>
<div class="arco" style="right:-200px;bottom:-220px;width:360px;height:360px"></div>
<img class="bg" src="base.png">
<div class="topo"><div class="selo">4ª E ÚLTIMA LIVE DE AQUECIMENTO</div>
<div class="linha">${linha}</div>
<div class="tema">${temas[live]}</div></div>
<div class="glow"></div>
${fotos}
<div class="fio"></div>
<div class="rod r1">${FALTA}</div>
<div class="rod r2">9, 10 E 11 DE NOVEMBRO · 19H30 · ONLINE E GRATUITO</div>
</body></html>`;
const f = path.join(saida, id + '.html');
fs.writeFileSync(f, html);
const out2x = path.join(saida, id + '@2x.png'), out = path.join(saida, id + '.jpg');
execFileSync(chrome, ['--headless=new', '--disable-gpu', '--hide-scrollbars', '--window-size=1080,1350',
  '--force-device-scale-factor=2', '--virtual-time-budget=12000', '--screenshot=' + out2x, 'file://' + f], { stdio: 'ignore' });
execFileSync('sips', ['-s', 'format', 'jpeg', '-s', 'formatOptions', '88', '-z', '1350', '1080', out2x, '--out', out], { stdio: 'ignore' });
console.log(out);
