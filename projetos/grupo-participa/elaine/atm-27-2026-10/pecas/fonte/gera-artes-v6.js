// Artes v6 da API do ATM 2 da Dra. Elaine (Reunião com os Guardiões do Legado, ter 27/10/2026, 19h30).
// Pedido do Marcos Paulo em 22/10, depois do M1 (2,5% de Sair, poucas inscrições): a persuasão vai para a imagem,
// porque o texto do template precisa continuar aviso para a Meta manter Utilidade.
// Cada arte: um gancho da história do Rafael em letras grandes, a data enorme e o pedido "Se inscreva para participar".
// Vertical 4:5 (1080x1350), o maior espaço que o WhatsApp mostra sem cortar. Mesma identidade da v5 (preto, laranja, ela recortada).
// Regras da base: sem holding, blindagem, aula, replay, travessão. Primeira pessoa dela.
// Uso: node gera-artes-v6.js <pasta-de-saida> [id]   (recortes em ../../../referencias/fotos/recortes)
const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const [saida, filtro] = process.argv.slice(2);
const recortes = path.resolve(__dirname, '../../../referencias/fotos/recortes');
const chrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';

const pecas = [
  { id: 'sem_atm_27_v6_a', foto: 'elaine_estudio_sorriso_2.png', k: 'A HISTÓRIA QUE EU CONTO NO SEMINÁRIO',
    h1: 'O Rafael perdeu <b>quase metade</b> do que os pais construíram.',
    sub: 'Não foi briga. Foi falta de organização. Na terça, eu mostro como proteger a sua família disso.' },
  { id: 'sem_atm_27_v6_b', foto: 'elaine_escritorio_escuro.png', k: 'UM CASO REAL',
    h1: 'Um apartamento quitado. <b>Metade ficou no inventário.</b>',
    sub: 'Imposto, cartório, certidões, demora. E um dinheiro que a família não tinha. Eu conto tudo na terça.' },
  { id: 'sem_atm_27_v6_c', foto: 'elaine_estudio_sorriso_3.png', k: 'PERGUNTA SÉRIA',
    h1: 'Quanto da sua família vai ficar <b>no inventário?</b>',
    sub: 'O Rafael só descobriu depois. Na terça, eu mostro o que fazer ainda em vida, sem juridiquês.' },
];

const fontes = `<link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@500;700;800&family=Space+Grotesk:wght@600;700&display=swap" rel="stylesheet">`;
const html = p => `<!doctype html><html><head><meta charset="utf-8">${fontes}<style>
*{box-sizing:border-box;margin:0;padding:0}:root{--l:#F57C00;--l2:#FF9A2E}
html,body{width:1080px;height:1350px;overflow:hidden;font-family:'DM Sans',sans-serif;color:#fff;
  background:radial-gradient(900px 700px at 85% 30%,#2a2a2a 0%,#0b0b0b 55%,#000 100%)}
.anel{position:absolute;left:520px;top:120px;width:640px;height:640px;border:5px solid var(--l);border-radius:50%;
  box-shadow:0 0 30px rgba(245,124,0,.35)}
.luz{position:absolute;left:560px;top:150px;width:580px;height:580px;border-radius:50%;
  background:radial-gradient(circle,rgba(255,255,255,.22) 0%,rgba(255,255,255,0) 70%)}
.foto{position:absolute;left:560px;top:110px;height:820px;filter:drop-shadow(0 24px 40px rgba(0,0,0,.6));
  -webkit-mask-image:linear-gradient(180deg,#000 0,#000 72%,transparent 96%);mask-image:linear-gradient(180deg,#000 0,#000 72%,transparent 96%)}
.k{position:absolute;left:64px;top:70px;font-weight:800;letter-spacing:4px;font-size:22px;color:var(--l2)}
.h1{position:absolute;left:64px;top:118px;width:520px;font-family:'Space Grotesk',sans-serif;font-weight:700;
  font-size:68px;line-height:1.03;letter-spacing:-2px;text-shadow:0 2px 18px rgba(0,0,0,.8)}
.h1 b{color:var(--l2)}
.sub{position:absolute;left:64px;top:520px;width:500px;font-size:30px;line-height:1.3;color:#e9e9e9;
  text-shadow:0 2px 12px rgba(0,0,0,.9)}
.data{position:absolute;left:40px;right:40px;top:790px;border-radius:28px;padding:30px 40px 34px;
  background:linear-gradient(180deg,rgba(255,255,255,.08),rgba(255,255,255,.03));border:2px solid rgba(245,124,0,.6);
  backdrop-filter:blur(2px)}
.data .t{font-weight:800;letter-spacing:6px;font-size:24px;color:var(--l2)}
.data .d{font-family:'Space Grotesk',sans-serif;font-weight:700;font-size:118px;line-height:1;letter-spacing:-3px;margin-top:8px}
.data .h{font-weight:800;font-size:52px;margin-top:10px;color:#fff}.data .h small{font-size:30px;font-weight:700;color:#e9e9e9}
.cta{position:absolute;left:40px;right:40px;top:1128px;text-align:center;border-radius:999px;padding:30px 20px;
  background:linear-gradient(180deg,#FF9A2E,#E86F00);font-weight:800;font-size:46px;letter-spacing:.5px;
  box-shadow:0 14px 40px rgba(245,124,0,.5),inset 0 1px 0 rgba(255,255,255,.4)}
.toque{position:absolute;left:0;right:0;top:1262px;text-align:center;font-size:24px;color:rgba(255,255,255,.75)}
.ass{position:absolute;right:64px;top:70px;font-size:20px;letter-spacing:3px;color:rgba(255,255,255,.55);font-weight:700}
</style></head><body>
<div class="luz"></div><div class="anel"></div><img class="foto" src="${p.foto}">
<div class="k">${p.k}</div>
<div class="h1">${p.h1}</div>
<div class="sub">${p.sub}</div>
<div class="data"><div class="t">REUNIÃO AO VIVO E GRATUITA</div>
<div class="d">TERÇA, 27/10</div><div class="h">às 19h30 <small>(Brasília) · pelo Zoom</small></div></div>
<div class="cta">SE INSCREVA PARA PARTICIPAR</div>
<div class="toque">Toque em <b>Ver detalhes</b> aqui embaixo ↓</div>
</body></html>`;

fs.mkdirSync(saida, { recursive: true });
for (const f of fs.readdirSync(recortes)) fs.copyFileSync(path.join(recortes, f), path.join(saida, f));
for (const p of pecas.filter(p => !filtro || p.id === filtro)) {
  const f = path.join(saida, p.id + '.html');
  fs.writeFileSync(f, html(p));
  const out2x = path.join(saida, p.id + '@2x.png'), out = path.join(saida, p.id + '.jpg');
  execFileSync(chrome, ['--headless=new', '--disable-gpu', '--hide-scrollbars', '--window-size=1080,1350',
    '--force-device-scale-factor=2', '--virtual-time-budget=12000', '--screenshot=' + out2x, 'file://' + f], { stdio: 'ignore' });
  execFileSync('sips', ['-s', 'format', 'jpeg', '-s', 'formatOptions', '88', '-z', '1350', '1080', out2x, '--out', out], { stdio: 'ignore' });
  console.log(path.basename(out));
}
