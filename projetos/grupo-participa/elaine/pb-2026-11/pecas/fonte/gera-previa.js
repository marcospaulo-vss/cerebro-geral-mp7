// Prévia de cada peça da régua do PB, como o lead vê: balão de template do WhatsApp (API), mensagem no grupo
// (Sendflow) e e-mail aberto (AC), com a arte. Vai no documento de revisão de cada copy.
// Uso: node gera-previa.js <previas.json> <pasta-de-saida>
// previas.json: [{id, tipo: api|grupo|descricao|email, img, texto, rodape, botoes: [{t, tipo: url|reply}], hora, assunto, pre, grupo}]
// Sai <id>@2x.png com fundo de corte (#010203) embaixo; o recorte final é feito pelo corta-previa.py.
const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const [arq, saida] = process.argv.slice(2);
const chrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const previas = JSON.parse(fs.readFileSync(arq, 'utf8'));
fs.mkdirSync(saida, { recursive: true });

const esc = (s) => String(s || '').replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
// formatação do WhatsApp: *negrito*, _itálico_; quebra de linha vira <br>
const wpp = (s) => esc(s).replace(/\*([^*\n]+)\*/g, '<b>$1</b>').replace(/(^|\s)_([^_\n]+)_/g, '$1<i>$2</i>').replace(/\n/g, '<br>');
const md = (s) => esc(s).replace(/\*\*([^*]+)\*\*/g, '<b>$1</b>').replace(/\n/g, '<br>');
const icone = { url: '↗', reply: '↩' };
const src = (img) => img && (img.startsWith('http') ? img : 'file://' + path.resolve(img));

const base = `*{box-sizing:border-box;margin:0;padding:0}html,body{background:#010203;font-family:-apple-system,'Helvetica Neue',Helvetica,Arial,sans-serif}`;
const tela = (titulo, sub, corpo) => `<div class="tela"><div class="barra"><div class="av">${(titulo.match(/[A-Za-zÀ-ú]/) || ["P"])[0]}</div><div><div class="nome">${esc(titulo)}</div><div class="sub">${esc(sub)}</div></div></div>
<div class="chat">${corpo}</div></div>`;
const cssWpp = `${base}
.tela{width:430px;background:#efeae2}
.barra{display:flex;align-items:center;gap:10px;background:#075e54;color:#fff;padding:12px 14px}
.av{width:38px;height:38px;border-radius:50%;background:#EF7D00;display:flex;align-items:center;justify-content:center;font-weight:700}
.nome{font-weight:600;font-size:16px}.sub{font-size:12px;opacity:.85}
.chat{padding:14px 12px 18px;background:#efeae2 radial-gradient(#e2dccf 1px,transparent 1px) 0 0/18px 18px}
.dia{margin:0 auto 10px;width:max-content;background:#e1f2fb;color:#54656f;font-size:12px;padding:4px 10px;border-radius:8px}
.msg{background:#fff;border-radius:0 10px 10px 10px;max-width:360px;padding:4px;box-shadow:0 1px .5px rgba(0,0,0,.13)}
.msg img{width:100%;display:block;border-radius:7px}
.txt{padding:7px 7px 2px;font-size:14.5px;line-height:1.38;color:#111b21}
.rod{padding:2px 7px;font-size:12.5px;color:#8696a0}
.hora{text-align:right;font-size:11px;color:#8696a0;padding:0 7px 3px}
.bt{max-width:360px;margin-top:2px;background:#fff;border-radius:8px;text-align:center;color:#027eb5;font-size:14.5px;padding:10px;box-shadow:0 1px .5px rgba(0,0,0,.13)}
.quem{font-size:13px;font-weight:600;color:#c2410c;padding:3px 7px 2px}
.desc{background:#fff;padding:16px;border-radius:10px;font-size:14px;line-height:1.45;color:#111b21}
.desc h4{font-size:12px;color:#008069;margin-bottom:8px;font-weight:600}`;

