// Artes da mensageria do ATM 2 da Dra. Elaine (Reunião com os Guardiões do Legado, ter 27/10/2026, 19h30).
// Molde: as artes "rosto" do ATM Marcio (foto à direita, mensagem à esquerda, fundo escuro com laranja),
// no tom dela: mais acolhedor, grafite quente do estúdio, laranja da página Guardiões do Legado.
// A base é antiga: toda arte leva uma mini biografia para a pessoa lembrar quem é a Dra. Elaine.
// Bio só com o que está validado (README §3): ~20 anos, OAB Barra, sócia, apresentadora do Seminário.
// Regras da base: sem holding, blindagem, aula, replay, travessão; sempre dia, hora e onde.
// Uso: node gera-artes.js <pasta-de-saida> [id]   (fotos em ../../../referencias/fotos)
const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const [saida, filtro] = process.argv.slice(2);
const fotos = path.resolve(__dirname, '../../../referencias/fotos');
const chrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';

const BIO = 'Advogada há quase 20 anos, especialista em estruturação patrimonial da família. ' +
  'Vice-presidente da Comissão de Estruturação de Ativos e Negócios da OAB Barra e apresentadora do ' +
  '<b>Seminário de Estruturação Patrimonial da Família</b>.';

const pecas = [
  // Cabeçalho do template de inscrição (Unnichat): os botões "Confirmar participação" e "Sair" vêm abaixo da imagem
  { id: 'sem_atm_27_insc', w: 1080, h: 1350, foto: 'elaine_estudio_sorriso_1.jpg', pos: '50% 8%', tag: 'INSCRIÇÃO REGISTRADA',
    h1: 'Terça, 27/10,', em: 'às 19h30.', size: 80, apoio: 'O link de acesso à reunião sai <b>somente no grupo oficial</b> do WhatsApp.',
    cta: 'CONFIRME SUA PARTICIPAÇÃO', ctaSub: 'Toque em "Confirmar participação", na mensagem abaixo' },
  // Mensagem 2 do fluxo: leva para o grupo
  { id: 'sem_atm_27_grupo', w: 1080, h: 1350, foto: 'elaine_estudio_sorriso_3.jpg', pos: '50% 8%', tag: 'ÚLTIMO PASSO',
    h1: 'O link sai', em: 'só no grupo.', apoio: 'Quem não está no grupo <b>não recebe o link</b> da reunião. Leva menos de 30 segundos.',
    cta: 'ENTRAR NO GRUPO', ctaSub: 'Toque em "Entrar no grupo", na mensagem abaixo' },
  // Topo do e-mail de onboarding (paisagem, clicável)
  { id: 'sem_atm_27_email_topo', w: 1200, h: 760, tipo: 'email', foto: 'elaine_escritorio_escuro.jpg', pos: '50% 22%', tag: 'INSCRIÇÃO CONFIRMADA',
    h1: 'Falta só', em: '1 passo.', apoio: 'O link da reunião de terça, 27/10, às 19h30, sai <b>só no grupo</b> do WhatsApp.',
    cta: 'ENTRAR NO GRUPO →' },
];

const fontes = `<link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;700&family=IBM+Plex+Serif:ital,wght@0,600;0,700;1,600&display=swap" rel="stylesheet">`;
const cores = `--fundo:#221F22;--fundo2:#2E2A2D;--laranja:#F07A1A;--creme:#F6EFE6;--cinza:#B9B1A8`;

