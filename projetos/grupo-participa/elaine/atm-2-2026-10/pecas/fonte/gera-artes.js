// Artes da mensageria do ATM 2 da Dra. Elaine (Reunião com os Guardiões do Legado, ter 27/10/2026, 19h30).
// Padrão do ATM: 4:5 (1080x1350), CTA grande no meio, copy embaixo, sem fundo branco.
// Com foto: a Dra. Elaine ocupa a metade de cima, atrás do título. Sem foto: só tipografia (até chegar o banco de fotos).
// Regras da base (README §3): sem holding, blindagem, aula, replay, travessão; sempre dia, hora e onde.
// Uso: node gera-artes.js <pasta-de-saida> [pasta-de-fotos] [id]
const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const [saida, fotos, filtro] = process.argv.slice(2);
const chrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';

const pecas = [
  // Cabeçalho do template de inscrição (Unnichat): o botão "Confirmar participação" vem logo abaixo da imagem
  { id: 'sem_atm_27_insc', foto: 'elaine_insc.jpg', tag: 'INSCRIÇÃO REGISTRADA',
    h1: 'Terça, 27/10,', em: 'às 19h30.', cta: 'CONFIRME SUA PARTICIPAÇÃO',
    apoio: 'O link de acesso à reunião é enviado <b>somente no grupo oficial do WhatsApp</b>.' },
  // Mensagem 2 do fluxo e topo do e-mail de onboarding: leva para o grupo
  { id: 'sem_atm_27_grupo', foto: 'elaine_grupo.jpg', tag: 'ÚLTIMO PASSO',
    h1: 'O link da reunião', em: 'sai só no grupo.', cta: 'ENTRAR NO GRUPO',
    apoio: 'Quem não está no grupo <b>não recebe o link</b> do Zoom. Leva menos de 30 segundos.' },
];

const fontes = `<link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;700&family=IBM+Plex+Serif:wght@600;700&display=swap" rel="stylesheet">`;
const html = (p, temFoto) => `<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">${fontes}<style>
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1080px;height:1350px;overflow:hidden;background:#15171B;font-family:'DM Sans',sans-serif;color:#F5F3EF}
.foto{position:absolute;left:0;top:0;width:1080px;height:760px;background:url('${p.foto}') 50% 18%/cover no-repeat}
.fade{position:absolute;left:0;top:0;width:1080px;height:760px;background:linear-gradient(0deg,#15171B 0%,rgba(21,23,27,.55) 45%,rgba(21,23,27,.15) 100%)}
.selo{position:absolute;left:50%;top:150px;transform:translateX(-50%);width:300px;height:300px;border-radius:50%;
  border:2px solid rgba(255,116,0,.45);display:flex;align-items:center;justify-content:center;
  background:radial-gradient(circle,rgba(255,116,0,.16) 0%,rgba(255,116,0,0) 70%)}
.selo span{font-family:'IBM Plex Serif',serif;font-weight:700;font-size:150px;color:#FF7400;line-height:1}
.top{position:absolute;left:0;top:0;width:100%;height:12px;background:#FF7400}
.head{position:absolute;left:72px;right:72px;top:54px;display:flex;justify-content:space-between;align-items:flex-start}
.quem{font-weight:700;font-size:28px;line-height:1.2;text-shadow:0 2px 12px rgba(0,0,0,.6)}
.quem span{display:block;font-weight:500;font-size:17px;letter-spacing:3px;color:#C9CCD2;margin-top:6px}
.tag{font-weight:700;font-size:19px;letter-spacing:3px;color:#15171B;background:#FF7400;padding:8px 14px;border-radius:4px}
.bloco{position:absolute;left:72px;right:72px;top:${temFoto ? 560 : 500}px;text-align:center}
.label{font-weight:700;font-size:20px;letter-spacing:4px;color:#C9CCD2}
h1{margin-top:18px;font-family:'IBM Plex Serif',serif;font-weight:700;font-size:${p.h1.length > 14 ? 74 : 88}px;line-height:1.06;letter-spacing:-1px;text-shadow:0 2px 18px rgba(0,0,0,.5)}
h1 em{display:block;font-style:normal;color:#FF7400}
.cta{margin:44px auto 0;width:860px;padding:34px 0;border-radius:18px;background:#FF7400;color:#15171B;
  font-weight:700;font-size:${p.cta.length > 18 ? 44 : 56}px;letter-spacing:2px;box-shadow:0 14px 40px rgba(255,116,0,.35)}
.cta small{display:block;font-size:22px;letter-spacing:3px;font-weight:500;margin-top:6px;opacity:.8}
.apoio{margin-top:40px;font-size:33px;line-height:1.4;color:#E6E3DE}
.apoio b{color:#fff}
.quando{position:absolute;left:72px;right:72px;bottom:64px;display:flex;border:2px solid #353942;border-radius:14px;overflow:hidden;background:rgba(21,23,27,.9)}
.quando div{flex:1;padding:18px 22px;border-right:2px solid #353942;text-align:center}.quando div:last-child{border-right:0}
.quando b{display:block;font-size:16px;letter-spacing:3px;color:#9EA3AC;font-weight:700}
.quando span{display:block;margin-top:4px;font-family:'IBM Plex Serif',serif;font-size:29px;font-weight:700;white-space:nowrap}
</style></head><body>
${temFoto ? '<div class="foto"></div><div class="fade"></div>' : '<div class="selo"><span>G</span></div>'}
<div class="top"></div>
<div class="head"><div class="quem">Dra. Elaine Montenegro<span>GUARDIÕES DO LEGADO</span></div><div class="tag">${p.tag}</div></div>
<div class="bloco"><div class="label">REUNIÃO COM OS GUARDIÕES DO LEGADO</div>
<h1>${p.h1}<em>${p.em}</em></h1>
<div class="cta">${p.cta}<small>NA MENSAGEM ABAIXO</small></div>
<div class="apoio">${p.apoio}</div></div>
<div class="quando"><div style="flex:1.3"><b>DIA</b><span>Terça, 27/10</span></div><div><b>HORÁRIO</b><span>19h30</span></div><div><b>FUSO</b><span>Brasília</span></div><div><b>ONDE</b><span>Zoom</span></div></div>
</body></html>`;

fs.mkdirSync(saida, { recursive: true });
for (const p of pecas.filter(p => !filtro || p.id === filtro)) {
  const temFoto = fotos && fs.existsSync(path.join(fotos, p.foto));
  if (temFoto) fs.copyFileSync(path.join(fotos, p.foto), path.join(saida, p.foto));
  const f = path.join(saida, p.id + '.html');
  fs.writeFileSync(f, html(p, temFoto));
  const out = path.join(saida, p.id + '.png');
  execFileSync(chrome, ['--headless=new', '--disable-gpu', '--hide-scrollbars', '--window-size=1080,1350',
    '--virtual-time-budget=10000', '--screenshot=' + out, 'file://' + f], { stdio: 'ignore' });
  console.log(path.basename(out), temFoto ? 'com foto' : 'sem foto', fs.statSync(out).size);
}
