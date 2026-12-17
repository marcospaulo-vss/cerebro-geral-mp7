// tipo: script · atualizado: 2026-12-17
// GIF longo do check-in no Óbvio, tela por tela como na plataforma (pedido do Marcos 17/12 ~19h: "exatamente como tá no Óbvio,
// pode ser um GIF longo, ensinando, até a pessoa assinar o termo"). Telas copiadas do vídeo oficial do check-in e da página de login
// real (fundo e logo baixados de holdingtotal.obv.io/login); passos: login, senha nova, acordo + assinatura, área de membros.
// Render igual ao gera.js (Chrome headless por DevTools, 15 qps). Uso: node checkin.js <saida.mp4>
const fs = require('fs'), path = require('path'), os = require('os'), { spawn, execFileSync } = require('child_process');
const saida = path.resolve(process.argv[2] || 'ht34-checkin.mp4');
const chrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'; const FPS = 15, W = 1080, H = 1080, SEG = 44;
const A = n => 'file://' + path.join(__dirname, n); const L = '#ff7a1a', V = '#2fd07f', AZ = '#3490dc';
const logoHT = 'file://' + path.join(__dirname, '..', 'ativ-gif', 'logo-ht.png');

// janelas de tempo (s)
const T = { login: [0, 10.2], load1: [10.2, 11.2], s1: [11.2, 17.4], load2: [17.4, 18.2], s2: [18.2, 29.4], load3: [29.4, 30.2], home: [30.2, SEG] };
const win = (k) => `opacity:0;animation:on .01s ${T[k][0]}s forwards${T[k][1] < SEG ? `,off .01s ${T[k][1]}s forwards` : ''}`;
const tap = (x, y, t) => `<div class="tap" style="left:${x - 26}px;top:${y - 26}px;animation:tap .7s ${t}s forwards"></div>`;
const digita = (txt, t, dur, cls = '') => `<span class="dig ${cls}" style="--n:${txt.length};animation:dig ${dur}s steps(${txt.length}) ${t}s forwards">${txt}</span>`;
const url = (u) => `<div class="url"><span class="aa">AA</span><span>🔒 ${u}</span><span class="rel">↻</span></div>`;
const status = (escuro) => `<div class="st" style="color:${escuro ? '#fff' : '#111'}"><b>9:41</b><span>▂▄▆ 5G ▮</span></div>`;
const banner = `<div class="ban"><div class="ham"><i></i><i></i><i></i></div></div>`;
const prog = (n, pct) => `<div class="prog"><div style="width:${pct}%">Passo ${n}</div></div>`;
const olho = `<svg width="20" height="14" viewBox="0 0 24 16" fill="none" stroke="currentColor" stroke-width="2"><path d="M1 8s4-7 11-7 11 7 11 7-4 7-11 7S1 8 1 8z"/><circle cx="12" cy="8" r="3"/></svg>`;
const bolha = (txt, x, y, t, t2) => `<div class="bol" style="left:${x}px;top:${y}px;animation:pop .45s ${t}s forwards${t2 ? `,off .2s ${t2}s forwards` : ''}">${txt}</div>`;

const termo = `<p><b>Acordo do Participante</b></p><p>Para ingressar no evento virtual Mentoria Holding Total, por meio deste reconhece e concorda que:</p>
<p>O participante se compromete a respeitar o sigilo, confidencialidade, propriedade intelectual e exclusividade das informações compartilhadas durante o evento e em todos os seus canais de comunicação, tanto geradas pela empresa CSM ACADEMY e de seus responsáveis legais, quanto de outros participantes do evento, sendo proibida toda e qualquer forma de armazenamento, compartilhamento, distribuição ou comercialização total ou parcial dos materiais sem a devida autorização por escrito de seus proprietários.</p>
<p>O participante e/ou seu representante legal autorizam, a título gratuito, o uso de sua imagem contida em fotos(s) e/ou filmagens e áudio a serem coletados(s) no evento, para ilustrar filmes, videoclipes, comerciais de TV, peças publicitárias e promocionais, reunidas ou não em campanhas, de caráter comercial e institucional, destinadas a divulgação de produtos, nomes, marcas, serviços ou qualquer outra denominação ou atividade ligada à CSM ACADEMY.</p>`;

