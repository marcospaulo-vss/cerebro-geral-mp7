// Artes do Patrimônio Brasil na identidade do criativo oficial (Drive, "CRIATIVO - PATRIMÔNIO BRASIL.png", 02/10):
// fundo branco, arcos laranja, logo PATRIMÔNIO BRASIL e os 5 especialistas no topo (a comunicação é do conjunto, não só da Elaine).
// A metade de baixo é refeita por momento. Base: referencias/marca-pb/criativo-especialistas.png. Vertical 4:5 (1080x1350).
// Uso: node gera-arte-especialistas.js <pasta-de-saida> <live: 1 a 4 ou cpl1 a cpl3> <momento: hoje | 1hora | aovivo | andamento | amanha>
const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const [saida, live = '2', momento = 'hoje'] = process.argv.slice(2);
const chrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const base = path.resolve(__dirname, '../../../referencias/marca-pb/criativo-especialistas.png');
const cpl = live.startsWith('cpl'), n = live.replace('cpl', '');
const id = cpl ? `pb_${live}_${momento}_esp` : `pb_aq_live${live}_${momento}_esp`;

// [dia da semana, data, tema com a palavra-chave em <em>]
const lives = {
  '1': ['SEGUNDA', '26/10', 'Como a <em>reeleição</em> do presidente Lula vai afetar o patrimônio da sua família?'],
  '2': ['QUARTA', '28/10', 'Como falar de <em>herança</em> com a família sem virar briga?'],
  '3': ['SEGUNDA', '02/11', 'Testamento, doação ou seguro de vida evitam o <em>inventário</em>?'],
  '4': ['QUARTA', '04/11', 'Como a <em>reforma tributária</em> muda o imposto que seus filhos vão pagar?'],
  cpl1: ['SEGUNDA', '09/11', 'Será que a sua família precisa de <em>estruturação patrimonial</em>?'],
  cpl2: ['TERÇA', '10/11', 'Como evitar o <em>inventário</em> e proteger o que a sua família construiu'],
  cpl3: ['QUARTA', '11/11', 'A ferramenta que protege o seu patrimônio <em>de vez</em>'],
};
const rot = cpl ? `AULA ${n}` : `LIVE ${live}`;
// [selo, título (destaque em <em>)]
const momentos = {
  hoje: [`${rot} · AO VIVO NO YOUTUBE`, 'É <em>hoje</em>, às 19h30'],
  '1hora': [`${rot} · ÀS 19H30`, 'Falta <em>1 hora</em>'],
  aovivo: ['● AO VIVO AGORA', 'Estamos <em>ao vivo</em>'],
  andamento: ['● AO VIVO AGORA', 'Ainda dá <em>tempo</em>'],
  amanha: ['AMANHÃ · 19H30', `Amanhã tem a <em>${cpl ? 'aula ' + (+n + 1) : 'live'}</em>`],
};
const chave = cpl && momento === 'amanha' ? 'cpl' + (+n + 1) : live;
const [dia, data, tema] = lives[chave];
const [selo, titulo] = momentos[momento];
const aovivo = momento === 'aovivo' || momento === 'andamento';

const html = `<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@500;600;700;800;900&display=swap" rel="stylesheet">
<style>
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1350px;overflow:hidden;font-family:Archivo,sans-serif;color:#1D1D1B;background:#fff;position:relative}
.bg{position:absolute;inset:0;width:1080px;height:1350px}
.tapa{position:absolute;left:200px;top:800px;width:700px;height:550px;background:#fff;box-shadow:0 0 18px 14px #fff}
.bloco{position:absolute;left:150px;width:780px;top:788px;display:flex;flex-direction:column;align-items:center;text-align:center}
.c{position:absolute;left:215px;width:650px;text-align:center}
.selo span{display:inline-block;background:${aovivo ? '#D3261A' : 'linear-gradient(90deg,#BC3709,#EF7D00)'};color:#fff;font-weight:800;font-size:25px;letter-spacing:3px;padding:12px 26px;border-radius:999px}
.h{margin-top:22px;font-weight:900;font-size:80px;line-height:1;letter-spacing:-2px;white-space:nowrap}
.h em{font-style:normal;color:#EF7D00}
.rot{margin-top:26px;font-weight:800;font-size:21px;letter-spacing:4px;color:#BC3709}
.tema{margin-top:10px;width:680px;font-weight:700;font-size:38px;line-height:1.16;letter-spacing:-.5px}
.tema em{font-style:normal;color:#EF7D00}
.fio{top:1186px;left:390px;width:300px;height:3px;background:#EF7D00;border-radius:2px}
.rod{top:1210px;font-weight:800;font-size:24px;letter-spacing:1px}
.rod span{color:#EF7D00}
.sub{top:1250px;font-weight:600;font-size:20px;letter-spacing:3px;color:#6b6b68}
</style></head><body>
<img class="bg" src="base.png"><div class="tapa"></div>
<div class="bloco"><div class="selo"><span>${selo}</span></div>
<div class="h">${titulo}</div>
<div class="rot">TEMA · ${dia} · ${data}</div>
<div class="tema">${tema}</div></div>
<div class="c fio"></div>
<div class="c rod">SEMINÁRIO <span>·</span> 9, 10 E 11 DE NOVEMBRO <span>·</span> 19H30</div>
<div class="c sub">ONLINE E GRATUITO · HORÁRIO DE BRASÍLIA</div>
</body></html>`;

fs.mkdirSync(saida, { recursive: true });
fs.copyFileSync(base, path.join(saida, 'base.png'));
const f = path.join(saida, id + '.html');
fs.writeFileSync(f, html);
const out2x = path.join(saida, id + '@2x.png'), out = path.join(saida, id + '.jpg');
execFileSync(chrome, ['--headless=new', '--disable-gpu', '--hide-scrollbars', '--window-size=1080,1350',
  '--force-device-scale-factor=2', '--virtual-time-budget=12000', '--screenshot=' + out2x, 'file://' + f], { stdio: 'ignore' });
execFileSync('sips', ['-s', 'format', 'jpeg', '-s', 'formatOptions', '88', '-z', '1350', '1080', out2x, '--out', out], { stdio: 'ignore' });
console.log(out);
