// Arte "manchete de jornal" do GI20 (29/10/2026, 15h), pedido do Marcos Paulo com modelo de referência (capa de jornal P&B).
// Tema: TCU aprovou 11,3% de alíquota de referência da CBS (o mercado esperava ~9,2%). Copy do GI20 já aprovada.
// Três modelos: A (capa clássica, como o modelo), B (número gigante), C (recorte de jornal com a foto em cor).
// Jornal fictício, sem marca de veículo real. Uso: node gera-manchete-29.js <pasta-de-saida> [A|B|C]
const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const [saida, filtro] = process.argv.slice(2);
const FOTOS = path.resolve(__dirname, '../../../referencias/fotos/recortes');
const chrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const fontes = `<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700;900&family=Old+Standard+TT:ital,wght@0,400;0,700;1,400&family=DM+Sans:wght@500;700;800&display=swap" rel="stylesheet">`;
const papel = `background-color:#ECE8E0;background-image:
  radial-gradient(rgba(0,0,0,.05) 1px,transparent 1px),
  repeating-linear-gradient(0deg,rgba(0,0,0,.035) 0 2px,transparent 2px 9px);background-size:6px 6px,100% 9px;`;
const base = `*{box-sizing:border-box;margin:0;padding:0}html,body{width:1080px;height:1080px;overflow:hidden}
body{${papel}font-family:'Old Standard TT',serif;color:#111;position:relative}
.colunas{position:absolute;inset:0;opacity:.10;background:repeating-linear-gradient(90deg,transparent 0 200px,rgba(0,0,0,.6) 200px 201px,transparent 201px 216px);}
.selo{position:absolute;right:56px;bottom:40px;background:#F57C00;color:#fff;font-family:'DM Sans';font-weight:800;font-size:30px;letter-spacing:1.5px;padding:16px 26px;border-radius:6px;box-shadow:0 8px 24px rgba(245,124,0,.35)}`;
const M = {
A: `<style>${base}
.mast{position:absolute;top:44px;left:0;right:0;text-align:center;font-family:'Playfair Display';font-weight:900;font-size:128px;letter-spacing:4px;line-height:1}
.linha{position:absolute;left:60px;right:60px;border-top:3px solid #111}
.meta{position:absolute;top:196px;left:64px;right:64px;display:flex;justify-content:space-between;font-size:30px;font-weight:700}
.tit{position:absolute;top:262px;left:60px;right:60px;font-family:'Old Standard TT';font-weight:700;font-size:40px;line-height:1.16;letter-spacing:1px;text-transform:uppercase;color:#333}
.foto{position:absolute;left:60px;top:440px;width:560px;height:500px;background:linear-gradient(#bdbdbd,#7a7a7a);overflow:hidden}
.foto img{position:absolute;bottom:0;left:50%;transform:translateX(-50%);height:560px;filter:grayscale(1) contrast(1.1)}
.cit{position:absolute;left:650px;right:60px;top:440px;font-size:30px;line-height:1.38}
.ass{position:absolute;left:650px;top:860px;font-size:24px;font-style:italic;color:#444}
</style><div class="colunas"></div>
<div class="mast">MANCHETE</div><div class="linha" style="top:180px"></div>
<div class="meta"><span>Quinta, 29/10/2026</span><span>Guardiões do Legado</span></div><div class="linha" style="top:244px"></div>
<div class="tit">TCU aprova 11,3% para o novo imposto federal sobre consumo. O mercado esperava 9,2%.</div>
<div class="foto"><img src="elaine_estudio_sorriso_1.png"></div>
<div class="cit">“Durante meses, quem fez as contas do próprio patrimônio usou 9,21%. Saiu 11,3%. Isso pesa ainda mais em quem tem empresa ou imóveis alugados. Hoje eu mostro o que muda a partir de janeiro e o que ainda dá tempo de fazer.”</div>
<div class="ass">Dra. Elaine Montenegro</div>
<div class="linha" style="top:965px"></div><div class="selo">HOJE · 19H30 · PELO ZOOM</div>`,
B: `<style>${base}
.mast{position:absolute;top:40px;left:60px;right:60px;display:flex;justify-content:space-between;align-items:flex-end;border-bottom:6px double #111;padding-bottom:12px}
.mast b{font-family:'Playfair Display';font-weight:900;font-size:92px;line-height:1}
.mast span{font-size:26px;font-weight:700;text-align:right;line-height:1.3}
.kick{position:absolute;top:196px;left:60px;font-family:'DM Sans';font-weight:800;font-size:28px;letter-spacing:4px;color:#F57C00}
.num{position:absolute;top:226px;left:52px;font-family:'Playfair Display';font-weight:900;font-size:230px;line-height:1;letter-spacing:-6px}
.ant{position:absolute;top:270px;left:700px;font-family:'Playfair Display';font-weight:700;font-size:92px;color:#777;text-decoration:line-through;text-decoration-thickness:7px;text-decoration-color:#C62828}
.antl{position:absolute;top:380px;left:700px;font-size:26px;color:#444}
.sub{position:absolute;top:520px;left:60px;width:560px;font-size:36px;line-height:1.3;font-weight:700}
.txt{position:absolute;top:740px;left:60px;width:560px;font-size:25px;line-height:1.45;color:#333}
.foto{position:absolute;right:60px;top:520px;width:360px;height:420px;background:linear-gradient(#c9c9c9,#8a8a8a);overflow:hidden;border:6px solid #fff;box-shadow:0 6px 18px rgba(0,0,0,.25)}
.foto img{position:absolute;bottom:0;left:50%;transform:translateX(-50%);height:440px;filter:grayscale(1) contrast(1.1)}
.leg{position:absolute;right:60px;top:950px;width:360px;font-size:21px;font-style:italic;color:#444}
.selo{left:60px;right:auto}
</style><div class="colunas"></div>
<div class="mast"><b>O LEGADO</b><span>Edição de quinta<br>29/10/2026</span></div>
<div class="kick">NOVO IMPOSTO FEDERAL SOBRE CONSUMO</div>
<div class="num">11,3%</div>
<div class="ant">9,21%</div><div class="antl">o número que todos usaram</div>
<div class="sub">TCU aprova alíquota da CBS acima do esperado. A conta muda a partir de janeiro.</div>
<div class="txt">Somada ao imposto de estados e municípios, a carga sobre consumo pode chegar a 30%, uma das maiores do mundo.</div>
<div class="foto"><img src="elaine_sala_blazer_azul.png"></div>
<div class="leg">Dra. Elaine Montenegro explica hoje o que muda no seu patrimônio.</div>
<div class="selo">HOJE · 19H30 · PELO ZOOM</div>`,
C: `<style>${base}
body{background:#141414}
.rec{position:absolute;left:70px;top:90px;width:760px;height:760px;${papel}transform:rotate(-3deg);box-shadow:0 18px 50px rgba(0,0,0,.6);padding:44px 46px;clip-path:polygon(0 1%,4% 0,12% 1.2%,22% 0,33% .8%,45% 0,58% 1%,70% 0,83% 1.1%,94% 0,100% 1%,99% 18%,100% 40%,99.2% 62%,100% 85%,99% 100%,86% 99%,72% 100%,58% 99.2%,44% 100%,30% 99%,16% 100%,3% 99%,0 97%,.8% 75%,0 52%,1% 30%)}
.tag{display:inline-block;background:#C62828;color:#fff;font-family:'DM Sans';font-weight:800;font-size:24px;letter-spacing:3px;padding:6px 14px}
.data{float:right;font-size:24px;font-weight:700;margin-top:6px}
.h{font-family:'Playfair Display';font-weight:900;font-size:68px;line-height:1.04;margin-top:26px;letter-spacing:-1px;width:520px}
.s{font-size:31px;line-height:1.35;margin-top:24px;border-top:3px solid #111;padding-top:18px;width:500px}
.s b{color:#C62828}
.foto{position:absolute;right:-60px;bottom:0;height:840px;filter:drop-shadow(0 10px 30px rgba(0,0,0,.6))}
.faixa{position:absolute;left:0;right:0;bottom:0;height:150px;background:linear-gradient(transparent,#000 70%)}
.selo{right:auto;left:70px;bottom:48px;font-size:32px}
.frase{position:absolute;left:70px;bottom:118px;color:#fff;font-family:'DM Sans';font-weight:700;font-size:34px}
</style>
<div class="rec"><span class="tag">URGENTE</span><span class="data">29/10/2026</span>
<div class="h">Imposto novo sobre consumo sai em 11,3%, acima do esperado</div>
<div class="s">O mercado projetava <b>9,2%</b>. Com estados e municípios, a carga pode chegar a 30%.</div></div>
<img class="foto" src="elaine_estudio_sorriso_3.png"><div class="faixa"></div>
<div class="frase">Hoje eu explico o que muda para você.</div>
<div class="selo">HOJE · 19H30 · PELO ZOOM</div>`,
};
fs.mkdirSync(saida, { recursive: true });
for (const f of fs.readdirSync(FOTOS)) if (f.endsWith('.png')) fs.copyFileSync(path.join(FOTOS, f), path.join(saida, f));
for (const [k, corpo] of Object.entries(M)) {
  if (filtro && k !== filtro) continue;
  const id = 'sem_atm_27_gi20_manchete_' + k.toLowerCase(), f = path.join(saida, id + '.html');
  fs.writeFileSync(f, `<!doctype html><html><head><meta charset="utf-8">${fontes}</head><body>${corpo}</body></html>`);
  const png = path.join(saida, id + '@2x.png'), jpg = path.join(saida, id + '.jpg');
  execFileSync(chrome, ['--headless=new', '--disable-gpu', '--hide-scrollbars', '--window-size=1080,1080', '--force-device-scale-factor=2', '--virtual-time-budget=12000', '--screenshot=' + png, 'file://' + f], { stdio: 'ignore' });
  execFileSync('sips', ['-s', 'format', 'jpeg', '-s', 'formatOptions', '90', '-z', '1080', '1080', png, '--out', jpg], { stdio: 'ignore' });
  console.log(path.basename(jpg));
}