const passos = [['Entre com o e-mail da compra', 'Senha do 1º acesso: 12345678', 0.4], ['Crie a sua senha', 'Digite duas vezes e toque em Enviar', T.s1[0]],
  ['Aceite o acordo e assine', 'Marque a caixa, assine com o dedo', T.s2[0]], ['Pronto: área de membros', 'Dia 18, às 10h, Entrar no Evento', T.home[0]]];
const ativo = (k) => { const ini = passos[k][2], fim = k < 3 ? passos[k + 1][2] : SEG - 4.2; return `animation:aceso .3s ${ini}s forwards${fim < 99 ? `,feito .3s ${fim}s forwards` : ''}`; };

const css = `*{margin:0;padding:0;box-sizing:border-box}html,body{width:${W}px;height:${H}px;overflow:hidden;font-family:Montserrat,'Helvetica Neue',Arial,sans-serif;color:#fff;background:#151817}
.bg{position:absolute;inset:0;background:radial-gradient(ellipse 120% 70% at 50% -10%,#2a302e 0,#1a1e1d 45%,#121514 100%)}
.o{color:${L}}
@keyframes on{to{opacity:1}}@keyframes off{to{opacity:0}}
@keyframes sobe{from{opacity:0;transform:translateY(40px)}to{opacity:1;transform:none}}
@keyframes pop{0%{opacity:0;transform:scale(.5)}70%{opacity:1;transform:scale(1.06)}100%{opacity:1;transform:scale(1)}}
@keyframes tap{0%{opacity:0;transform:scale(.4)}25%{opacity:.95;transform:scale(1)}100%{opacity:0;transform:scale(1.7)}}
@keyframes dig{from{max-width:0}to{max-width:calc(var(--n) * 1ch + 2px)}}
@keyframes gira{to{transform:rotate(360deg)}}
@keyframes press{0%,100%{filter:none;transform:none}50%{filter:brightness(.8);transform:scale(.97)}}
@keyframes traco{to{stroke-dashoffset:0}}
@keyframes rola{to{transform:translateY(var(--y))}}
@keyframes aceso{to{background:${L};border-color:${L};color:#111}}
@keyframes feito{to{background:${V};border-color:${V};color:#111}}
@keyframes txton{to{color:#fff}}
@keyframes brilho{0%,100%{box-shadow:0 0 0 0 rgba(255,122,26,0)}50%{box-shadow:0 0 0 6px rgba(255,122,26,.75)}}
@keyframes marca{to{background:${AZ};border-color:${AZ}}}
.h{position:absolute;left:60px;top:70px;width:470px;font-size:66px;font-weight:800;line-height:1.02;letter-spacing:-.035em;opacity:0;animation:sobe .6s .1s forwards}
.k{position:absolute;left:60px;top:64px;font-size:20px;letter-spacing:.2em;font-weight:800;color:${L}}
.ps{position:absolute;left:60px;top:330px;width:470px}
.p{display:flex;gap:22px;align-items:flex-start;margin-bottom:46px;opacity:0;animation:sobe .5s forwards}
.n{flex:none;width:58px;height:58px;border-radius:50%;border:3px solid #3b4442;display:flex;align-items:center;justify-content:center;font-size:26px;font-weight:800;color:#8d9693;background:#1d2221}
.pt b{display:block;font-size:29px;line-height:1.15;color:#fff}.pt span{display:block;font-size:21px;color:#9aa3a0;margin-top:6px;font-weight:600}
.rod{position:absolute;left:60px;right:60px;bottom:30px;display:flex;justify-content:space-between;font-size:19px;letter-spacing:.14em;color:#8d9693;font-weight:700}
.cel{position:absolute;left:574px;top:40px;width:460px;height:1000px;border-radius:64px;background:#0b0c0c;border:12px solid #2f3634;box-shadow:0 40px 90px rgba(0,0,0,.6);opacity:0;animation:sobe .7s .2s forwards}
.scr{position:absolute;inset:0;border-radius:52px;overflow:hidden;background:#fff;font-family:Roboto,'Helvetica Neue',Arial,sans-serif;color:#222}
.tela{position:absolute;inset:0}
.st{position:absolute;left:0;right:0;top:0;height:44px;display:flex;justify-content:space-between;align-items:center;padding:6px 34px 0;font-size:15px;z-index:5}
.url{position:absolute;left:14px;right:14px;top:46px;height:38px;border-radius:12px;background:rgba(242,242,247,.96);display:flex;align-items:center;justify-content:space-between;padding:0 14px;font-size:14px;color:#111;z-index:5}
.url .aa{font-weight:700;font-size:13px}.url .rel{font-size:16px}
.tap{position:absolute;width:52px;height:52px;border-radius:50%;background:rgba(255,255,255,.75);border:3px solid ${L};opacity:0;z-index:9;box-shadow:0 0 18px rgba(255,122,26,.6)}
.dig{display:inline-block;overflow:hidden;white-space:nowrap;max-width:0;vertical-align:bottom;font-family:Menlo,monospace}
.bol{position:absolute;opacity:0;background:${L};color:#111;font-weight:800;font-size:17px;padding:9px 14px;border-radius:12px;z-index:8;font-family:Montserrat,Arial,sans-serif;box-shadow:0 8px 24px rgba(0,0,0,.35);white-space:nowrap}
.lg{background:url(${A('obv-login-bg.png')}) center/cover}
.inp{position:absolute;left:20px;right:20px;height:62px;background:#fff;border:2px solid #9a9a9a;border-radius:4px;padding:0 16px;display:flex;flex-direction:column;justify-content:center;font-size:17px;color:#444;font-family:Rubik,Arial,sans-serif}
.inp small{font-size:11px;color:#666;display:block}
.az{position:absolute;background:${AZ};color:#fff;text-align:center;font-weight:700;border-radius:5px}
.ban{position:absolute;left:0;right:0;top:92px;height:96px;background:url(${A('obv-banner.png')}) center/auto 100% no-repeat,#cfd8d6}
.ham{position:absolute;left:16px;top:14px;display:flex;flex-direction:column;gap:4px}.ham i{display:block;width:20px;height:3px;background:#1f63c6}
.prog{position:absolute;left:68px;right:68px;top:212px;height:20px;border-radius:10px;background:#dedede;overflow:hidden}
.prog div{height:100%;border-radius:10px;background:#e8914d;color:#fff;font-size:11px;padding-left:12px;line-height:20px}
.pill{position:absolute;left:30px;right:30px;height:46px;border:1.6px solid ${AZ};border-radius:23px;padding:0 16px;display:flex;justify-content:space-between;align-items:center;color:${AZ};font-size:13px}
.pill .v{color:#222;font-size:16px;letter-spacing:2px}.pill>span{white-space:nowrap}
.box{position:absolute;left:18px;right:18px;top:250px;height:300px;border:1px solid #cfcfcf;overflow:hidden;padding:12px 14px;font-size:12.4px;line-height:1.45;color:#333}
.box p{margin-bottom:9px;text-align:justify}
.ck{position:absolute;left:18px;top:568px;width:18px;height:18px;border:2px solid #6a8fd0;border-radius:3px;color:#fff;font-size:13px;line-height:14px;text-align:center}
.ass{position:absolute;left:58px;right:58px;top:690px;height:140px;border:2px dashed #999}
.home{position:absolute;left:0;right:0;top:188px;bottom:0;overflow:hidden}
.hc{position:absolute;left:0;right:0;top:0;padding:26px 22px;font-size:13.4px;line-height:1.5;color:#333}
.nav{background:#163e72;color:#fff;text-align:center;font-size:17px;font-weight:600;padding:16px;border-radius:2px;margin:0 6px 26px;letter-spacing:.02em}
.hc p{margin-bottom:10px}
.pan{background:#13284a;padding:22px 20px;margin-top:16px}
.pb{background:#2e6db4;color:#dfe9f6;text-align:center;font-size:13px;padding:13px;margin-bottom:12px;letter-spacing:.04em}
.pb.g{background:#3e8e2e;color:#fff}
.fim{position:absolute;left:24px;right:24px;top:330px;background:#fff;border-radius:26px;padding:34px 20px;text-align:center;opacity:0;z-index:10;box-shadow:0 30px 70px rgba(0,0,0,.45);animation:pop .5s ${SEG - 4.2}s forwards}
.fim .c{width:96px;height:96px;border-radius:50%;background:${V};margin:0 auto 16px;display:flex;align-items:center;justify-content:center}
.fim b{display:block;font-size:30px;color:#111;font-family:Montserrat,Arial,sans-serif;font-weight:800}.fim span{display:block;font-size:17px;color:#555;margin-top:8px;font-family:Montserrat,Arial,sans-serif;font-weight:600}
.vela{position:absolute;inset:0;background:rgba(0,0,0,.45);opacity:0;z-index:9;animation:on .3s ${SEG - 4.3}s forwards}`;

