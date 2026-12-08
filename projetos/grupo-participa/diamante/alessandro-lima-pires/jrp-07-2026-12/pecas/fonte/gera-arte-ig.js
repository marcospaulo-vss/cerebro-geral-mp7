// Artes de grupo do ALP no molde do Instagram da Dra. Elaine (pasta do Drive 1t4xgegLHlukUSh8rl3jBYn1NhTKNP_B9, aprovado pelo MP em 08/12):
// 1080x1350, bloco de foto no topo, frase grande (branco + destaque), datas 07 08 09 com o dia em destaque, chamada, rodapé com nome e evento.
// Foto: retrato de estúdio do Alessandro (copy/grupo/imagens/foto_alp_estudio.jpg). Cores do ALP: azul-marinho e dourado.
// Uso: node gera-arte-ig.js <saida> <id> '<json>'   json: selo, l1, l2 (destaque), dia ('07'|'08'|'09'), lado (texto ao lado das datas), cta, ctab (destaque do cta)
const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const [saida, id, cfg] = process.argv.slice(2); const c = JSON.parse(cfg);
const foto = path.resolve(__dirname, '../../copy/grupo/imagens/foto_alp_estudio.jpg');
const chrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
fs.mkdirSync(saida, { recursive: true }); fs.copyFileSync(foto, path.join(saida, 'foto.jpg'));
const box = d => `<div class="box${d === c.dia ? ' on' : ''}"><div class="m">DEZ</div><div class="d">${d}</div></div>`;
const html = `<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Outfit:wght@300..900&display=swap" rel="stylesheet"><style>
*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1350px;overflow:hidden;background:#0d1426;color:#fff;font-family:Outfit,sans-serif;position:relative;font-variant-numeric:lining-nums}
.bloco{position:absolute;left:60px;top:60px;width:960px;height:520px;overflow:hidden;background:#151723}
.foto{position:absolute;right:110px;top:0;width:480px;height:520px;background:url(foto.jpg) -150px -95px/780px 780px no-repeat}
.fl{position:absolute;top:0;width:170px;height:520px}.fl.e{right:420px;background:linear-gradient(90deg,#151723,#15172300)}.fl.d{right:110px;background:linear-gradient(90deg,#15172300,#151723)}.fl.t{left:0;right:0;width:auto;height:60px;background:linear-gradient(#151723,#15172300)}
.selo{position:absolute;left:44px;top:44px;background:${c.vermelho ? '#E0262B' : '#E9B949'};color:${c.vermelho ? '#fff' : '#121826'};font-weight:800;font-size:34px;letter-spacing:.06em;padding:12px 24px}
.frase{position:absolute;left:60px;right:60px;top:630px;font-size:${c.tam || 70}px;line-height:1.08;font-weight:400;letter-spacing:-.01em}.frase b{color:#E9B949;font-weight:800}
.datas{position:absolute;left:60px;top:${c.topo || 900}px;display:flex;gap:20px;align-items:center}
.box{width:170px;height:150px;background:#18213a;text-align:center;padding-top:14px}.box .m{color:#E9B949;font-weight:800;font-size:30px;letter-spacing:.12em}.box .d{font-weight:800;font-size:92px;line-height:1}
.box.on{background:#E9B949;color:#121826}.box.on .m{color:#121826}
.lado{margin-left:18px;font-weight:800;font-size:28px;letter-spacing:.14em;line-height:1.35;color:#E9B949}.lado b{display:block;color:#fff;font-size:58px;letter-spacing:0;line-height:1}
.cta{position:absolute;left:60px;right:60px;top:${(c.topo || 900) + 200}px;font-size:52px;font-weight:400}.cta b{color:#E9B949;font-weight:800}
.rod{position:absolute;bottom:56px;font-size:24px;line-height:1.15}.rod b{font-weight:800}
</style></head><body>
<div class="bloco"><div class="foto"></div><div class="fl e"></div><div class="fl d"></div><div class="fl t"></div>${c.selo ? `<div class="selo">${c.selo}</div>` : ''}</div>
<div class="frase">${c.l1}${c.l2 ? ` <b>${c.l2}</b>` : ''}</div>
<div class="datas">${['07', '08', '09'].map(box).join('')}<div class="lado">${c.lado || 'ÀS 19H30<br>AO VIVO NO<b>YouTube</b>'}</div></div>
<div class="cta">${c.cta || ''}${c.ctab ? ` <b>${c.ctab}</b>` : ''}</div>
<div class="rod" style="left:60px"><b>ALESSANDRO</b><br>LIMA PIRES</div>
<div class="rod" style="right:60px;text-align:right"><b>JORNADA DA REVOLUÇÃO</b><br>PATRIMONIAL</div>
</body></html>`;
const f = path.join(saida, id + '.html'); fs.writeFileSync(f, html);
const x2 = path.join(saida, id + '@2x.png'), out = path.join(saida, id + '.jpg');
execFileSync(chrome, ['--headless=new', '--disable-gpu', '--hide-scrollbars', '--window-size=1080,1350', '--force-device-scale-factor=2', '--virtual-time-budget=12000', '--screenshot=' + x2, 'file://' + f], { stdio: 'ignore' });
execFileSync('sips', ['-s', 'format', 'jpeg', '-s', 'formatOptions', '88', '-z', '1350', '1080', x2, '--out', out], { stdio: 'ignore' });
console.log(out);