function api(p) {
  return tela(p.remetente || 'Dra. Elaine Montenegro', 'Conta comercial', `<div class="dia">HOJE</div>
<div class="msg">${p.img ? `<img src="${src(p.img)}">` : ''}<div class="txt">${wpp(p.texto)}</div>
${p.rodape ? `<div class="rod">${esc(p.rodape)}</div>` : ''}<div class="hora">${p.hora}</div></div>
${(p.botoes || []).map((b) => `<div class="bt">${icone[b.tipo] || ''} ${esc(b.t)}</div>`).join('')}`);
}
function grupo(p) {
  return tela(p.grupo || 'Patrimônio Brasil | MQL', p.remetente ? `${p.remetente} e participantes` : 'Elaine, Equipe PB e outras 248 pessoas', `<div class="dia">HOJE</div>
<div class="msg"><div class="quem">~ ${esc(p.remetente || 'Dra. Elaine Montenegro')}</div>${p.img ? `<img src="${src(p.img)}">` : ''}<div class="txt">${wpp(p.texto)}</div><div class="hora">${p.hora}</div></div>`);
}
function descricao(p) {
  return tela(p.grupo || 'PB · AULA HOJE 19H30', 'Dados do grupo', `<div class="desc"><h4>Nome do grupo</h4><div style="margin-bottom:14px"><b>${esc(p.grupo)}</b></div><h4>Descrição</h4>${wpp(p.texto)}</div>`);
}
function email(p) {
  const F = "font-family:Arial,Helvetica,sans-serif;";
  const blocos = p.texto.split(/\n\s*\n/).filter((b) => !/^\[versão/.test(b.trim())).map((b) => {
    const bt = b.trim().match(/^\*\*\[(.+?)\]\*\*/);
    if (bt) return `<div style="margin:8px 0 24px;background:#EF7D00;border-radius:12px;text-align:center;padding:18px;color:#fff;font-weight:700;font-size:18px;letter-spacing:1px;${F}">${esc(bt[1]).toUpperCase()} &rarr;</div>`;
    return `<p style="margin:0 0 16px;color:#2B2629;font-size:16px;line-height:1.65;${F}">${md(b.trim())}</p>`;
  }).join('');
  return `<div style="width:640px;background:#fff">
<div style="padding:16px 20px;border-bottom:1px solid #e5e5e5;${F}"><div style="font-size:19px;font-weight:700;color:#202124;margin-bottom:10px">${esc(p.assunto)}</div>
<div style="display:flex;gap:10px;align-items:center"><div style="width:36px;height:36px;border-radius:50%;background:#EF7D00;color:#fff;display:flex;align-items:center;justify-content:center;font-weight:700">E</div>
<div><div style="font-size:14px;color:#202124"><b>Elaine Montenegro</b> &lt;apoio@advmais.com&gt;</div><div style="font-size:12px;color:#5f6368">para mim · ${p.hora}</div></div></div>
<div style="margin-top:10px;font-size:12.5px;color:#5f6368">Pré-cabeçalho: ${esc(p.pre)}</div></div>
<div style="background:#EFE8DF;padding:20px"><div style="background:#FFFDFA;border-radius:14px;overflow:hidden">
<div style="background:#121110;padding:16px 30px"><div style="color:#fff;font-size:20px;font-family:Georgia,serif">Patrimônio <i>Brasil</i><span style="color:#EF7D00">.</span></div>
<div style="color:#EF7D00;font-size:10px;font-weight:700;letter-spacing:3px;${F}">SEMINÁRIO PATRIMÔNIO BRASIL</div></div>
${p.img ? `<img src="${src(p.img)}" style="display:block;width:100%">` : ''}
<div style="padding:26px 30px 10px">${blocos}</div>
<div style="padding:12px 30px 20px;border-top:1px solid #EFE8DF;color:#8C8279;font-size:11px;text-align:center;${F}">Você recebe este e-mail porque se inscreveu no Seminário Patrimônio Brasil. Não quero mais receber.</div>
</div></div></div>`;
}

// e-mail final pronto (HTML do ActiveCampaign), dentro do quadro de quem abre a caixa de entrada
function emailhtml(p) {
  const F = "font-family:Arial,Helvetica,sans-serif;";
  return `<div style="width:640px;background:#fff"><div style="padding:16px 20px;border-bottom:1px solid #e5e5e5;${F}"><div style="font-size:19px;font-weight:700;color:#202124;margin-bottom:10px">${esc(p.assunto)}</div>
<div style="display:flex;gap:10px;align-items:center"><div style="width:36px;height:36px;border-radius:50%;background:#EF7D00;color:#fff;display:flex;align-items:center;justify-content:center;font-weight:700">P</div>
<div><div style="font-size:14px;color:#202124"><b>${esc(p.remetente)}</b> &lt;apoio@advmais.com&gt;</div><div style="font-size:12px;color:#5f6368">para mim${p.hora ? ' · ' + p.hora : ''}</div></div></div>
<div style="margin-top:10px;font-size:12.5px;color:#5f6368">Pré-cabeçalho: ${esc(p.pre)}</div></div>
<div style="background:#EFE8DF;padding:20px;display:flex;justify-content:center">${p.corpo}</div></div>`;
}
// quadro no lugar da arte que ainda não existe
function quadro(p) {
  return `<div style="width:430px;height:538px;background:#121110;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:14px;text-align:center;padding:30px;border:3px dashed #EF7D00;font-family:Arial,Helvetica,sans-serif">
<div style="color:#EF7D00;font-size:34px;font-weight:800;letter-spacing:2px">${esc(p.titulo)}</div><div style="color:#fff;font-size:18px;word-break:break-all">${esc(p.rotulo)}</div></div>`;
}
for (const p of previas) {
  const corpo = { api, grupo, descricao, email, emailhtml, quadro }[p.tipo](p);
  const largura = /^email/.test(p.tipo) ? 640 : 430;
  const f = path.join(saida, p.id + '.html');
  fs.writeFileSync(f, `<!doctype html><html><head><meta charset="utf-8"><style>${cssWpp}</style></head><body>${corpo}</body></html>`);
  execFileSync(chrome, ['--headless=new', '--disable-gpu', '--hide-scrollbars', `--window-size=${largura},${p.tipo === 'emailhtml' ? 3600 : 2600}`, '--force-device-scale-factor=2',
    '--virtual-time-budget=8000', '--screenshot=' + path.join(saida, p.id + '@2x.png'), 'file://' + f], { stdio: 'ignore' });
  console.log(p.id);
}
