// Artes da API da Live 3 (02/11) com um motivo para participar, uma composição diferente por momento (pedido do Marcos Paulo, 02/11):
//   hoje   → os 3 caminhos (testamento, doação em vida, seguro de vida): o que cada um resolve e o que deixa de fora
//   1hora  → contagem "falta 1 hora" + "você vai sair sabendo" (4 pontos)
//   aovivo → selo AO VIVO, a frase-mito "Já fiz testamento, minha família está protegida." Será? e quem está na live
// Identidade clean do PB (branco, laranja #EF7D00, Archivo, arcos, logo do criativo oficial). 1080x1350.
// Uso: node gera-arte-live3-motivo.js <pasta-de-saida> <hoje|1hora|aovivo>
const fs = require('fs'), path = require('path');
const { chromium } = require('playwright');
const [saida, momento] = process.argv.slice(2);
const ref = path.resolve(__dirname, '../../../referencias/marca-pb');
const id = `pb_aq_live3_${momento}_motivo`;
const NOMES = 'Anthony Sodré · Willian Loro · Bernardete';
fs.mkdirSync(saida, { recursive: true });
fs.copyFileSync(path.join(ref, 'criativo-especialistas.png'), path.join(saida, 'base.png'));
fs.copyFileSync(path.join(ref, 'live3_documentos.jpg'), path.join(saida, 'foto.jpg'));

const css = `*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1350px;overflow:hidden;font-family:Archivo,sans-serif;color:#1D1D1B;background:#fff;position:relative}
.bg{position:absolute;left:0;top:0;width:1080px;height:1350px;clip-path:inset(0 0 1150px 0)}
.arco{position:absolute;border:5px solid #EF7D00;border-radius:50%;opacity:.9}
.c{position:absolute;left:0;width:1080px;display:flex;flex-direction:column;align-items:center;text-align:center}
.selo{display:inline-block;border:2px solid #EF7D00;color:#BC3709;font-weight:800;font-size:20px;letter-spacing:4px;padding:9px 22px;border-radius:999px}
.linha{font-weight:800;font-size:22px;letter-spacing:4px;color:#6b6b68}
.tit{font-weight:800;letter-spacing:-1.5px;line-height:1.08}
.tit em{font-style:normal;color:#EF7D00}
.rod{position:absolute;left:0;width:1080px;text-align:center}
.fio{position:absolute;top:1188px;left:465px;width:150px;height:3px;background:#EF7D00;border-radius:2px}
.r1{top:1210px;font-weight:900;font-size:28px;letter-spacing:.5px}
.r1 span{color:#EF7D00}
.r2{top:1252px;font-weight:600;font-size:20px;letter-spacing:2px;color:#6b6b68}`;
const arcos = `<div class="arco" style="left:-330px;top:520px;width:440px;height:440px"></div>
<div class="arco" style="right:-340px;top:430px;width:460px;height:460px"></div>
<div class="arco" style="left:-230px;bottom:-260px;width:420px;height:420px"></div>
<div class="arco" style="right:-200px;bottom:-220px;width:360px;height:360px"></div><img class="bg" src="base.png">`;
const rodape = `<div class="fio"></div><div class="rod r1">SEMINÁRIO <span>PATRIMÔNIO BRASIL</span></div>
<div class="rod r2">9, 10 E 11 DE NOVEMBRO · 19H30 · ONLINE E GRATUITO</div>`;

