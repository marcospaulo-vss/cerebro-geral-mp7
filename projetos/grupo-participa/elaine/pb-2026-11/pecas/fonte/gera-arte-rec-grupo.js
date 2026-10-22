// Arte da recuperação de grupo do Patrimônio Brasil (MQL que se inscreveu e não entrou no grupo VIP).
// Identidade da página patrimoniobrasil.com.br: fundo creme, linhas e brilho laranja, Archivo,
// etiqueta de nome com borda laranja, logo refeito em SVG + texto para sair nítido no render 2x.
// Foto: recorte da Dra. Elaine (referencias/fotos/recortes). Vertical 4:5 (1080x1350).
// Uso: node gera-arte-rec-grupo.js <pasta-de-saida> [vip|geral]
const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const [saida, base = 'vip'] = process.argv.slice(2);
const foto = path.resolve(__dirname, '../../../referencias/fotos/recortes/elaine_estudio_sorriso_3.png');
const chrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const id = base === 'geral' ? 'pb_rec_grupo_geral' : 'pb_rec_grupo_mql';
const grupo = base === 'geral' ? 'oficial' : 'VIP';

const simbolo = `<svg viewBox="19.5 11.58 81 96.42" width="54" height="64"><defs><linearGradient id="g" x1="4" y1="60" x2="116" y2="60" gradientUnits="userSpaceOnUse">
<stop offset="0" stop-color="#BC3709"/><stop offset=".29" stop-color="#D65B04"/><stop offset=".75" stop-color="#EC7900"/><stop offset="1" stop-color="#EF7D00"/></linearGradient></defs>
<path d="M26 108 V48 L60 20 L94 48 V74 H46" fill="none" stroke="url(#g)" stroke-width="13" stroke-linejoin="miter" stroke-miterlimit="10"/></svg>`;

const html = `<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@400;500;600;700;800;900&display=swap" rel="stylesheet">
<style>
*{box-sizing:border-box;margin:0;padding:0}
:root{--l:#EF7D00;--le:#BC3709;--g:#1D1D1B;--creme:#FBF8F3}
html,body{width:1080px;height:1350px;overflow:hidden;font-family:'Archivo',sans-serif;background:var(--creme);color:var(--g);position:relative}
.linhas{position:absolute;inset:0}
.brilho{position:absolute;left:470px;top:330px;width:760px;height:760px;border-radius:50%;
  background:radial-gradient(circle,rgba(239,125,0,.55) 0%,rgba(249,180,117,.35) 38%,rgba(251,248,243,0) 70%)}
.marca{position:absolute;left:64px;top:56px;display:flex;align-items:center;gap:16px}
.marca .t1{font-weight:800;font-size:44px;letter-spacing:.5px;line-height:1}
.marca .t2{font-weight:600;font-size:22px;letter-spacing:21px;color:var(--l);margin-top:6px}
.foto{position:absolute;right:-30px;top:330px;height:1020px}
.k{position:absolute;left:64px;top:200px;font-weight:800;font-size:25px;letter-spacing:3px;color:var(--le)}
.barra{position:absolute;left:64px;top:244px;width:430px;height:16px;border-radius:99px;background:#E9E1D4;overflow:hidden}
.barra i{display:block;width:98%;height:100%;background:linear-gradient(90deg,#BC3709,#EF7D00)}
.h1{position:absolute;left:64px;top:296px;width:620px;font-weight:900;font-size:76px;line-height:1.02;letter-spacing:-2px}
.h1 em{font-style:normal;color:var(--l)}
.lista{position:absolute;left:64px;top:560px;width:520px;display:flex;flex-direction:column;gap:22px}
.lista div{display:flex;gap:16px;align-items:flex-start;font-size:32px;line-height:1.2;font-weight:500}
.lista b{font-weight:800}
.lista span.c{flex:none;width:40px;height:40px;border-radius:50%;background:var(--l);color:#fff;font-weight:900;font-size:24px;
  display:flex;align-items:center;justify-content:center;margin-top:-1px}
.tag{position:absolute;left:620px;top:930px;border:2px solid var(--l);border-radius:12px;background:rgba(29,29,27,.82);
  padding:10px 16px;font-weight:800;font-size:26px;line-height:1.1;color:#fff}
.tag b{display:block;color:var(--l)}
.rodape{position:absolute;left:0;right:0;bottom:0;height:300px;background:linear-gradient(180deg,rgba(29,29,27,0) 0,rgba(29,29,27,.92) 26%,#1D1D1B 40%)}
.data{position:absolute;left:0;right:0;top:1102px;text-align:center;color:#fff;font-weight:800;font-size:34px;letter-spacing:1px}
.data span{color:var(--l)}
.cta{position:absolute;left:90px;right:90px;top:1160px;text-align:center;border-radius:999px;padding:24px 20px;
  background:linear-gradient(180deg,#FF8E1F,#E86F00);color:#fff;font-weight:900;font-size:46px;letter-spacing:1px;
  box-shadow:0 12px 36px rgba(239,125,0,.5),inset 0 1px 0 rgba(255,255,255,.4)}
.toque{position:absolute;left:0;right:0;top:1290px;text-align:center;font-size:24px;color:rgba(255,255,255,.8)}
</style></head><body>
<svg class="linhas" width="1080" height="1350"><g fill="none" stroke="#EF7D00" stroke-width="4">
  <path d="M1080 250 H880 Q820 250 820 190 V0"/><path d="M0 1010 H130 Q190 1010 210 1060 L250 1150"/></g></svg>
<div class="brilho"></div>
<div class="marca">${simbolo}<div><div class="t1">PATRIMÔNIO</div><div class="t2">BRASIL</div></div></div>
<div class="k">SUA INSCRIÇÃO ESTÁ 98% CONCLUÍDA</div>
<div class="barra"><i></i></div>
<div class="h1">Falta só<br>1 passo: <em>entre<br>no grupo ${grupo}</em></div>
<div class="lista">
  <div><span class="c">✓</span><span>É no grupo que eu envio o <b>link das 3 aulas</b></span></div>
  <div><span class="c">✓</span><span>Os <b>materiais</b> de cada dia</span></div>
  <div><span class="c">✓</span><span>E os <b>avisos</b> do evento</span></div>
</div>
<img class="foto" src="elaine.png">
<div class="tag"><b>DRA. ELAINE</b>MONTENEGRO</div>
<div class="rodape"></div>
<div class="data">9, 10 E 11 DE NOVEMBRO <span>·</span> 19H30 <span>·</span> ONLINE</div>
<div class="cta">ENTRAR NO GRUPO</div>
<div class="toque">Toque em <b>Entrar no grupo</b> aqui embaixo ↓</div>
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
