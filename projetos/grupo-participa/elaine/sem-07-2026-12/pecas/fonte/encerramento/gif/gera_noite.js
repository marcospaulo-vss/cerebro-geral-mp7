// tipo: script · atualizado: 2026-12-15
// GIFs da noite do último encontro (15/12, 19h30 YouTube): uma peça a cada 10 min (pedido do Marcos 15/12 16h3x).
// Mesma marca do gera.js (fonte, rodapé, foto), seis layouts com texto por peça, nenhum GIF repetido.
// Uso: node gera_noite.js <saida> [ids...]  →  sem_07_enc_<id>.mp4 (1080x1350, 12 qps, 4 s) e .jpg
const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const [saida, ...so] = process.argv.slice(2); const H = __dirname;
const src = fs.readFileSync(path.join(H, 'gera.js'), 'utf8');
const { base, rod, FOT, MAR, chrome, FPS, SEG } = Function('require', '__dirname', 'process',
  'const path=require("path"),fs=require("fs");const H=__dirname;' + src.slice(src.indexOf('const R = path'), src.indexOf('const P = {')) + ';return {base,rod,FOT,MAR,chrome,FPS,SEG}')(require, H, process);
const path_ = path;
const CL = '#f3efe8', VD = '#12372a', AZ = '#141c26';
// layouts
const numero = (fundo, cor, cima, num, baixo, frase, tam = 330) => `<style>body{background:${fundo};color:${cor}}.c{position:absolute;left:60px;right:60px;top:150px;text-align:center;font-size:50px;font-weight:700;letter-spacing:.06em}
.n{position:absolute;left:0;right:0;top:${300 + (330 - tam) / 2}px;text-align:center;white-space:nowrap;font-size:${tam}px;font-weight:900;line-height:1;animation:pop .7s .5s both}.b{position:absolute;left:60px;right:60px;top:660px;text-align:center;font-size:52px;font-weight:700;line-height:1.15}
.h{position:absolute;left:60px;right:60px;top:900px;text-align:center;font-size:84px;font-weight:900;line-height:1}</style>
<div class="c an">${cima}</div><div class="n o">${num}</div><div class="b an" style="animation-delay:1.3s">${baixo}</div><div class="h an" style="animation-delay:2s">${frase}</div>${rod(cor)}`;
const relogio = (min, frase, sub) => `<style>body{background:${AZ}}.r{position:absolute;left:290px;top:120px;width:500px;height:500px;border-radius:50%;border:26px solid #253246}
.r svg{position:absolute;left:-26px;top:-26px;transform:rotate(-90deg)}.r circle{fill:none;stroke:#ee7d31;stroke-width:26;stroke-dasharray:1570;stroke-dashoffset:1570;animation:arco 2s .3s ease-out forwards}
@keyframes arco{to{stroke-dashoffset:${Math.round(1570 * (1 - min / 60))}}}.m{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;font-size:190px;font-weight:900;line-height:.9}.m small{font-size:44px;letter-spacing:.2em;font-weight:700}
.h{position:absolute;left:60px;right:60px;top:720px;text-align:center;font-size:96px;font-weight:900;line-height:1}.s{position:absolute;left:60px;right:60px;top:1010px;text-align:center;font-size:46px;font-weight:700}</style>
<div class="r"><svg width="500" height="500"><circle cx="250" cy="250" r="237"/></svg><div class="m an">${min}<small>MINUTOS</small></div></div>
<div class="h an" style="animation-delay:1.4s">${frase}</div><div class="s an" style="animation-delay:2.1s">${sub}</div>${rod()}`;
const conversa = (fundo, msgs, frase) => `<style>body{background:${fundo}}.b{position:absolute;left:60px;max-width:820px;background:#fff;color:#111b21;font-size:42px;font-weight:500;padding:24px 32px;border-radius:26px 26px 26px 6px;opacity:0;animation:pop .45s forwards;line-height:1.2}
.b.r{left:auto;right:60px;background:#d9fdd3;border-radius:26px 26px 6px 26px}.b small{display:block;color:#ee7d31;font-weight:700;font-size:30px;margin-bottom:4px}
.h{position:absolute;left:60px;right:60px;top:960px;font-size:88px;font-weight:900;line-height:1}</style>
${msgs.map(([q, t, r], i) => `<div class="b${r ? ' r' : ''}" style="top:${130 + i * 205}px;animation-delay:${0.3 + i * 0.6}s">${q ? `<small>${q}</small>` : ''}${t}</div>`).join('')}
<div class="h an" style="animation-delay:${0.6 + msgs.length * 0.6}s">${frase}</div>${rod()}`;
const foto = (f, pos, frase, sub) => `<style>.ft{position:absolute;inset:0;background:url(${f}) ${pos}/cover}.sh{position:absolute;inset:0;background:linear-gradient(180deg,rgba(20,28,38,0) 30%,rgba(20,28,38,.97) 66%)}
.h{position:absolute;left:60px;right:60px;top:880px;font-size:92px;font-weight:900;line-height:1}.s{position:absolute;left:60px;right:60px;top:1120px;font-size:44px;font-weight:700;line-height:1.15}</style>
<div class="ft"></div><div class="sh"></div><div class="h an" style="animation-delay:.6s">${frase}</div><div class="s an" style="animation-delay:1.4s">${sub}</div>${rod()}`;
const aovivo = (fundo, frase, sub, n) => `<style>body{background:${fundo}}.pl{position:absolute;left:90px;top:120px;width:900px;height:506px;border-radius:26px;background:url(f1.jpg) center 20%/cover;box-shadow:0 30px 70px rgba(0,0,0,.4)}
.tg{position:absolute;left:24px;top:24px;display:flex;align-items:center;gap:12px;background:#e62117;color:#fff;font-weight:900;font-size:30px;letter-spacing:.1em;padding:8px 20px;border-radius:10px}.tg i{width:16px;height:16px;border-radius:50%;background:#fff;animation:pulsa 1s infinite}
.vw{position:absolute;right:24px;top:24px;background:rgba(0,0,0,.6);color:#fff;font-size:30px;font-weight:700;padding:8px 18px;border-radius:10px}.br{position:absolute;left:0;bottom:0;height:10px;background:#e62117;animation:cresce 4s linear forwards}@keyframes cresce{from{width:${n}%}to{width:${n + 6}%}}
.h{position:absolute;left:60px;right:60px;top:720px;text-align:center;font-size:96px;font-weight:900;line-height:1}.s{position:absolute;left:60px;right:60px;top:1000px;text-align:center;font-size:46px;font-weight:700;line-height:1.15}</style>
<div class="pl an"><div class="tg"><i></i>AO VIVO</div><div class="vw">YouTube</div><div class="br"></div></div>
<div class="h an" style="animation-delay:1s">${frase}</div><div class="s an" style="animation-delay:1.8s">${sub}</div>${rod()}`;
const barra = (titulo, de, para, frase) => `<style>body{background:${CL};color:${AZ}}.t{position:absolute;left:60px;right:60px;top:120px;font-size:60px;font-weight:900;line-height:1.05}
.cx{position:absolute;left:60px;right:60px;top:380px;height:170px;border-radius:24px;background:#e4e0d8;overflow:hidden}.cx i{position:absolute;left:0;top:0;bottom:0;width:100%;background:${VD};animation:cai 1.6s .8s ease-in forwards}@keyframes cai{to{width:52%}}
.v{position:absolute;left:60px;top:590px;font-size:56px;font-weight:900}.v2{position:absolute;right:60px;top:590px;font-size:56px;font-weight:900;color:#c0392b;opacity:0;animation:in .5s 2.2s forwards}
.h{position:absolute;left:60px;right:60px;top:820px;font-size:88px;font-weight:900;line-height:1}</style>
<div class="t an">${titulo}</div><div class="cx"><i></i></div><div class="v an" style="animation-delay:.5s">${de}</div><div class="v2">${para}</div>
<div class="h an" style="animation-delay:2.6s">${frase}</div>${rod(AZ)}`;
const lista = (fundo, titulo, itens, frase) => `<style>body{background:${fundo}}.t{position:absolute;left:60px;right:60px;top:110px;font-size:66px;font-weight:900;line-height:1.05}
.it{position:absolute;left:60px;right:60px;background:#18263b;border-radius:24px;padding:26px 36px;font-size:46px;font-weight:700;opacity:0;animation:in .5s forwards;display:flex;gap:22px;align-items:center}.it b{color:#ee7d31;font-size:54px}
.h{position:absolute;left:60px;right:60px;top:1010px;font-size:80px;font-weight:900;line-height:1}</style>
<div class="t an">${titulo}</div>${itens.map((x, i) => `<div class="it" style="top:${330 + i * 160}px;animation-delay:${0.5 + i * 0.45}s"><b>${i + 1}</b>${x}</div>`).join('')}
<div class="h an" style="animation-delay:${0.8 + itens.length * 0.45}s">${frase}</div>${rod()}`;
const P = {
  sem_07_enc_n01: numero(CL, AZ, 'TUDO O QUE A SUA FAMÍLIA TEM', '× 20%', 'é o custo mínimo de um inventário hoje', 'Faça a conta <span class="se o">comigo.</span>'),
  sem_07_enc_n02: barra('O apartamento dos pais do Rafael valia 1,5 milhão.', '1,5 milhão', '− 600 mil', 'Quase <span class="se o">metade</span> ficou pelo caminho.'),
  sem_07_enc_n03: lista(AZ, 'Famílias que não deixaram o patrimônio no inventário:', ['Civita · Safra', 'Klein · Alencar', 'Ermírio de Moraes · Marinho'], 'Não é sorte. <span class="se o">É organização.</span>'),
  sem_07_enc_n04: conversa(VD, [['Eu', 'Hoje às 19h30 tem o último encontro da Dra. Elaine.', 1], ['Quem decide comigo', 'Sobre o quê?'], ['Eu', 'Sobre o que fica para os nossos filhos. Assiste comigo?', 1]], 'Quem decide <span class="se o">com você?</span>'),
  sem_07_enc_n05: numero(AZ, '#fff', 'IMPOSTO SOBRE HERANÇA', '8% → 21%', 'é a proposta em estudo na reforma', 'Quem adia, <span class="se o">paga mais.</span>', 210),
  sem_07_enc_n06: lista(VD, 'Três tipos de família:', ['A que não sabe que existe um caminho', 'A que sabe e deixa para depois', 'A que resolve'], 'Qual é <span class="se o">a sua?</span>'),
  sem_07_enc_n07: conversa(AZ, [['', 'Tenho um imóvel só. Vale a pena?'], ['', 'Somos casados e sem filhos. E aí?'], ['', 'E a empresa da família?'], ['', 'Meus sobrinhos herdam?']], 'Traga a <span class="se o">sua pergunta.</span>'),
  sem_07_enc_n08: foto('f3.jpg', 'center 15%', 'Hoje eu volto ao <span class="se o">mais importante.</span>', 'O conteúdo da terceira noite, ao vivo, às 19h30'),
  sem_07_enc_n09: numero(CL, VD, 'IMPOSTO SOBRE 6 ALUGUÉIS, POR ANO', '72 → 40 mil', 'antes e depois de organizar, com a contabilidade', 'Mais de 30 mil <span class="se o">por ano.</span>', 150),
  sem_07_enc_n10: foto('f2.jpg', 'center 12%', '"Ficar parado também <span class="se o">é uma escolha."</span>', 'Último encontro ao vivo · hoje, 19h30'),
  sem_07_enc_n11: relogio(30, 'Meia hora <span class="se o">para começar.</span>', 'Deixe a página aberta e o lembrete ativo'),
  sem_07_enc_n12: relogio(20, 'Estou me <span class="se o">preparando.</span>', 'Chame quem decide com você para sentar ao seu lado'),
  sem_07_enc_n13: aovivo(AZ, 'Já <span class="se o">começamos.</span>', 'Escreva no chat de onde você está assistindo', 8),
  sem_07_enc_n14: aovivo(VD, 'Sua pergunta <span class="se o">no chat.</span>', 'Estou respondendo ao vivo', 30),
  sem_07_enc_n15: relogio(5, 'Ainda <span class="se o">dá tempo.</span>', 'Entre agora, eu estou ao vivo'),
  sem_07_enc_n16: conversa(VD, [['chat ao vivo', 'Boa noite, Dra.! Assistindo daqui de casa'], ['chat ao vivo', 'Trouxe meu marido hoje 💛'], ['chat ao vivo', 'Minha pergunta: e se for só um imóvel?']], 'O encontro <span class="se o">continua.</span>'),
  // pitch da Sessão (15/12 21h, pedido do Marcos: GIF em cada mensagem até 23h59)
  sem_07_enc_p02: lista(AZ, 'Na Sessão de Viabilidade eu olho:', ['O que a família tem', 'Em nome de quem está', 'Quanto custaria um inventário hoje'], 'E mostro o <span class="se o">caminho certo.</span>'),
  sem_07_enc_p03: lista(VD, 'Depois que você garante a sua:', ['A equipe liga em até 2 dias úteis', 'Você separa o Imposto de Renda', 'A gente se encontra no Zoom'], 'Simples <span class="se o">assim.</span>'),
  sem_07_enc_p04: conversa(VD, [['Eu', 'Garanti a Sessão de Viabilidade.', 1], ['Quem decide comigo', 'E como eu entendo tudo isso?'], ['Eu', 'A Dra. Elaine gravou vídeos para você: o Família Unida.', 1]], 'A família <span class="se o">junto.</span>'),
  sem_07_enc_p05: numero(AZ, '#fff', 'IMPOSTO SOBRE HERANÇA', '8% → 21%', 'quem se organiza antes usa as regras de hoje', 'Decida <span class="se o">hoje.</span>', 210),
  sem_07_enc_p06: relogio(17, 'Fecha às <span class="se o">23h59.</span>', 'A condição deste Seminário não volta'),
};
fs.mkdirSync(saida, { recursive: true });
const cp = (a, b) => fs.copyFileSync(a, path.join(saida, b));
cp(path.join(FOT, 'elaine_estudio_sorriso_1.jpg'), 'f1.jpg'); cp(path.join(FOT, 'elaine_estudio_sorriso_2.jpg'), 'f2.jpg'); cp(path.join(FOT, 'elaine_estudio_sorriso_3.jpg'), 'f3.jpg');
for (const w of ['400', '500', '700']) cp(path.join(MAR, `neuetra-${w}.woff2`), `neuetra-${w}.woff2`); cp(path.join(MAR, 'sem-simbolo.svg'), 'sem-simbolo.svg');
const so2 = so.filter(x => x !== '--quadro');
for (const [id, corpo] of Object.entries(P)) {
  if (so2.length && !so2.includes(id)) continue;
  const tmp = fs.mkdtempSync(path.join(saida, id + '_')); const n = so.includes('--quadro') ? 1 : FPS * SEG;
  for (let k = 0; k < n; k++) {
    const t = so.includes('--quadro') ? 3990 : Math.round(k * 1000 / FPS);
    const html = `<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&display=block" rel="stylesheet"><style>${base}</style></head><body>${corpo}
<script>document.fonts.ready.then(()=>{document.getAnimations().forEach(a=>{a.pause();a.currentTime=${t}})})</script></body></html>`;
    const f = path.join(saida, id + '_f.html'); fs.writeFileSync(f, html);
    execFileSync(chrome, ['--headless=new', '--disable-gpu', '--hide-scrollbars', '--allow-file-access-from-files', '--window-size=1080,1350', '--virtual-time-budget=4000', '--user-data-dir=' + path.join(tmp, 'ud'), '--screenshot=' + path.join(tmp, String(k).padStart(3, '0') + '.png'), 'file://' + f], { stdio: 'ignore' });
  }
  if (n === 1) { fs.copyFileSync(path.join(tmp, '000.png'), path.join(saida, id + '_quadro.png')); }
  else {
    execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-framerate', String(FPS), '-i', path.join(tmp, '%03d.png'), '-vf', 'format=yuv420p', '-c:v', 'libx264', '-crf', '21', '-movflags', '+faststart', '-an', path.join(saida, id + '.mp4')]);
    execFileSync('sips', ['-s', 'format', 'jpeg', '-s', 'formatOptions', '88', path.join(tmp, String(n - 1).padStart(3, '0') + '.png'), '--out', path.join(saida, id + '.jpg')], { stdio: 'ignore' });
  }
  fs.rmSync(tmp, { recursive: true }); fs.unlinkSync(path.join(saida, id + '_f.html')); console.log(id);
}
