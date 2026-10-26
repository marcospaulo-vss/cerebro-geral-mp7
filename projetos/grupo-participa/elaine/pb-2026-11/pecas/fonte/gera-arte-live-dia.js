// Artes do dia de live do aquecimento do Patrimônio Brasil: "é hoje", "falta 1 hora" e "ao vivo agora".
// Mesmo modelo escuro da agenda (gera-arte-agenda-escura.js), só com o tema da live, sem a programação.
// Também faz as artes dos CPLs (aulas do seminário): live = cpl1 a cpl3, momentos hoje | tema | 1hora | aovivo | andamento | amanha | carrinho.
// Vertical 4:5 (1080x1350). Uso: node gera-arte-live-dia.js <pasta-de-saida> <live: 1 a 4 ou cpl1 a cpl3> <momento>
const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const [saida, live = '1', momento = 'hoje'] = process.argv.slice(2);
const chrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const foto = path.resolve(__dirname, '../../../referencias/fotos/recortes/elaine_escritorio_escuro.png');
const cpl = live.startsWith('cpl'), n = live.replace('cpl', '');
const id = cpl ? `pb_${live}_${momento}` : `pb_aq_live${live}_${momento}`;

// [dia da semana, data, tema com a palavra-chave em <em>]
const lives = {
  '1': ['SEGUNDA-FEIRA', '26/10', 'Como a <em>reeleição</em> do presidente Lula vai afetar o patrimônio da sua família?'],
  '2': ['QUARTA-FEIRA', '28/10', 'Como falar de <em>herança</em> com a família sem virar briga?'],
  '3': ['SEGUNDA-FEIRA', '02/11', 'Testamento, doação ou seguro de vida evitam o <em>inventário</em>?'],
  '4': ['QUARTA-FEIRA', '04/11', 'Como a <em>reforma tributária</em> muda o imposto que seus filhos vão pagar?'],
  cpl1: ['SEGUNDA-FEIRA', '09/11', 'Será que a sua família precisa de <em>estruturação patrimonial</em>?'],
  cpl2: ['TERÇA-FEIRA', '10/11', 'Como evitar o <em>inventário</em> e proteger o que a sua família construiu'],
  cpl3: ['QUARTA-FEIRA', '11/11', 'A ferramenta que protege o seu patrimônio <em>de vez</em>'],
};
// [selo, título grande (destaque em <em>), linha de apoio]
const momentos = (live) => ({
  hoje: [`LIVE ${live} · YOUTUBE`, 'É <em>hoje</em>, às 19h30', 'AO VIVO NO YOUTUBE · HORÁRIO DE BRASÍLIA'],
  '1hora': [`LIVE ${live} · YOUTUBE`, 'Falta <em>1 hora</em>', 'ÀS 19H30 · AO VIVO NO YOUTUBE'],
  aovivo: ['● AO VIVO AGORA', 'Começou: estamos <em>ao vivo</em>', 'NO YOUTUBE · ENTRE PELO BOTÃO'],
});
const momentosCpl = (n) => ({
  hoje: [`AULA ${n} · AO VIVO`, 'É <em>hoje</em>, às 19h30', 'SEMINÁRIO PATRIMÔNIO BRASIL · HORÁRIO DE BRASÍLIA'],
  tema: [`AULA ${n} · HOJE, 19H30`, 'O que você vai <em>ver hoje</em>', 'ÀS 19H30 · HORÁRIO DE BRASÍLIA'],
  '1hora': [`AULA ${n} · AO VIVO`, 'Falta <em>1 hora</em>', 'ÀS 19H30 · HORÁRIO DE BRASÍLIA'],
  aovivo: ['● AO VIVO AGORA', 'Começou: estamos <em>ao vivo</em>', `AULA ${n} · ENTRE PELO BOTÃO`],
  andamento: ['● AO VIVO AGORA', 'Ainda dá <em>tempo</em>', `A AULA ${n} ESTÁ NO AR · ENTRE PELO BOTÃO`],
  amanha: [`AMANHÃ · 19H30`, `Amanhã tem a <em>aula ${+n + 1}</em>`, 'SEMINÁRIO PATRIMÔNIO BRASIL · HORÁRIO DE BRASÍLIA'],
  carrinho: ['SESSÃO DE VIABILIDADE', '<em>Aberta</em> até 23h59', 'CONDIÇÃO VÁLIDA SÓ HOJE, 11/11'],
});
const chave = cpl && momento === 'amanha' ? 'cpl' + (+n + 1) : live;
let [dia, data, tema] = lives[chave];
const [selo, titulo, apoio] = (cpl ? momentosCpl(n) : momentos(live))[momento];
let rotulo = cpl ? `TEMA DA AULA ${chave.replace('cpl', '')}` : `TEMA DA LIVE ${live}`;
if (momento === 'carrinho') { rotulo = 'O PRÓXIMO PASSO'; dia = 'SÓ HOJE'; tema = 'Sessão de Viabilidade com um dos escritórios do Patrimônio <em>Brasil</em>'; }
const topo = cpl ? `SEMINÁRIO PATRIMÔNIO BRASIL · AULA ${n}` : `JORNAL PATRIMÔNIO BRASIL · LIVE ${live}`;

