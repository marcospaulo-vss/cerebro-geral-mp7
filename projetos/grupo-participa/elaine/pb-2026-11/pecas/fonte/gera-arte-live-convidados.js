// Arte das lives de aquecimento do PB com as pessoas da live (orientação da Ana Vieira, 28/10), na identidade do criativo oficial:
// logo PATRIMÔNIO BRASIL no topo (da base), fundo branco com arcos laranja; momento e tema em cima; embaixo as pessoas, cada uma num
// círculo igual (mesmo fundo, mesmo anel laranja, rosto e ombros no mesmo tamanho) para as fotos de origens diferentes ficarem congruentes.
// Recortes: recorta-pessoa.swift (Vision do macOS) sobre as fotos "Diamante LED - <nome>" do Drive e as fotos da Elaine em referencias/fotos.
// Uso: node gera-arte-live-convidados.js <pasta-de-saida> <live: 2 a 4> <momento: hoje | 1hora | aovivo> <foto>=<Nome>[=zoom[=desceY]] ...
//   zoom: largura da foto em relação ao círculo (padrão 1.25) · desceY: % que a foto desce dentro do círculo (padrão 8)
const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const [saida, live, momento, ...pessoas] = process.argv.slice(2);
const chrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const base = path.resolve(__dirname, '../../../referencias/marca-pb/criativo-especialistas.png');
const id = `pb_aq_live${live}_${momento}_conv2`;  // v2 (28/10 15h40): círculos iguais; nome novo para não pegar cache do gist e do WhatsApp
const lives = {
  '2': ['QUARTA', '28/10', 'Como falar de <em>herança</em> com a família sem virar briga?'],
  '3': ['SEGUNDA', '02/11', 'Testamento, doação ou seguro de vida evitam o <em>inventário</em>?'],
  '4': ['QUARTA', '04/11', 'Como a <em>reforma tributária</em> muda o imposto que seus filhos vão pagar?'],
};
const momentos = {
  hoje: [`LIVE ${live} · AO VIVO NO YOUTUBE`, 'É <em>hoje</em>, às 19h30'],
  '1hora': [`LIVE ${live} · ÀS 19H30`, 'Falta <em>1 hora</em>'],
  aovivo: ['● AO VIVO AGORA', 'Estamos <em>ao vivo</em>'],
};
const [dia, data, tema] = lives[live], [selo, titulo] = momentos[momento], aovivo = momento === 'aovivo';
fs.mkdirSync(saida, { recursive: true });
fs.copyFileSync(base, path.join(saida, 'base.png'));
const D = 222, GAP = 26, n = pessoas.length, x0 = Math.round((1080 - (n * D + (n - 1) * GAP)) / 2);
const fotos = pessoas.map((p, i) => {
  const [arq, nome, zoom = '1.25', desce = '8'] = p.split('=');
  const f = `p${i}${path.extname(arq)}`; fs.copyFileSync(arq, path.join(saida, f));
  const z = parseFloat(zoom), partes = nome.split(' '), primeiro = partes.slice(0, nome.startsWith('Dra.') ? 2 : 1).join(' '), resto = partes.slice(nome.startsWith('Dra.') ? 2 : 1).join(' ');
  return `<div class="p" style="left:${x0 + i * (D + GAP)}px"><div class="ci"><img src="${f}" style="width:${z * 100}%;left:${-(z - 1) * 50}%;top:${desce}%"></div>
<div class="nm"><b>${primeiro}</b><span>${resto}</span></div></div>`;
}).join('');