const login = `<div class="tela lg" style="${win('login')}">${status(1)}${url('holdingtotal.obv.io/login')}
  <img src="${A('obv-logo.png')}" style="position:absolute;left:108px;top:122px;width:220px">
  <div style="position:absolute;left:24px;right:24px;top:452px;text-align:center;color:#fff;font-size:18.5px;line-height:1.35;font-family:Arial">Bem-vindo ao Evento. Por favor, faça login abaixo!</div>
  <div class="inp" style="top:534px"><small style="opacity:0;animation:on .01s 1.3s forwards">Email</small><span style="position:relative"><span style="position:absolute;animation:off .01s 1.3s forwards">Email</span>${digita('seuemail@gmail.com', 1.5, 2.2)}</span></div>
  <div class="inp" style="top:616px;flex-direction:row;justify-content:space-between;align-items:center"><span style="position:relative"><span style="position:absolute;animation:off .01s 4.6s forwards">Senha</span><span style="letter-spacing:2px">${digita('••••••••', 4.8, 1.6)}</span></span><span style="color:#333">${olho}</span></div>
  <div class="az" style="left:20px;right:20px;top:704px;height:66px;line-height:66px;font-size:19px;font-family:Roboto,Arial;animation:press .4s 8.2s">ENTRAR</div>
  <div style="position:absolute;left:0;right:0;top:810px;text-align:center;color:#fff;font-size:17px;font-family:Arial"><span style="color:${AZ}">🔒</span> Esqueceu a senha?</div>
  ${tap(150, 565, 1.0)}${tap(150, 647, 4.3)}${tap(218, 737, 8.0)}
  ${bolha('O e-mail da sua compra', 120, 508, 1.8, 4.1)}${bolha('1º acesso: 12345678', 150, 690, 5.0, 7.9)}</div>`;
