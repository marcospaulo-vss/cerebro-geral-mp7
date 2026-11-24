// Artes do HT33 (Holding Total) no visual do site: fundo escuro, laranja #FE7413 com neon, Montserrat + Playfair itálica.
// Uso (da raiz do repo): node projetos/grupo-participa/prof-marcio/holding-total-2026-11/pecas/fonte/gera-arte-ht.js [id ...]
// Sem id, gera todas. Saída: pecas/artes/<id>.jpg (1080x1350). Identidade: marca/holding-total/README.md.
const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const RAIZ = path.resolve(__dirname, '../../../../../..');
const PROJ = path.resolve(__dirname, '..', '..');
const FOTOS = path.join(RAIZ, 'projetos/grupo-participa/prof-marcio/referencias/fotos');
const LOGO = path.join(RAIZ, 'marca/holding-total/logo-ht-fundo-escuro.png');
const OUT = path.join(PROJ, 'pecas/artes');
const chrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const url = (f) => 'file://' + f;

const CSS = `
@import url('https://fonts.googleapis.com/css2?family=Montserrat:wght@400;500;600;700;800;900&family=Playfair+Display:ital,wght@1,800;1,900&display=block');
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1350px;background:#0A0A0B;overflow:hidden;font-family:Montserrat,sans-serif;color:#fff}
.o{color:#FE7413}
.ita{font-family:'Playfair Display',serif;font-style:italic;font-weight:900;color:#FE7413}
.btn{display:inline-block;background:#FE7413;color:#111;font-weight:800;font-size:38px;letter-spacing:.5px;padding:30px 64px;border-radius:999px;box-shadow:0 10px 40px rgba(254,116,19,.35)}
.kick{font-weight:600;font-size:30px;letter-spacing:9px;text-transform:uppercase;color:#e9e9e9}
.logo{height:72px}
`;

// 1 e 3: foto em cima com arco de neon, texto embaixo (mesma linha da arte aprovada ht33_on_grupo).
function empilhada(o) {
  return `<html><head><meta charset="utf-8"><style>${CSS}
  .fundo{position:absolute;inset:-40px;background:url('${url(o.foto)}') center/cover no-repeat;filter:blur(28px) brightness(.45)}
  .foto{position:absolute;left:0;top:0;width:1080px;height:860px;background:url('${url(o.foto)}') ${o.pos || 'center 18%'}/${o.zoom || 'cover'} no-repeat;-webkit-mask-image:radial-gradient(ellipse 46% 62% at 50% 38%,#000 62%,transparent 100%)}
  .foto:after{content:'';position:absolute;inset:0;background:linear-gradient(180deg,rgba(10,10,11,.15) 0%,rgba(10,10,11,0) 35%,rgba(10,10,11,.65) 78%,#0A0A0B 100%)}
  .arco{position:absolute;left:50%;top:${o.arcoTop || 40}px;width:1240px;height:1240px;margin-left:-620px;border-radius:50%;border:7px solid #FE7413;
        box-shadow:0 0 28px 6px rgba(254,116,19,.85),inset 0 0 28px 6px rgba(254,116,19,.55);clip-path:inset(0 0 52% 0)}
  .logo{position:absolute;right:56px;top:52px;height:84px}
  .txt{position:absolute;left:0;right:0;top:${o.txtTop || 770}px;text-align:center;padding:0 50px}
  h1{font-weight:900;font-size:${o.h1 || 104}px;line-height:1;letter-spacing:-1px;margin-top:22px}
  .ita{font-size:${o.ita || 118}px;line-height:1;display:block;margin-top:-2px}
  .linha{font-weight:700;font-size:44px;margin-top:26px}
  .sub{font-weight:400;font-size:33px;color:#d8d8d8;margin-top:16px;line-height:1.35}
  .cta{position:absolute;left:0;right:0;bottom:70px;text-align:center}
  </style></head><body>
  <div class="fundo"></div><div class="foto"></div>${o.arco ? '<div class="arco"></div>' : ''}<img class="logo" src="${url(LOGO)}">
  <div class="txt"><div class="kick">${o.kick}</div><h1>${o.h1t}</h1><span class="ita">${o.itat}</span>
  <div class="linha">${o.linha}</div><div class="sub">${o.sub}</div></div>
  <div class="cta"><span class="btn">${o.cta}</span></div></body></html>`;
}