const simbolo = (w, h) => `<svg viewBox="19.5 11.58 81 96.42" width="${w}" height="${h}"><defs><linearGradient id="g${w}" x1="4" y1="60" x2="116" y2="60" gradientUnits="userSpaceOnUse">
<stop offset="0" stop-color="#BC3709"/><stop offset=".29" stop-color="#D65B04"/><stop offset=".75" stop-color="#EC7900"/><stop offset="1" stop-color="#EF7D00"/></linearGradient></defs>
<path d="M26 108 V48 L60 20 L94 48 V74 H46" fill="none" stroke="url(#g${w})" stroke-width="13" stroke-linejoin="miter" stroke-miterlimit="10"/></svg>`;

const html = `<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;1,700&family=Montserrat:wght@600;700;800;900&family=Courier+Prime:wght@700&display=swap" rel="stylesheet">
<style>
*{box-sizing:border-box;margin:0;padding:0}
:root{--l:#EF7D00;--creme:#F1E9DD;--bege:#C9B9A6;--fundo:#121110}
html,body{width:1080px;height:1350px;overflow:hidden;background:var(--fundo);color:var(--creme);font-family:'Montserrat',sans-serif;position:relative}
.foto{position:absolute;right:-170px;bottom:0;height:1180px;opacity:.55;filter:grayscale(.15)}
.vinheta{position:absolute;inset:0;background:linear-gradient(90deg,#121110 0,rgba(18,17,16,.95) 48%,rgba(18,17,16,.25) 75%,rgba(18,17,16,.1) 100%),linear-gradient(0deg,#121110 0,rgba(18,17,16,0) 38%)}
.topo{position:absolute;left:60px;right:60px;top:44px;display:flex;justify-content:space-between;font-family:'Courier Prime',monospace;font-size:17px;letter-spacing:6px}
.topo .d{color:var(--bege)}
.fio{position:absolute;left:60px;right:60px;height:1px;background:rgba(241,233,221,.18)}
.selo{position:absolute;left:60px;top:150px;background:var(--l);color:#fff;font-weight:900;font-size:30px;letter-spacing:4px;padding:12px 24px;border-radius:4px}
.h1{position:absolute;left:58px;top:240px;width:760px;font-family:'Cormorant Garamond',serif;font-weight:500;font-size:118px;line-height:.98;letter-spacing:-1px}
.h1 em{font-weight:700;font-style:italic;color:var(--l)}
.apoio{position:absolute;left:62px;top:500px;font-weight:800;font-size:21px;letter-spacing:2px;color:var(--bege)}
.cartao{position:absolute;left:60px;top:590px;width:660px;padding:34px 38px 38px;border-left:6px solid var(--l)}
.rot{font-weight:900;font-size:18px;letter-spacing:4px;color:var(--l)}
.dd{margin-top:8px;font-weight:800;font-size:22px;letter-spacing:1.5px;color:#D9A77A}
.tema{margin-top:18px;font-family:'Cormorant Garamond',serif;font-weight:600;font-size:56px;line-height:1.06;color:var(--creme)}
.tema em{font-weight:700;font-style:italic;color:var(--l)}
.rodape{position:absolute;left:60px;right:60px;top:1180px}
.sem{font-weight:900;font-size:26px;letter-spacing:1px}
.sem span{color:var(--l)}
.marca{position:absolute;left:60px;top:1250px;display:flex;align-items:center;gap:12px;font-family:'Cormorant Garamond',serif;font-size:38px}
.marca em{font-weight:700;font-style:italic}
.marca i{font-style:normal;color:var(--l)}
</style></head><body>
<img class="foto" src="elaine.png">
<div class="vinheta"></div>
<div class="topo"><span>${topo}</span><span class="d">${data} · 19H30</span></div>
<div class="fio" style="top:84px"></div>
<div class="selo">${selo}</div>
<div class="h1">${titulo}</div>
<div class="apoio">${apoio}</div>
<div class="cartao"><div class="rot">${rotulo}</div><div class="dd">${dia} · ${data}</div><div class="tema">${tema}</div></div>
<div class="fio" style="top:1158px"></div>
<div class="rodape"><div class="sem">SEMINÁRIO <span>·</span> 9, 10 E 11 DE NOVEMBRO <span>·</span> 19H30</div></div>
<div class="marca">${simbolo(30, 36)}<span>Patrimônio <em>Brasil</em><i>.</i></span></div>
</body></html>`;

fs.mkdirSync(saida, { recursive: true });
fs.copyFileSync(foto, path.join(saida, 'elaine.png'));
const f = path.join(saida, id + '.html');
fs.writeFileSync(f, html);
const out2x = path.join(saida, id + '@2x.png'), out = path.join(saida, id + '.jpg');
execFileSync(chrome, ['--headless=new', '--disable-gpu', '--hide-scrollbars', '--window-size=1080,1350',
  '--force-device-scale-factor=2', '--virtual-time-budget=12000', '--screenshot=' + out2x, 'file://' + f], { stdio: 'ignore' });
execFileSync('sips', ['-s', 'format', 'jpeg', '-s', 'formatOptions', '88', '-z', '1350', '1080', out2x, '--out', out], { stdio: 'ignore' });
console.log(out);