const load = (k) => `<div class="tela" style="background:#fff;${win(k)}">${status(0)}${url(k === 'load3' ? 'holdingtotal.obv.io' : k === 'load2' ? 'holdingtotal.obv.io/step_2' : 'holdingtotal.obv.io/step_1')}
  <div style="position:absolute;left:198px;top:420px;width:40px;height:40px;border-radius:50%;border:4px solid #cde3f5;border-top-color:${AZ};animation:gira .8s linear infinite"></div>
  <div style="position:absolute;left:0;right:0;top:472px;text-align:center;font-size:13px;color:#555">loading...</div></div>`;
const s1 = `<div class="tela" style="${win('s1')}">${status(0)}${url('holdingtotal.obv.io/step_1')}${banner}${prog(1, 33)}
  <div style="position:absolute;left:0;right:0;top:258px;text-align:center;font-weight:700;font-size:17px">Defina uma senha para continuar</div>
  <div class="pill" style="top:300px"><span style="position:relative"><span style="position:absolute;animation:off .01s ${T.s1[0] + 0.9}s forwards">Senha</span><span class="v">${digita('••••••••••', T.s1[0] + 1.0, 1.4)}</span></span>${olho}</div>
  <div class="pill" style="top:362px"><span style="position:relative"><span style="position:absolute;animation:off .01s ${T.s1[0] + 2.9}s forwards">Confirme sua senha</span><span class="v">${digita('••••••••••', T.s1[0] + 3.0, 1.4)}</span></span>${olho}</div>
  <div class="az" style="left:30px;right:30px;top:426px;height:46px;line-height:46px;font-size:14px;font-weight:500;animation:press .4s ${T.s1[0] + 5.0}s">ENVIAR</div>
  ${tap(200, 323, T.s1[0] + 0.6)}${tap(200, 385, T.s1[0] + 2.6)}${tap(218, 449, T.s1[0] + 4.8)}
  ${bolha('Crie a sua senha e guarde', 96, 516, T.s1[0] + 0.8, T.s1[1] - 0.2)}</div>`;