// 2: recorte do Marcio à direita, curva de neon atrás, texto à esquerda (linha da dobra do site).
function dividida(o) {
  return `<html><head><meta charset="utf-8"><style>${CSS}
  body{background:radial-gradient(ellipse 70% 60% at 78% 45%,#2a1d14 0%,#121112 55%,#0A0A0B 100%)}
  svg{position:absolute;inset:0}
  .marcio{position:absolute;right:-40px;bottom:0;height:1180px;filter:drop-shadow(0 0 40px rgba(0,0,0,.6))}
  .sombra{position:absolute;left:0;right:0;bottom:0;height:300px;background:linear-gradient(180deg,rgba(10,10,11,0),#0A0A0B 85%)}
  .logo{position:absolute;left:60px;top:58px}
  .txt{position:absolute;left:60px;top:230px;width:500px}
  .ano{font-family:'Playfair Display',serif;font-style:italic;font-weight:900;font-size:190px;line-height:.9;color:#FE7413;text-shadow:0 0 30px rgba(254,116,19,.35)}
  h1{font-weight:900;font-size:66px;line-height:1.04;text-transform:uppercase;margin-top:18px}
  .sub{font-weight:500;font-size:31px;line-height:1.4;color:#e2e2e2;margin-top:28px}
  .pill{display:inline-block;margin-top:30px;border:2px solid #FE7413;color:#FE7413;font-weight:700;font-size:26px;letter-spacing:2px;padding:14px 24px;border-radius:999px;text-transform:uppercase;white-space:nowrap}
  .cta{position:absolute;left:60px;bottom:78px}
  </style></head><body>
  <svg width="1080" height="1350" viewBox="0 0 1080 1350"><defs><filter id="g" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="9" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>
  <path d="M1110 40 C 900 260, 560 330, 640 640 S 1000 1000, 760 1390" fill="none" stroke="#FE7413" stroke-width="6" filter="url(#g)"/></svg>
  <img class="marcio" src="${url(o.foto)}"><div class="sombra"></div><img class="logo" src="${url(LOGO)}">
  <div class="txt"><div class="ano">${o.ano}</div><h1>${o.h1t}</h1><div class="sub">${o.sub}</div><div class="pill">${o.pill}</div></div>
  <div class="cta"><span class="btn">${o.cta}</span></div></body></html>`;
}

// Foto de grupo (1080x1080, o WhatsApp corta em círculo: tudo dentro do círculo central).
function fotoGrupo(o) {
  return `<html><head><meta charset="utf-8"><style>${CSS}
  html,body{width:1080px;height:1080px}
  .fundo{position:absolute;inset:-40px;background:url('${url(o.foto)}') center/cover no-repeat;filter:blur(28px) brightness(.45)}
  .foto{position:absolute;inset:0;background:url('${url(o.foto)}') ${o.pos}/${o.zoom || 'cover'} no-repeat;-webkit-mask-image:linear-gradient(90deg,transparent 0,#000 20%,#000 80%,transparent 100%)}
  .txt:before{content:'';position:absolute;left:-200px;right:-200px;top:-140px;bottom:-400px;background:linear-gradient(180deg,rgba(10,10,11,0),rgba(10,10,11,.8) 30%,#0A0A0B 60%);z-index:-1}
  .arco{position:absolute;left:50%;top:50%;width:1010px;height:1010px;margin:-505px 0 0 -505px;border-radius:50%;border:9px solid #FE7413;box-shadow:0 0 30px 8px rgba(254,116,19,.8),inset 0 0 30px 8px rgba(254,116,19,.5)}
  .txt{position:absolute;left:0;right:0;top:${o.txtTop}px;text-align:center}
  h1{font-weight:900;font-size:${o.h1}px;line-height:1;letter-spacing:-1px}
  .ita{font-size:${o.ita}px;line-height:.95;display:block}
  .data{display:inline-block;margin-top:10px;background:#FE7413;color:#111;font-weight:900;font-size:${o.dataTam || 76}px;line-height:1;padding:12px 44px 14px;border-radius:999px;box-shadow:0 0 30px rgba(254,116,19,.55)}
  </style></head><body><div class="fundo"></div><div class="foto"></div><div class="arco"></div>
  <div class="txt"><h1>${o.h1t}</h1><span class="ita">${o.itat}</span><span class="data">${o.data}</span></div></body></html>`;
}