const html = `<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@500;600;700;800;900&display=swap" rel="stylesheet">
<style>
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1350px;overflow:hidden;font-family:Archivo,sans-serif;color:#1D1D1B;background:#fff;position:relative}
.bg{position:absolute;left:0;top:0;width:1080px;height:1350px;clip-path:inset(0 0 1150px 0)}
.arco{position:absolute;border:6px solid #EF7D00;border-radius:50%}
.topo{position:absolute;left:0;width:1080px;top:228px;display:flex;flex-direction:column;align-items:center;text-align:center}
.selo span{display:inline-block;background:${aovivo ? '#D3261A' : 'linear-gradient(90deg,#BC3709,#EF7D00)'};color:#fff;font-weight:800;font-size:24px;letter-spacing:3px;padding:11px 26px;border-radius:999px}
.h{margin-top:20px;font-weight:900;font-size:86px;line-height:1;letter-spacing:-2.5px;white-space:nowrap}
.h em,.tema em{font-style:normal;color:#EF7D00}
.rot{margin-top:26px;font-weight:800;font-size:20px;letter-spacing:4px;color:#BC3709}
.tema{margin-top:10px;width:820px;font-weight:700;font-size:40px;line-height:1.15;letter-spacing:-.5px}
.quem{position:absolute;top:640px;left:0;width:1080px;text-align:center;font-weight:800;font-size:19px;letter-spacing:5px;color:#6b6b68}
.quem:before,.quem:after{content:"";display:inline-block;width:90px;height:2px;background:#EF7D00;vertical-align:middle;margin:0 18px}
.p{position:absolute;top:690px;width:${D}px}
.ci{position:relative;width:${D}px;height:${D}px;border-radius:50%;overflow:hidden;background:radial-gradient(circle at 50% 38%,#FFF7EE 0%,#FBE3CB 62%,#F5C99F 100%);box-shadow:0 0 0 5px #fff,0 0 0 9px #EF7D00,0 14px 30px rgba(188,55,9,.18)}
.ci img{position:absolute;height:auto}
.nm{margin-top:24px;text-align:center;line-height:1.15}
.nm b{display:block;font-weight:900;font-size:25px}
.nm span{display:block;font-weight:600;font-size:20px;color:#6b6b68}
.cta{position:absolute;top:1030px;left:0;width:1080px;text-align:center}
.cta span{display:inline-block;border:3px solid #EF7D00;border-radius:999px;padding:13px 30px;font-weight:800;font-size:24px;letter-spacing:2px;color:#BC3709}
.c{position:absolute;left:215px;width:650px;text-align:center}
.fio{top:1150px;left:390px;width:300px;height:3px;background:#EF7D00;border-radius:2px}
.rod{top:1176px;font-weight:800;font-size:24px;letter-spacing:1px}
.rod span{color:#EF7D00}
.sub{top:1216px;font-weight:600;font-size:20px;letter-spacing:3px;color:#6b6b68}
</style></head><body>
<div class="arco" style="left:-300px;top:560px;width:420px;height:420px"></div>
<div class="arco" style="right:-320px;top:300px;width:460px;height:460px"></div>
<div class="arco" style="left:-210px;bottom:-250px;width:400px;height:400px"></div>
<div class="arco" style="right:-180px;bottom:-200px;width:340px;height:340px"></div>
<img class="bg" src="base.png">
<div class="topo"><div class="selo"><span>${selo}</span></div>
<div class="h">${titulo}</div>
<div class="rot">TEMA · ${dia} · ${data}</div>
<div class="tema">${tema}</div></div>
<div class="quem">ESPECIALISTAS DO PATRIMÔNIO BRASIL</div>
${fotos}
<div class="cta"><span>${aovivo ? '▶ ENTRE AGORA PELO YOUTUBE' : '▶ AO VIVO NO YOUTUBE · 19H30'}</span></div>
<div class="c fio"></div>
<div class="c rod">SEMINÁRIO <span>·</span> 9, 10 E 11 DE NOVEMBRO <span>·</span> 19H30</div>
<div class="c sub">ONLINE E GRATUITO · HORÁRIO DE BRASÍLIA</div>
</body></html>`;
const f = path.join(saida, id + '.html');
fs.writeFileSync(f, html);
const out2x = path.join(saida, id + '@2x.png'), out = path.join(saida, id + '.jpg');
execFileSync(chrome, ['--headless=new', '--disable-gpu', '--hide-scrollbars', '--window-size=1080,1350',
  '--force-device-scale-factor=2', '--virtual-time-budget=12000', '--screenshot=' + out2x, 'file://' + f], { stdio: 'ignore' });
execFileSync('sips', ['-s', 'format', 'jpeg', '-s', 'formatOptions', '88', '-z', '1350', '1080', out2x, '--out', out], { stdio: 'ignore' });
console.log(out);