const s2t = T.s2[0];
const s2 = `<div class="tela" style="${win('s2')}">${status(0)}${url('holdingtotal.obv.io/step_2')}${banner}${prog(2, 66)}
  <div class="box"><div style="--y:-190px;animation:rola 3s ease-in-out ${s2t + 0.6}s forwards">${termo}</div></div>
  <div class="ck" style="animation:marca .2s ${s2t + 4.3}s forwards"><span style="opacity:0;animation:on .01s ${s2t + 4.3}s forwards">✓</span></div>
  <div style="position:absolute;left:46px;right:18px;top:566px;font-size:12.6px;line-height:1.4;color:#222">Eu confirmo que li e estou de acordo com os termos acima para participar do evento Mentoria Holding Total.</div>
  <div style="position:absolute;left:18px;right:18px;top:648px;text-align:center;font-size:12.6px;color:#333">Assine ou rubrique aqui com seu mouse, ou com o dedo em caso de touch screen</div>
  <div class="ass" style="animation:brilho 1s ${s2t + 5.2}s 2"><div style="position:absolute;left:0;right:0;bottom:8px;text-align:center;font-size:10.5px;color:#777">Clique aqui para digitar sua assinatura</div>
    <svg width="316" height="130" viewBox="0 0 316 130" style="position:absolute;left:0;top:0"><path d="M70 92 C78 60 88 46 92 70 C95 88 98 60 108 52 C116 46 114 86 120 84 C128 80 132 48 142 50 C150 52 146 88 156 86 C166 84 170 56 182 58 C194 60 186 90 200 88 C214 86 226 62 246 66" fill="none" stroke="#111" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="520" stroke-dashoffset="520" style="animation:traco 2.6s ease-in-out ${s2t + 6.6}s forwards"/></svg></div>
  <div class="az" style="left:84px;right:84px;top:842px;height:40px;line-height:40px;font-size:13px;font-weight:500;animation:press .4s ${s2t + 10.0}s">ASSINAR</div>
  ${tap(27, 577, s2t + 4.0)}${tap(218, 862, s2t + 9.8)}
  ${bolha('Leia o acordo do participante', 70, 450, s2t + 0.6, s2t + 3.8)}${bolha('Marque a caixa', 40, 600, s2t + 4.3, s2t + 6.2)}${bolha('Assine com o dedo', 120, 610, s2t + 6.4, s2t + 9.7)}</div>`;
const ht = T.home[0];
const home = `<div class="tela" style="${win('home')}">${status(0)}${url('holdingtotal.obv.io')}${banner}
  <div class="home"><div class="hc" style="--y:-430px;animation:rola 2.2s ease-in-out ${ht + 4.6}s forwards">
    <div class="nav" style="animation:brilho 1s ${ht + 1.2}s 3">🚪 ENTRAR NO EVENTO</div>
    <p>Olá! Prazer em tê-lo(a) aqui.</p><p>📘 O que você encontra aqui na sua <b>ÁREA DE CREDENCIAMENTO:</b></p>
    <p><b>1) Acesso à Imersão Holding Total</b></p><p>No dia 18 de <b>Dezembro</b> às 10h00, você poderá clicar no botão azul acima para entrar com Prof. Marcio na sala.</p>
    <p>OBS.: a sala abrirá às 9h00. Entre com antecedência para não perder o início - que é muito importante.</p>
    <p><b>1) Precisa de ajuda ou tem alguma dúvida?</b></p><p>Fale com a Secretaria no botão ao lado (ou abaixo, se você estiver acessando pelo celular).</p>
    <p><b>2) Materiais complementares e Comunidade</b></p><p>Nos botões ao lado você pode acessar os materiais complementares e a comunidade oficial no WhatsApp.</p>
    <div class="pan"><div class="pb">INCLUSÃO DE SÓCIO</div><div class="pb">FUNDO VIRTUAL</div><div class="pb">ETIQUETA DO PARTICIPANTE</div><div class="pb g" style="animation:brilho 1s ${ht + 7.0}s 2">✆ ENTRAR NO GRUPO</div><div class="pb g">✆ FALE COM A SECRETARIA</div></div>
  </div></div>
  ${bolha('Dia 18, às 10h, é por aqui', 96, 270, ht + 1.0, ht + 4.4)}${bolha('E o grupo do evento', 130, 660, ht + 7.0, SEG - 4.4)}
  <div class="vela"></div><div class="fim"><div class="c"><svg width="54" height="54" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg></div>
    <b>Check-in feito</b><span>Dia 18, às 10h, a porta abre para você.</span></div></div>`;

