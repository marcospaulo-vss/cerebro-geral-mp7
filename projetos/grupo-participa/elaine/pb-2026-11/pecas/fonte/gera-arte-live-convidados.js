// Arte das lives de aquecimento do PB com as pessoas da live (orientação da Ana Vieira, 28/10), na identidade do criativo oficial:
// logo PATRIMÔNIO BRASIL no topo (da base), fundo branco com arcos laranja, as fotos recortadas lado a lado com etiqueta de nome
// de borda laranja, e embaixo o momento (é hoje, falta 1 hora, ao vivo) e o tema. Vertical 4:5 (1080x1350).
// Recortes: recorta-pessoa.swift (Vision do macOS) sobre as fotos "Diamante LED - <nome>" do Drive e as fotos da Elaine em referencias/fotos.
// Uso: node gera-arte-live-convidados.js <pasta-de-saida> <live: 2 a 4> <momento: hoje | 1hora | aovivo> <foto1>=<Nome 1>[=zoom] [<foto2>=<Nome 2> ...]   (zoom > 1 aproxima a foto de corpo inteiro)
const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const [saida, live, momento, ...pessoas] = process.argv.slice(2);
const chrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const base = path.resolve(__dirname, '../../../referencias/marca-pb/criativo-especialistas.png');
const id = `pb_aq_live${live}_${momento}_conv`;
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
const n = pessoas.length, larg = Math.min(300, Math.floor(1000 / n) + 40), passo = Math.floor((1000 - larg) / Math.max(n - 1, 1));
const fotos = pessoas.map((p, i) => {
  const [arq, nome, zoom = '1'] = p.split('='), z0 = parseFloat(zoom);
  const f = `p${i}${path.extname(arq)}`; fs.copyFileSync(arq, path.join(saida, f));
  const x = 40 + i * passo, z = i === Math.floor((n - 1) / 2) || i === Math.ceil((n - 1) / 2) ? 3 : 2;
  return `<div class="p" style="left:${x}px;width:${larg}px;z-index:${z}"><div class="ft"><img src="${f}"${z0 > 1 ? ` style="width:${z0 * 100}%;height:auto;margin-left:-${(z0 - 1) * 50}%;object-fit:fill"` : ''}></div><div class="nm">${nome}</div></div>`;
}).join('');

const html = `<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@500;600;700;800;900&display=swap" rel="stylesheet">
<style>
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1350px;overflow:hidden;font-family:Archivo,sans-serif;color:#1D1D1B;background:#fff;position:relative}
.bg{position:absolute;left:0;top:0;width:1080px;height:1350px;clip-path:inset(0 0 1140px 0)}
.arco{position:absolute;border:6px solid #EF7D00;border-radius:50%}
.p{position:absolute;top:215px;height:560px}
.ft{width:100%;height:500px;overflow:hidden;-webkit-mask-image:linear-gradient(#000 80%,transparent)}
.ft img{width:100%;height:100%;object-fit:cover;object-position:top center}
.nm{position:relative;margin:-26px auto 0;width:max-content;max-width:100%;background:#fff;border:3px solid #EF7D00;border-radius:999px;padding:8px 16px;font-weight:800;font-size:19px;white-space:nowrap}
.bloco{position:absolute;left:150px;width:780px;top:800px;display:flex;flex-direction:column;align-items:center;text-align:center}
.c{position:absolute;left:215px;width:650px;text-align:center}
.selo span{display:inline-block;background:${aovivo ? '#D3261A' : 'linear-gradient(90deg,#BC3709,#EF7D00)'};color:#fff;font-weight:800;font-size:24px;letter-spacing:3px;padding:11px 24px;border-radius:999px}
.h{margin-top:18px;font-weight:900;font-size:76px;line-height:1;letter-spacing:-2px;white-space:nowrap}
.h em,.tema em{font-style:normal;color:#EF7D00}
.rot{margin-top:22px;font-weight:800;font-size:20px;letter-spacing:4px;color:#BC3709}
.tema{margin-top:8px;width:700px;font-weight:700;font-size:36px;line-height:1.16;letter-spacing:-.5px}
.fio{top:1196px;left:390px;width:300px;height:3px;background:#EF7D00;border-radius:2px}
.rod{top:1216px;font-weight:800;font-size:24px;letter-spacing:1px}
.rod span{color:#EF7D00}
.sub{top:1256px;font-weight:600;font-size:20px;letter-spacing:3px;color:#6b6b68}
</style></head><body>
<div class="arco" style="left:-260px;top:240px;width:420px;height:420px"></div>
<div class="arco" style="right:-300px;top:520px;width:460px;height:460px"></div>
<div class="arco" style="left:-200px;bottom:-230px;width:380px;height:380px"></div>
<img class="bg" src="base.png">
${fotos}
<div class="bloco"><div class="selo"><span>${selo}</span></div>
<div class="h">${titulo}</div>
<div class="rot">TEMA · ${dia} · ${data}</div>
<div class="tema">${tema}</div></div>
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