const corpo = {
// ---------- É HOJE: os 3 caminhos ----------
hoje: [`
.cards{position:absolute;left:60px;top:545px;width:960px;display:flex;gap:20px}
.card{flex:1;background:#fff;border:2px solid #F3D3B3;border-radius:24px;padding:28px 22px 30px;box-shadow:0 10px 30px rgba(239,125,0,.10);text-align:left}
.num{width:46px;height:46px;border-radius:50%;background:#EF7D00;color:#fff;font-weight:900;font-size:24px;display:flex;align-items:center;justify-content:center}
.nome{margin-top:16px;font-weight:900;font-size:34px;line-height:1.05;letter-spacing:-.5px;min-height:72px}
.item{margin-top:20px;font-size:25px;line-height:1.25;font-weight:600;color:#3d3d3a;padding-left:34px;position:relative}
.item b{display:block;font-size:17px;letter-spacing:2.5px;font-weight:800;margin-bottom:3px}
.item i{position:absolute;left:0;top:0;width:26px;height:26px;border-radius:50%;font-style:normal;font-weight:900;font-size:15px;color:#fff;display:flex;align-items:center;justify-content:center}
.ok b{color:#2E7D32}.ok i{background:#2E7D32}.no b{color:#D3261A}.no i{background:#D3261A}
.faixa{position:absolute;left:60px;top:1060px;width:960px;background:#1D1D1B;color:#fff;border-radius:20px;padding:24px 30px;font-size:28px;font-weight:700;line-height:1.3;text-align:center}
.faixa em{font-style:normal;color:#EF7D00}`, `
<div class="c" style="top:226px"><div class="selo">LIVE DE AQUECIMENTO</div>
<div class="linha" style="margin-top:20px">HOJE · 19H30 · AO VIVO NO YOUTUBE</div>
<div class="tit" style="margin-top:16px;width:900px;font-size:52px">Testamento, doação ou seguro de vida evitam o <em>inventário</em>?</div>
<div style="margin-top:18px;font-size:23px;font-weight:600;color:#6b6b68">O que cada caminho resolve e o que ele deixa de fora</div></div>
<div class="cards">
 <div class="card"><div class="num">1</div><div class="nome">Testamento</div>
  <div class="item ok"><i>✓</i><b>RESOLVE</b>Diz quem fica com o quê</div>
  <div class="item no"><i>✕</i><b>NÃO RESOLVE</b>Não dispensa o inventário</div></div>
 <div class="card"><div class="num">2</div><div class="nome">Doação em vida</div>
  <div class="item ok"><i>✓</i><b>RESOLVE</b>Adianta a herança</div>
  <div class="item no"><i>!</i><b>CUIDADO</b>Imposto na hora e risco de briga na partilha</div></div>
 <div class="card"><div class="num">3</div><div class="nome">Seguro de vida</div>
  <div class="item ok"><i>✓</i><b>RESOLVE</b>Dinheiro fora do inventário</div>
  <div class="item no"><i>✕</i><b>NÃO RESOLVE</b>Imóveis, empresa e investimentos</div></div>
</div>
<div class="faixa">Já fez um desses? <em>Confira hoje se ele faz o que você imagina.</em></div>`],

// ---------- FALTA 1 HORA: contagem + o que você leva ----------
'1hora': [`
.relogio{position:absolute;left:70px;top:575px;width:330px;height:330px;border-radius:50%;background:#EF7D00;color:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;box-shadow:16px 16px 0 #FBDDBE}
.relogio .g{font-weight:900;font-size:150px;line-height:.9;letter-spacing:-6px}
.relogio .p{font-weight:800;font-size:26px;letter-spacing:5px;margin-top:6px}
.hora{position:absolute;left:70px;top:940px;width:330px;text-align:center;font-weight:800;font-size:22px;letter-spacing:3px;color:#6b6b68}
.hora b{display:block;font-size:44px;color:#1D1D1B;letter-spacing:0;margin-top:4px}
.lista{position:absolute;left:450px;top:540px;width:570px;background:#fff;padding:10px 0 10px 10px;border-radius:20px}
.lista h3{font-weight:900;font-size:34px;letter-spacing:-.3px;margin-bottom:18px}
.lista h3 em{font-style:normal;color:#EF7D00}
.pt{display:flex;gap:16px;align-items:flex-start;padding:18px 0;border-top:2px solid #F3E2D0;font-size:27px;line-height:1.28;font-weight:600;color:#3d3d3a}
.pt span{flex:none;width:34px;height:34px;border-radius:10px;background:#FDEBDA;color:#EF7D00;font-weight:900;font-size:18px;display:flex;align-items:center;justify-content:center;margin-top:1px}
.pt b{color:#1D1D1B}
.com{position:absolute;left:0;width:1080px;top:1110px;text-align:center;font-size:22px;font-weight:700;color:#6b6b68;letter-spacing:1px}
.com b{color:#1D1D1B}`, `
<div class="c" style="top:226px"><div class="selo">LIVE DE AQUECIMENTO</div>
<div class="linha" style="margin-top:20px">FALTA 1 HORA · AO VIVO NO YOUTUBE</div>
<div class="tit" style="margin-top:16px;width:900px;font-size:52px">O que o seu <em>testamento</em> não resolve, em 1 hora</div></div>
<div class="relogio"><div class="g">1h</div><div class="p">PARA COMEÇAR</div></div>
<div class="hora">HOJE ÀS<b>19h30</b></div>
<div class="lista"><h3>Você vai sair <em>sabendo:</em></h3>
 <div class="pt"><span>1</span><div>Por que o <b>testamento</b> não livra a família do inventário</div></div>
 <div class="pt"><span>2</span><div>Quando a <b>doação em vida</b> protege e quando cria briga</div></div>
 <div class="pt"><span>3</span><div>O que o <b>seguro de vida</b> deixa de fora</div></div>
 <div class="pt"><span>4</span><div>Como descobrir o <b>caminho certo</b> para a sua família</div></div>
</div>
<div class="com">COM <b>${NOMES.toUpperCase()}</b></div>`],

// ---------- AO VIVO: selo + frase-mito + quem está ----------
aovivo: [`
.live{display:inline-flex;align-items:center;gap:14px;background:#D3261A;color:#fff;font-weight:900;font-size:30px;letter-spacing:5px;padding:16px 34px;border-radius:999px;box-shadow:0 10px 30px rgba(211,38,26,.25)}
.live i{width:18px;height:18px;border-radius:50%;background:#fff;box-shadow:0 0 0 6px rgba(255,255,255,.35)}
.quadro{position:absolute;left:110px;top:560px;width:860px;height:420px}
.sombra{position:absolute;left:18px;top:18px;width:100%;height:100%;border-radius:28px;background:#EF7D00}
.foto{position:absolute;inset:0;border-radius:28px;overflow:hidden}
.foto img{width:100%;height:100%;object-fit:cover}
.veu{position:absolute;inset:0;background:linear-gradient(90deg,rgba(20,16,12,.92) 0%,rgba(20,16,12,.75) 55%,rgba(20,16,12,.15) 100%)}
.frase{position:absolute;left:50px;top:56px;width:560px;color:#fff;font-family:Archivo;font-weight:800;font-size:44px;line-height:1.12;letter-spacing:-1px}
.frase .aspas{color:#EF7D00;font-size:90px;line-height:.5;display:block;height:40px}
.sera{position:absolute;left:50px;top:300px;font-weight:900;font-size:56px;color:#EF7D00;letter-spacing:-1px}
.play{position:absolute;right:46px;bottom:40px;width:96px;height:96px;border-radius:50%;background:#fff;display:flex;align-items:center;justify-content:center}
.play:after{content:"";margin-left:8px;border-left:34px solid #D3261A;border-top:21px solid transparent;border-bottom:21px solid transparent}
.quem{position:absolute;left:0;width:1080px;top:1036px;text-align:center}
.quem .l{font-weight:800;font-size:18px;letter-spacing:4px;color:#6b6b68}
.quem .n{margin-top:8px;font-weight:900;font-size:30px}
.quem .n span{color:#EF7D00;margin:0 10px}`, `
<div class="c" style="top:230px"><div class="live"><i></i>AO VIVO AGORA</div>
<div class="tit" style="margin-top:28px;width:900px;font-size:50px">Testamento, doação ou seguro de vida evitam o <em>inventário</em>?</div>
<div style="margin-top:14px;font-size:23px;font-weight:700;color:#6b6b68;letter-spacing:1px">A LIVE JÁ COMEÇOU NO YOUTUBE · ENTRE AGORA</div></div>
<div class="quadro"><div class="sombra"></div><div class="foto"><img src="foto.jpg"><div class="veu"></div>
 <div class="frase"><span class="aspas">“</span>Já fiz testamento, minha família está protegida.”</div>
 <div class="sera">Será?</div><div class="play"></div></div></div>
<div class="quem"><div class="l">AO VIVO COM</div><div class="n">${NOMES.replace(/ · /g, '<span>·</span>')}</div></div>`],
}[momento];

const html = `<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@500;600;700;800;900&display=swap" rel="stylesheet">
<style>${css}${corpo[0]}</style></head><body>${arcos}${corpo[1]}${rodape}</body></html>`;
const f = path.resolve(saida, id + '.html');
fs.writeFileSync(f, html);
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1350 } });
  await p.goto('file://' + f, { waitUntil: 'networkidle' }); await p.evaluate(() => document.fonts.ready);
  const out = path.resolve(saida, id + '.jpg');
  await p.screenshot({ path: out, type: 'jpeg', quality: 90 }); await b.close(); console.log(out);
})();