const esquerda = `<div class="k" style="opacity:0;animation:on .3s .1s forwards">PASSO A PASSO</div><div class="h" style="top:104px">Check-in no <span class="o">Óbvio</span></div>
  <div class="ps">${passos.map(([a, b], k) => `<div class="p" style="animation-delay:${0.4 + k * 0.15}s"><div class="n" style="${ativo(k)}">${k + 1}</div><div class="pt"><b>${a}</b><span>${b}</span></div></div>`).join('')}</div>
  <div style="position:absolute;left:60px;top:910px;width:470px;font-size:22px;font-weight:700;color:#c9d0cd;line-height:1.3">holdingtotal.obv.io/login</div>
  <div class="rod"><span>IMERSÃO ONLINE HOLDING TOTAL · 18 A 20/12</span></div>`;

const html = `<!doctype html><html><head><meta charset="utf-8"><style>${css}</style></head><body><div class="bg"></div>${esquerda}
  <div class="cel"><div class="scr">${login}${load('load1')}${s1}${load('load2')}${s2}${load('load3')}${home}</div></div></body></html>`;

const sleep = ms => new Promise(r => setTimeout(r, ms));
(async () => {
  const port = 9400 + Math.floor(Math.random() * 400); const prof = fs.mkdtempSync(path.join(os.tmpdir(), 'ch_'));
  const ch = spawn(chrome, ['--headless=new', '--disable-gpu', '--hide-scrollbars', `--remote-debugging-port=${port}`, `--user-data-dir=${prof}`, `--window-size=${W},${H}`, '--allow-file-access-from-files', 'about:blank'], { stdio: 'ignore' });
  let lista; for (let i = 0; i < 60; i++) { try { lista = await (await fetch(`http://127.0.0.1:${port}/json/list`)).json(); if (lista.find(x => x.type === 'page')) break; } catch (e) {} await sleep(250); }
  const ws = new WebSocket(lista.find(x => x.type === 'page').webSocketDebuggerUrl); await new Promise(r => ws.onopen = r);
  let id = 0; const pend = {}; ws.onmessage = e => { const m = JSON.parse(e.data); if (m.id && pend[m.id]) { pend[m.id](m); delete pend[m.id]; } };
  const cmd = (method, params = {}) => new Promise(r => { const i = ++id; pend[i] = r; ws.send(JSON.stringify({ id: i, method, params })); });
  await cmd('Page.enable'); await cmd('Emulation.setDeviceMetricsOverride', { width: W, height: H, deviceScaleFactor: 1, mobile: false });
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'ckg_')); const f = path.join(__dirname, '_checkin.html'); fs.writeFileSync(f, html);
  await cmd('Page.navigate', { url: 'file://' + f }); await sleep(1500);
  await cmd('Runtime.evaluate', { expression: 'document.fonts.ready.then(()=>1)', awaitPromise: true });
  const so = process.argv[3]; const n = Math.round(FPS * SEG);
  const quadros = so ? so.split(',').map(Number) : [...Array(n).keys()].map(k => k / FPS);
  for (let k = 0; k < quadros.length; k++) {
    await cmd('Runtime.evaluate', { expression: `document.getAnimations().forEach(a=>{a.pause();a.currentTime=${quadros[k] * 1000}})` });
    const s = await cmd('Page.captureScreenshot', { format: 'png' }); fs.writeFileSync(path.join(tmp, String(k).padStart(4, '0') + '.png'), Buffer.from(s.result.data, 'base64'));
  }
  if (so) { execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-i', path.join(tmp, '%04d.png'), '-vf', 'scale=540:-1,tile=4x' + Math.ceil(quadros.length / 4), '-frames:v', '1', saida]); }
  else {
    execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-framerate', String(FPS), '-i', path.join(tmp, '%04d.png'), '-vf', 'format=yuv420p', '-c:v', 'libx264', '-crf', '20', '-movflags', '+faststart', '-an', saida]);
    execFileSync('sips', ['-s', 'format', 'jpeg', '-s', 'formatOptions', '88', path.join(tmp, String(n - 1).padStart(4, '0') + '.png'), '--out', saida.replace(/\.mp4$/, '.jpg')], { stdio: 'ignore' });
  }
  fs.rmSync(tmp, { recursive: true, force: true }); fs.rmSync(f, { force: true }); ws.close(); ch.kill('SIGKILL'); console.log('ok', saida);
})().catch(e => { console.error(e); process.exit(1); });