const vertical = p => `<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">${fontes}<style>
*{box-sizing:border-box;margin:0;padding:0}:root{${cores}}
html,body{width:${p.w}px;height:${p.h}px;overflow:hidden;background:var(--fundo);font-family:'DM Sans',sans-serif;color:var(--creme)}
.foto{position:absolute;right:-40px;top:0;width:640px;height:980px;background:url('${p.foto}') ${p.pos}/cover no-repeat}
.fade{position:absolute;right:-40px;top:0;width:640px;height:980px;background:linear-gradient(90deg,var(--fundo) 0%,rgba(34,31,34,.6) 24%,rgba(34,31,34,0) 52%),linear-gradient(0deg,var(--fundo) 0%,rgba(34,31,34,0) 34%)}
.top{position:absolute;left:0;top:0;width:100%;height:12px;background:var(--laranja)}
.head{position:absolute;left:72px;right:72px;top:54px;display:flex;justify-content:space-between;align-items:flex-start}
.quem{font-weight:700;font-size:28px;line-height:1.2;text-shadow:0 2px 12px rgba(0,0,0,.6)}
.quem span{display:block;font-weight:500;font-size:16px;letter-spacing:3px;color:var(--cinza);margin-top:6px}
.tag{font-weight:700;font-size:18px;letter-spacing:3px;color:var(--fundo);background:var(--laranja);padding:8px 14px;border-radius:4px}
.bloco{position:absolute;left:72px;top:250px;width:520px}
.label{font-weight:700;font-size:18px;letter-spacing:3px;color:var(--laranja);line-height:1.5}
h1{margin-top:16px;font-family:'IBM Plex Serif',serif;font-weight:700;font-size:${p.size || 96}px;white-space:nowrap;line-height:1.02;letter-spacing:-1px;text-shadow:0 2px 18px rgba(0,0,0,.5)}
h1 em{display:block;font-style:italic;color:var(--laranja)}
.apoio{margin-top:28px;font-size:31px;line-height:1.38;color:#E9E1D6;text-shadow:0 2px 12px rgba(0,0,0,.6)}.apoio b{color:#fff}
.cta{position:absolute;left:72px;right:72px;top:770px;padding:28px 0 24px;border-radius:18px;background:var(--laranja);color:var(--fundo);text-align:center;box-shadow:0 16px 44px rgba(240,122,26,.35)}
.cta b{display:block;font-size:${p.cta.length > 18 ? 46 : 58}px;letter-spacing:2px}
.cta small{display:block;margin-top:6px;font-size:22px;font-weight:500}
.bio{position:absolute;left:72px;right:72px;top:960px;display:flex;gap:26px;align-items:center;padding:24px 28px;border-radius:16px;background:var(--fundo2);border:1px solid #423C3F}
.bio .av{flex:0 0 120px;height:120px;border-radius:50%;background:url('elaine_estudio_sorriso_2.jpg') 50% 12%/cover;border:3px solid var(--laranja)}
.bio .t{font-size:23px;line-height:1.42;color:#E2DAD0}.bio .t i{display:block;font-style:normal;font-weight:700;font-size:16px;letter-spacing:3px;color:var(--laranja);margin-bottom:6px}
.bio .t b{color:#fff;font-weight:700}
.quando{position:absolute;left:72px;right:72px;bottom:56px;display:flex;border:2px solid #423C3F;border-radius:14px;overflow:hidden}
.quando div{flex:1;padding:14px 18px;border-right:2px solid #423C3F;text-align:center}.quando div:last-child{border-right:0}
.quando b{display:block;font-size:15px;letter-spacing:3px;color:var(--cinza);font-weight:700}
.quando span{display:block;margin-top:2px;font-family:'IBM Plex Serif',serif;font-size:28px;font-weight:700;white-space:nowrap}
</style></head><body>
<div class="foto"></div><div class="fade"></div><div class="top"></div>
<div class="head"><div class="quem">Dra. Elaine Montenegro<span>GUARDIÕES DO LEGADO</span></div><div class="tag">${p.tag}</div></div>
<div class="bloco"><div class="label">REUNIÃO COM OS<br>GUARDIÕES DO LEGADO</div><h1>${p.h1}<em>${p.em}</em></h1><div class="apoio">${p.apoio}</div></div>
<div class="cta"><b>${p.cta}</b><small>${p.ctaSub}</small></div>
<div class="bio"><div class="av"></div><div class="t"><i>QUEM É A DRA. ELAINE</i>${BIO}</div></div>
<div class="quando"><div style="flex:1.4"><b>DIA</b><span>Terça, 27/10</span></div><div><b>HORÁRIO</b><span>19h30</span></div><div><b>FUSO</b><span>Brasília</span></div><div><b>ONDE</b><span>Zoom</span></div></div>
</body></html>`;

const email = p => `<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">${fontes}<style>
*{box-sizing:border-box;margin:0;padding:0}:root{${cores}}
html,body{width:${p.w}px;height:${p.h}px;overflow:hidden;background:var(--fundo);font-family:'DM Sans',sans-serif;color:var(--creme)}
.foto{position:absolute;right:0;top:0;width:640px;height:${p.h}px;background:url('${p.foto}') ${p.pos}/cover no-repeat}
.fade{position:absolute;right:0;top:0;width:640px;height:${p.h}px;background:linear-gradient(90deg,var(--fundo) 0%,rgba(34,31,34,.55) 28%,rgba(34,31,34,0) 60%)}
.top{position:absolute;left:0;top:0;width:100%;height:12px;background:var(--laranja)}
.bloco{position:absolute;left:72px;top:70px;width:600px}
.tag{display:inline-block;font-weight:700;font-size:18px;letter-spacing:3px;color:var(--fundo);background:var(--laranja);padding:8px 14px;border-radius:4px}
.quem{margin-top:26px;font-weight:700;font-size:24px;letter-spacing:1px;color:var(--cinza)}
h1{margin-top:10px;font-family:'IBM Plex Serif',serif;font-weight:700;font-size:104px;line-height:1;letter-spacing:-1px}
h1 em{display:block;font-style:italic;color:var(--laranja)}
.apoio{margin-top:24px;font-size:28px;line-height:1.4;color:#E9E1D6}.apoio b{color:#fff}
.cta{position:absolute;left:72px;bottom:64px;padding:26px 48px;border-radius:16px;background:var(--laranja);color:var(--fundo);font-weight:700;font-size:40px;letter-spacing:2px;box-shadow:0 16px 44px rgba(240,122,26,.4)}
</style></head><body>
<div class="foto"></div><div class="fade"></div><div class="top"></div>
<div class="bloco"><div class="tag">${p.tag}</div><div class="quem">DRA. ELAINE MONTENEGRO</div><h1>${p.h1}<em>${p.em}</em></h1><div class="apoio">${p.apoio}</div></div>
<div class="cta">${p.cta}</div>
</body></html>`;

fs.mkdirSync(saida, { recursive: true });
for (const f of fs.readdirSync(fotos)) fs.copyFileSync(path.join(fotos, f), path.join(saida, f));
for (const p of pecas.filter(p => !filtro || p.id === filtro)) {
  const f = path.join(saida, p.id + '.html');
  fs.writeFileSync(f, p.tipo === 'email' ? email(p) : vertical(p));
  const out = path.join(saida, p.id + '.png');
  execFileSync(chrome, ['--headless=new', '--disable-gpu', '--hide-scrollbars', `--window-size=${p.w},${p.h}`,
    '--virtual-time-budget=10000', '--screenshot=' + out, 'file://' + f], { stdio: 'ignore' });
  console.log(path.basename(out), fs.statSync(out).size);
}
