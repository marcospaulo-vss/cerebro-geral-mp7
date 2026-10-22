// Artes v7 da API do ATM 2 da Dra. Elaine (Reunião com os Guardiões do Legado, ter 27/10/2026, 19h30).
// Pedido do Marcos Paulo em 22/10: a identidade é a foto de perfil branca (referencias/perfil_27-10.png:
// fundo claro que escurece, círculo e telhado laranja, "27/10" grande com brilho). A v6 (preta) foi recusada.
// Cada peça é um capítulo do Rafael ou um assunto novo: o gancho fica no topo, a foto com o 27/10 no meio,
// a hora e "SE INSCREVA PARA PARTICIPAR" embaixo. Vertical 4:5 (1080x1350).
// Regras da base: sem holding, blindagem, aula, replay, travessão. Primeira pessoa dela.
// Uso: node gera-artes-v7.js <pasta-de-saida> [id]
const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const [saida, filtro] = process.argv.slice(2);
const perfil = path.resolve(__dirname, '../../../referencias/perfil_27-10.png');
const chrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';

const pecas = [
  { id: 'sem_atm_27_r1', k: 'CAPÍTULO 1 · O CASO DO RAFAEL', h1: 'O apartamento estava quitado.', em: 'A conta do inventário, não.' },
  { id: 'sem_atm_27_r2', k: 'ASSUNTO NOVO', h1: 'Um assunto que eu nunca', em: 'abri no Seminário.' },
  { id: 'sem_atm_27_r3', k: 'CAPÍTULO 2 · O CASO DO RAFAEL', h1: 'Quase metade.', em: 'Foi o que ficou no inventário.' },
  { id: 'sem_atm_27_r4', k: 'O QUE MUDOU COM A REFORMA', h1: 'Esperar', em: 'ficou mais caro.' },
];

const fontes = `<link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@500;700;800&family=Space+Grotesk:wght@600;700&display=swap" rel="stylesheet">`;
const html = p => `<!doctype html><html><head><meta charset="utf-8">${fontes}<style>
*{box-sizing:border-box;margin:0;padding:0}:root{--l:#F57C00}
html,body{width:1080px;height:1350px;overflow:hidden;font-family:'DM Sans',sans-serif;
  background:linear-gradient(180deg,#F4F4F4 0%,#EDEDED 20%,#E6E6E6 30%,#000 82%,#000 100%)}
.foto{position:absolute;left:0;top:215px;width:1080px;height:1080px;
  -webkit-mask-image:linear-gradient(180deg,transparent 0,#000 90px);mask-image:linear-gradient(180deg,transparent 0,#000 90px)}
.k{position:absolute;left:0;right:0;top:46px;text-align:center;font-weight:800;letter-spacing:5px;font-size:24px;color:var(--l)}
.h1{position:absolute;left:40px;right:40px;top:88px;text-align:center;font-family:'Space Grotesk',sans-serif;font-weight:700;
  font-size:62px;line-height:1.05;letter-spacing:-1.5px;color:#111}
.h1 em{font-style:normal;color:var(--l)}
.hora{position:absolute;left:0;right:0;top:1138px;text-align:center;font-family:'Space Grotesk',sans-serif;font-weight:700;
  font-size:44px;letter-spacing:1px;color:#fff;text-shadow:0 0 18px rgba(255,255,255,.55),0 2px 4px rgba(0,0,0,.5)}
.cta{position:absolute;left:60px;right:60px;top:1203px;text-align:center;border-radius:999px;padding:24px 20px;
  background:linear-gradient(180deg,#FF8E1F,#E86F00);color:#fff;font-weight:800;font-size:44px;letter-spacing:.5px;
  box-shadow:0 12px 36px rgba(245,124,0,.55),inset 0 1px 0 rgba(255,255,255,.4)}
.toque{position:absolute;left:0;right:0;top:1312px;text-align:center;font-size:22px;color:rgba(255,255,255,.75)}
</style></head><body>
<img class="foto" src="perfil_27-10.png">
<div class="k">${p.k}</div>
<div class="h1">${p.h1}<br><em>${p.em}</em></div>
<div class="hora">TERÇA · 19H30 · AO VIVO</div>
<div class="cta">SE INSCREVA PARA PARTICIPAR</div>
<div class="toque">Toque em <b>Ver detalhes</b> aqui embaixo ↓</div>
</body></html>`;

fs.mkdirSync(saida, { recursive: true });
fs.copyFileSync(perfil, path.join(saida, 'perfil_27-10.png'));
for (const p of pecas.filter(p => !filtro || p.id === filtro)) {
  const f = path.join(saida, p.id + '.html');
  fs.writeFileSync(f, html(p));
  const out2x = path.join(saida, p.id + '@2x.png'), out = path.join(saida, p.id + '.jpg');
  execFileSync(chrome, ['--headless=new', '--disable-gpu', '--hide-scrollbars', '--window-size=1080,1350',
    '--force-device-scale-factor=2', '--virtual-time-budget=12000', '--screenshot=' + out2x, 'file://' + f], { stdio: 'ignore' });
  execFileSync('sips', ['-s', 'format', 'jpeg', '-s', 'formatOptions', '88', '-z', '1350', '1080', out2x, '--out', out], { stdio: 'ignore' });
  console.log(path.basename(out));
}