// Foto de grupo no modelo aprovado em 11/11 (referência "Lucrando com Consertos"): Marcio recortado no centro,
// data enorme atravessando o peito com brilho, só a logo do evento no alto à direita. Sem círculo laranja.
function fotoGrupoModelo(o) {
  const dots = (x, y, w, h) => `<div style="position:absolute;left:${x}px;top:${y}px;width:${w}px;height:${h}px;background-image:radial-gradient(rgba(254,116,19,.55) 2.2px,transparent 2.6px);background-size:26px 26px;-webkit-mask-image:linear-gradient(135deg,#000 20%,transparent 85%)"></div>`;
  return `<html><head><meta charset="utf-8"><style>${CSS}
  html,body{width:1080px;height:1080px;background:#0B0B0C}
  .glow{position:absolute;left:${o.glowX || 200}px;top:180px;width:760px;height:760px;border-radius:50%;background:radial-gradient(circle,rgba(254,116,19,.42) 0%,rgba(254,116,19,.12) 45%,transparent 70%)}
  .marcio{position:absolute;left:${o.x}px;top:${o.y}px;height:${o.h}px;filter:drop-shadow(0 20px 40px rgba(0,0,0,.6));-webkit-mask-image:linear-gradient(90deg,transparent 0,#000 16%,#000 88%,transparent 100%)}
  .base{position:absolute;left:0;right:0;bottom:0;height:260px;background:linear-gradient(180deg,transparent,#0B0B0C 80%)}
  .marca{position:absolute;right:${o.marcaR || 70}px;top:${o.marcaT || 200}px;text-align:center}
  .pill{display:inline-block;border:3px solid #FE7413;color:#fff;font-weight:700;font-size:24px;letter-spacing:8px;padding:6px 22px 6px 30px;border-radius:999px;margin-bottom:12px}
  .marca img{display:block;height:${o.logoH || 96}px;margin:0 auto}
  .data{position:absolute;left:0;right:0;top:${o.dataT}px;text-align:center;font-weight:900;font-size:${o.dataTam}px;line-height:1;letter-spacing:${o.ls ?? -6}px;color:#fff;text-shadow:0 8px 30px rgba(0,0,0,.65)}
  .data .bar{color:#FE7413;font-style:italic;text-shadow:0 0 30px rgba(254,116,19,.8)}
  .data small{display:block;font-size:${o.subTam || 54}px;letter-spacing:2px;font-weight:800;color:#FE7413;margin-top:${o.subMt || 6}px;text-shadow:none}
  .luz{position:absolute;left:180px;right:180px;top:${o.dataT + o.luzT}px;height:8px;border-radius:8px;background:#FE7413;box-shadow:0 0 30px 10px rgba(254,116,19,.75)}
  </style></head><body>
  ${dots(60, 60, 330, 300)}${dots(760, 520, 300, 360)}
  <div class="glow"></div><img class="marcio" src="${url(o.foto)}"><div class="base"></div>
  <div class="marca">${o.pill ? `<div class="pill">${o.pill}</div>` : ''}${o.titulo ? `<div style="font-weight:900;font-size:${o.tituloTam || 76}px;line-height:.95;letter-spacing:-1px;margin-top:6px">${o.titulo}</div>` : `<img src="${url(LOGO)}">`}</div>
  <div class="luz"></div>
  <div class="data">${o.data}${o.sub ? `<small>${o.sub}</small>` : ''}</div>${o.extra || ''}
  </body></html>`;
}

// Banner de e-mail (1200x630): Marcio recortado à direita, título à esquerda.
function bannerEmail(o) {
  return `<html><head><meta charset="utf-8"><style>${CSS}
  html,body{width:1200px;height:630px;background:#0B0B0C}
  .glow{position:absolute;right:40px;top:40px;width:640px;height:640px;border-radius:50%;background:radial-gradient(circle,rgba(254,116,19,.45) 0%,rgba(254,116,19,.1) 45%,transparent 70%)}
  .dots{position:absolute;left:40px;top:40px;width:380px;height:240px;background-image:radial-gradient(rgba(254,116,19,.5) 2.2px,transparent 2.6px);background-size:26px 26px;-webkit-mask-image:linear-gradient(135deg,#000 15%,transparent 80%)}
  .marcio{position:absolute;right:${o.r || 30}px;bottom:-${o.cut || 120}px;height:${o.h || 760}px;-webkit-mask-image:linear-gradient(180deg,#000 75%,transparent 98%)}
  .txt{position:absolute;left:70px;top:${o.top || 150}px;width:620px}
  .pill{display:inline-block;border:3px solid #FE7413;color:#fff;font-weight:700;font-size:22px;letter-spacing:7px;padding:6px 20px 6px 27px;border-radius:999px}
  h1{font-weight:900;font-size:${o.h1 || 74}px;line-height:1;margin-top:22px}
  .ita{font-size:${o.ita || 92}px;line-height:1;display:block}
  .data{font-weight:800;font-size:34px;margin-top:20px}
  </style></head><body><div class="glow"></div><div class="dots"></div><img class="marcio" src="${url(o.foto)}">
  <div class="txt"><div class="pill">${o.pill}</div><h1>${o.h1t}</h1><span class="ita">${o.itat}</span><div class="data">${o.data}</div></div></body></html>`;
}

// API do vídeo (18/11): Marcio à esquerda, título à direita, botão de play com brilho e "assista agora".
function videoApi(o) {
  const dots = (x, y, w, h) => `<div style="position:absolute;left:${x}px;top:${y}px;width:${w}px;height:${h}px;background-image:radial-gradient(rgba(254,116,19,.55) 2.2px,transparent 2.6px);background-size:26px 26px;-webkit-mask-image:linear-gradient(135deg,#000 20%,transparent 85%)"></div>`;
  return `<html><head><meta charset="utf-8"><style>${CSS}
  html,body{width:1080px;height:1080px;background:#0B0B0C}
  .glow{position:absolute;left:0;top:160px;width:760px;height:760px;border-radius:50%;background:radial-gradient(circle,rgba(254,116,19,.42) 0%,rgba(254,116,19,.12) 45%,transparent 70%)}
  .marcio{position:absolute;left:-60px;top:90px;height:1100px;filter:drop-shadow(0 20px 40px rgba(0,0,0,.6));-webkit-mask-image:linear-gradient(90deg,transparent 0,#000 16%,#000 80%,transparent 100%)}
  .base{position:absolute;left:0;right:0;bottom:0;height:300px;background:linear-gradient(180deg,transparent,#0B0B0C 75%)}
  .marca{position:absolute;right:60px;top:150px;text-align:center;width:470px}
  .pill{display:inline-block;border:3px solid #FE7413;color:#fff;font-weight:700;font-size:24px;letter-spacing:7px;padding:6px 20px 6px 27px;border-radius:999px;margin-bottom:16px}
  .tit{font-weight:900;font-size:80px;line-height:.95;letter-spacing:-1px}
  .play{position:absolute;right:155px;top:500px;width:280px;height:280px;border-radius:50%;background:#FE7413;box-shadow:0 0 60px 18px rgba(254,116,19,.55)}
  .play:after{content:'';position:absolute;left:108px;top:78px;border-left:105px solid #111;border-top:62px solid transparent;border-bottom:62px solid transparent}
  .rodape{position:absolute;left:0;right:0;bottom:70px;text-align:center}
  .rodape .big{font-weight:900;font-size:96px;line-height:1;letter-spacing:-2px;text-shadow:0 8px 30px rgba(0,0,0,.7)}
  .rodape small{display:block;font-size:38px;letter-spacing:2px;font-weight:800;color:#FE7413;margin-top:14px}
  </style></head><body>
  ${dots(60, 60, 330, 300)}${dots(760, 760, 300, 260)}
  <div class="glow"></div><img class="marcio" src="${url(o.foto)}"><div class="base"></div>
  <div class="marca"><div class="pill">${o.pill}</div><div class="tit">${o.titulo}</div></div>
  <div class="play"></div>
  <div class="rodape"><div class="big">${o.big}</div><small>${o.sub}</small></div>
  </body></html>`;
}

const ARTES = {
  ht33_m2_api_video: () => [videoApi({ foto: path.join(FOTOS, 'DSC02053_t.png'), pill: 'VÍDEO NO AR',
    titulo: 'A PORTA<br><span class="ita" style="font-size:100px">do ITBI</span>', big: 'ASSISTA <span class="o">AGORA</span>', sub: 'MENOS DE 10 MINUTOS' }), 1080],
  // Onboarding da API (3 etapas). Pouco texto, mesmo modelo da foto de grupo.
  ht33_on_aprovada: () => [fotoGrupoModelo({ foto: path.join(FOTOS, 'DSC02022_t.png'), x: 60, y: 40, h: 1180, glowX: 100, pill: 'IMERSÃO ONLINE',
    data: '<span class="bar">✓</span> COMPRA<br>APROVADA', sub: 'ACESSO LIBERADO · 20 A 22/11', dataTam: 132, subTam: 40, ls: -2, dataT: 540, luzT: 272, subMt: 34 }), 1080],
  ht34_on_aprovada: () => [fotoGrupoModelo({ foto: path.join(FOTOS, 'DSC02022_t.png'), x: 60, y: 40, h: 1180, glowX: 100, pill: 'IMERSÃO ONLINE',
    data: '<span class="bar">✓</span> COMPRA<br>APROVADA', sub: 'ACESSO LIBERADO · 18 A 20/12', dataTam: 132, subTam: 40, ls: -2, dataT: 540, luzT: 272, subMt: 34 }), 1080],
  ht33_on_grupo: () => [fotoGrupoModelo({ foto: path.join(FOTOS, 'DSC02053_t.png'), x: -10, y: 60, h: 1120, glowX: 40, pill: 'FALTA SÓ UM PASSO',
    data: 'ENTRE NO<br><span class="bar">GRUPO</span>', sub: 'OS AVISOS E O ACESSO CHEGAM POR LÁ', dataTam: 140, subTam: 38, ls: -2, dataT: 530, luzT: 288, subMt: 36 }), 1080],
  ht33_on_matricula: () => [fotoGrupoModelo({ foto: path.join(FOTOS, 'DSC02022_t.png'), x: 60, y: 40, h: 1180, glowX: 100, pill: 'ÚLTIMO PASSO',
    data: 'CONFIRME SUA<br><span class="bar">MATRÍCULA</span>', sub: 'E LEVE O SEU SÓCIO, SEM PAGAR NADA A MAIS', dataTam: 118, subTam: 36, ls: -2, dataT: 545, luzT: 246, subMt: 36 }), 1080],
  ht33_email_banner_matricula: () => [bannerEmail({ foto: path.join(FOTOS, 'DSC02022_t.png'), pill: 'SUA MATRÍCULA', h1t: 'IMERSÃO ONLINE', itat: 'Holding Total', data: '20, 21 e 22 <span class="o">de novembro</span> · ao vivo' }), 630, 1200],
  ht34_email_banner_matricula: () => [bannerEmail({ foto: path.join(FOTOS, 'DSC02022_t.png'), pill: 'SUA MATRÍCULA', h1t: 'IMERSÃO ONLINE', itat: 'Holding Total', data: '18, 19 e 20 <span class="o">de dezembro</span> · ao vivo' }), 630, 1200],
  // Pesquisa NPS do HT33 (24/11): notas de 0 a 10 iguais, sem destacar nenhuma, para não induzir a resposta.
  ht33_nps_grupo: () => [fotoGrupoModelo({ foto: path.join(FOTOS, 'DSC02022_t.png'), x: 60, y: 20, h: 1180, glowX: 100, pill: 'PESQUISA RÁPIDA',
    data: 'QUE NOTA<br>VOCÊ <span class="bar">DÁ?</span>', dataTam: 138, ls: -3, dataT: 520, luzT: 296,
    sub: 'IMERSÃO HOLDING TOTAL · 20 A 22/11', subTam: 36, subMt: 46,
    extra: '<div style="position:absolute;left:60px;right:60px;top:925px;display:flex;gap:10px">' + [...Array(11).keys()].map((n) => `<div style="flex:1;height:84px;border:3px solid #FE7413;border-radius:14px;background:rgba(10,10,11,.75);display:flex;align-items:center;justify-content:center;font-weight:800;font-size:38px">${n}</div>`).join('') + '</div>' }), 1080],
  // Foto dos grupos do meteórico ("Oportunidade 2027 | 13/11").
  ht33_grupo_meteorico: () => [fotoGrupoModelo({ foto: path.join(FOTOS, 'DSC02053_t.png'), x: -10, y: 80, h: 1120, glowX: 40,
    pill: 'OPORTUNIDADE 2027', data: '13<span class="bar">/</span>11', dataTam: 250, dataT: 610, luzT: 230 }), 1080],
  // Foto do grupo do meteórico para o M2: a mesma do M1, só com a data trocada (pedido dele, 16/11).
  ht33_grupo_meteorico_1811: () => [fotoGrupoModelo({ foto: path.join(FOTOS, 'DSC02053_t.png'), x: -10, y: 80, h: 1120, glowX: 40,
    pill: 'OPORTUNIDADE 2027', data: '18<span class="bar">/</span>11', dataTam: 250, dataT: 610, luzT: 230 }), 1080],
  // Proposta não usada: "A PORTA DO ITBI" sem a logo (16/11). Ele preferiu só trocar a data.
  ht33_grupo_m2_itbi: () => [fotoGrupoModelo({ foto: path.join(FOTOS, 'DSC02053_t.png'), x: -10, y: 80, h: 1120, glowX: 40,
    pill: 'QUARTA · 9H', titulo: 'A PORTA<br><span class="ita" style="font-size:96px">do ITBI</span>', marcaT: 180,
    data: '18<span class="bar">/</span>11', dataTam: 250, dataT: 610, luzT: 230 }), 1080],
  // Foto do grupo dos compradores ("Imersão Online Holding Total").
  ht33_grupo_holding_total: () => [fotoGrupoModelo({ foto: path.join(FOTOS, 'DSC02022_t.png'), x: 60, y: 60, h: 1180, glowX: 100,
    pill: 'IMERSÃO ONLINE', data: '20<span class="bar">/</span>11', sub: 'DE 20 A 22 DE NOVEMBRO · AO VIVO', dataTam: 230, subTam: 40, dataT: 600, luzT: 215 }), 1080],
  // Meteórico M1: convite para o grupo da sexta (mistério total). Foto: mãos juntas, olhar firme.
  ht33_m1_convite: () => empilhada({
    foto: path.join(FOTOS, 'DSC02053.jpg'), pos: '50% 10px', zoom: 'auto 1250px',
    kick: 'Sexta-feira · 13 de novembro', h1t: 'OPORTUNIDADE', itat: '2027',
    linha: 'Um dia só, das <span class="o">9h às 19h</span>', sub: 'Exclusiva para quem estiver no meu grupo de WhatsApp',
    cta: 'QUERO ENTRAR NO GRUPO', ita: 150, h1: 112, txtTop: 700,
  }),
  // Meteórico M1: tese do ano (reforma tributária). Recorte pensativo à direita.
  ht33_m1_2027: () => dividida({
    foto: path.join(FOTOS, 'DSC01705_t.png'), ano: '2027',
    h1t: 'pode ser o melhor ano do seu escritório',
    sub: 'Com a reforma tributária, muitos vão chorar e outros vão vender lenços. Na sexta, <b class="o">13/11, às 9h</b>, eu abro uma oportunidade única.',
    pill: 'Só no grupo · um dia só', cta: 'QUERO ENTRAR NO GRUPO',
  }),
  // Holding Total: imersão + matrícula com a vaga do sócio. Foto: braços cruzados.
  ht33_imersao_socio: () => empilhada({
    foto: path.join(FOTOS, 'DSC02013.jpg'), pos: '45% 0px', zoom: 'auto 1250px',
    kick: 'Seu ingresso leva um sócio', h1t: 'IMERSÃO ONLINE', itat: 'Holding Total',
    linha: '20, 21 e 22 <span class="o">de novembro</span> · ao vivo', sub: 'Confirme a sua matrícula e leve o seu sócio,<br>sem pagar nada a mais.',
    cta: 'CONFIRMAR MINHA MATRÍCULA', txtTop: 700, h1: 88, ita: 112,
  }),
};

fs.mkdirSync(OUT, { recursive: true });
const ids = process.argv.slice(2).length ? process.argv.slice(2) : Object.keys(ARTES);
for (const id of ids) {
  const html = path.join(OUT, `.${id}.html`), png = path.join(OUT, `.${id}@2x.png`), jpg = path.join(OUT, `${id}.jpg`);
  let a = ARTES[id](), h = 1350, w = 1080;
  if (Array.isArray(a)) [a, h, w = 1080] = a;
  fs.writeFileSync(html, a);
  execFileSync(chrome, ['--headless=new', '--disable-gpu', '--hide-scrollbars', '--allow-file-access-from-files', '--window-size=' + w + ',' + h,
    '--force-device-scale-factor=2', '--virtual-time-budget=15000', '--screenshot=' + png, 'file://' + html], { stdio: 'ignore' });
  execFileSync('sips', ['-z', String(h), String(w), '-s', 'format', 'jpeg', '-s', 'formatOptions', '90', png, '--out', jpg], { stdio: 'ignore' });
  fs.unlinkSync(png); fs.unlinkSync(html);
  console.log('arte', jpg);
}
