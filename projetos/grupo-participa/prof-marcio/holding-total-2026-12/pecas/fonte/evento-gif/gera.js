// tipo: script · atualizado: 2026-12-17
// GIFs da régua do evento HT34, versão 2 (pedido do Marcos 17/12 ~17h: "gostei muito, só não gostei do fundo; seja dinâmico, toda
// mensagem com GIF"). Fundo grafite limpo (molde aprovado do Instagram/met), título alinhado à esquerda no topo, um elemento diferente
// por peça (ingresso, agenda, conversa, contador, login, tela ao vivo, notificação, relógio, checklist), botão laranja, rodapé.
// Render rápido: Chrome headless por DevTools (pausa as animações em cada instante e tira o quadro), 15 qps, MP4 + JPG do último quadro.
// Uso: node gera.js <saida> <pecas.json> [ids...]
const fs = require('fs'), path = require('path'), { spawn, execFileSync } = require('child_process');
const [s0, pj, ...so] = process.argv.slice(2); const saida = path.resolve(s0); const P = JSON.parse(fs.readFileSync(pj, 'utf8'));
const chrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'; const FPS = 15, W = 1080, H = 1080;
const logo = 'file://' + path.join(__dirname, '..', 'ativ-gif', 'logo-ht.png');
const L = '#ff7a1a', V = '#2fd07f', RED = '#ff3b30';
const css = `*{margin:0;padding:0;box-sizing:border-box}html,body{width:${W}px;height:${H}px;overflow:hidden;font-family:Montserrat,sans-serif;color:#fff;background:#151817}
.bg{position:absolute;inset:0;background:radial-gradient(ellipse 120% 70% at 50% -10%,#2a302e 0,#1a1e1d 45%,#121514 100%)}
.o{color:${L}}.v{color:${V}}
.rod{position:absolute;left:64px;right:64px;bottom:38px;display:flex;justify-content:space-between;font-size:21px;letter-spacing:.14em;color:#8d9693;font-weight:700}
.h{position:absolute;left:64px;right:64px;top:64px;font-size:86px;font-weight:800;line-height:1.02;letter-spacing:-.035em}
.w{display:inline-block;opacity:0;transform:translateY(40px);filter:blur(10px);animation:sobe .6s cubic-bezier(.2,.9,.25,1) forwards}
.card{position:absolute;background:#232827;border:2px solid #2f3634;border-radius:28px;box-shadow:0 30px 80px rgba(0,0,0,.45)}
.btn{position:absolute;left:150px;right:150px;bottom:110px;background:${L};color:#111;text-align:center;font-size:40px;font-weight:800;border-radius:70px;padding:26px;opacity:0;box-shadow:0 14px 50px rgba(255,122,26,.35);animation:pop .55s forwards,pulsa 1.1s infinite}
@keyframes sobe{to{opacity:1;transform:none;filter:blur(0)}}
@keyframes pop{0%{transform:scale(.4);opacity:0}70%{transform:scale(1.06);opacity:1}100%{transform:scale(1);opacity:1}}
@keyframes pulsa{0%,100%{scale:1}50%{scale:1.04}}
@keyframes fade{from{opacity:0}to{opacity:1}}
@keyframes subir{from{opacity:0;transform:translateY(80px)}to{opacity:1;transform:none}}
@keyframes cair{from{opacity:0;transform:translateY(-120px) scale(.96)}to{opacity:1;transform:none}}
@keyframes wipe{from{clip-path:inset(0 100% 0 0)}to{clip-path:inset(0 0 0 0)}}
@keyframes traco{to{stroke-dashoffset:0}}
@keyframes carimbo{0%{opacity:0;transform:rotate(-14deg) scale(2.6)}60%{opacity:1;transform:rotate(-14deg) scale(.94)}100%{opacity:1;transform:rotate(-14deg) scale(1)}}
@keyframes ping{0%{box-shadow:0 0 0 0 rgba(255,59,48,.8)}100%{box-shadow:0 0 0 34px rgba(255,59,48,0)}}
@keyframes anel{0%{transform:scale(1);opacity:.9}100%{transform:scale(1.5);opacity:0}}
@keyframes barra{from{width:0}to{width:var(--w)}}
@keyframes digita{from{width:0}to{width:var(--w)}}
@keyframes cursor{50%{opacity:0}}
@keyframes rola{from{transform:translateY(0)}to{transform:translateY(var(--y))}}
@keyframes gira{to{transform:rotate(360deg)}}
@keyframes fala{0%,100%{border-color:#2fd07f}50%{border-color:rgba(47,208,127,.25)}}
@keyframes zoomin{from{transform:scale(1)}to{transform:scale(1.08)}}`;
// título em palavras que sobem; *palavra* = laranja
const tit = (t, d = .1, extra = '') => `<div class="h" style="${extra}">` + t.split(' ').map((w, k) => { const c = /^\*.*\*[.,!?:]?$/.test(w) || w.startsWith('*'); return `<span class="w" style="animation-delay:${(d + k * .07).toFixed(2)}s${c ? ';color:' + L : ''}">${w.replace(/\*/g, '')}</span>`; }).join(' ') + '</div>';
const rod = (d = .4, dir = '18 A 20/12 · AO VIVO') => `<div class="rod" style="opacity:0;animation:fade .6s ${d}s forwards"><span>IMERSÃO ONLINE HOLDING TOTAL</span><span>${dir}</span></div>`;
const btn = (t, d) => t ? `<div class="btn" style="animation-delay:${d}s,${d + .6}s">${t}</div>` : '';
const sub = (t, top, d) => t ? `<div style="position:absolute;left:64px;right:64px;top:${top}px;font-size:36px;font-weight:600;color:#c9d0cd;line-height:1.3;opacity:0;animation:subir .6s ${d}s forwards">${t}</div>` : '';
const chk = (d, s = 48, cor = V) => `<svg width="${s}" height="${s}" viewBox="0 0 56 56" style="flex:none"><circle cx="28" cy="28" r="25" fill="none" stroke="${cor}" stroke-width="5" stroke-dasharray="158" stroke-dashoffset="158" style="animation:traco .4s ${d}s forwards"/><path d="M16 29 l8 8 l16 -18" fill="none" stroke="${cor}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="40" stroke-dashoffset="40" style="animation:traco .3s ${d + .3}s forwards"/></svg>`;
const aovivoTag = (t = 'AO VIVO', cor = RED) => `<span style="display:inline-flex;white-space:nowrap;align-items:center;gap:12px;background:${cor};color:#fff;padding:8px 18px;border-radius:12px;font-size:26px;font-weight:800;letter-spacing:.06em"><span style="width:14px;height:14px;border-radius:50%;background:#fff"></span>${t}</span>`;
const top0 = p => (p.hTop || 0);
const cena = {
  // chamada de vídeo (estilo sala online): orador grande com borda de quem fala, participantes entrando, chat, barra de controles
  sala: p => { const F = 'file://' + (p.foto || ''); const tiles = p.tiles || ['AM','RC','JS','LP','MF','DB']; const cores = ['#3b6ea8','#8a4fb0','#2f8f6b','#b0563b','#a88a2f','#4f7fb0'];
    const chat = (p.chat || []).map(([n, t], k) => `<div style="background:#1f2524;border-radius:14px;padding:10px 14px;font-size:21px;opacity:0;animation:subir .45s ${2 + k * .7}s forwards"><b style="color:${L}">${n}</b><br>${t}</div>`).join('');
    const lado = p.chat ? `<div style="width:300px;background:#151918;border-left:2px solid #2a302e;padding:16px;display:flex;flex-direction:column;gap:12px"><div style="font-size:20px;font-weight:800;color:#8d9693;letter-spacing:.1em">CHAT DA TRANSMISSÃO</div>${chat}</div>`
      : `<div style="width:300px;display:grid;grid-template-columns:1fr 1fr;gap:10px;padding:12px">` + tiles.map((t, k) => `<div style="background:#1c2120;border-radius:14px;display:flex;align-items:center;justify-content:center;opacity:0;animation:pop .4s ${1.6 + k * .35}s forwards"><div style="width:74px;height:74px;border-radius:50%;background:${cores[k % 6]};display:flex;align-items:center;justify-content:center;font-size:28px;font-weight:800">${t}</div></div>`).join('') + `</div>`;
    return tit(p.titulo) + `<div class="card" style="left:60px;right:60px;top:${p.cTop || 290}px;height:${p.cH || 540}px;background:#0e1110;overflow:hidden;display:flex;flex-direction:column;opacity:0;animation:subir .6s .5s forwards">
      <div style="height:58px;background:#1a1f1e;display:flex;align-items:center;gap:14px;padding:0 20px"><span style="width:14px;height:14px;border-radius:50%;background:#ff5f57"></span><span style="width:14px;height:14px;border-radius:50%;background:#febc2e"></span><span style="width:14px;height:14px;border-radius:50%;background:#28c840"></span><span style="flex:1;text-align:center;font-size:22px;font-weight:700;color:#c9d0cd">Imersão Online Holding Total</span>${aovivoTag('AO VIVO')}</div>
      <div style="flex:1;display:flex"><div style="flex:1;position:relative;margin:12px;border-radius:18px;overflow:hidden;background:radial-gradient(ellipse at 50% 30%,#3a2a1c,#141716 70%);border:5px solid ${V};animation:fala 1s infinite">
        <img src="${F}" style="position:absolute;left:50%;top:${p.fT || 14}px;height:${p.fH2 || 700}px;transform:translateX(-50%)">
        <div style="position:absolute;left:14px;bottom:14px;background:rgba(0,0,0,.65);padding:6px 14px;border-radius:10px;font-size:22px;font-weight:700">🎙 Prof. Marcio</div></div>${lado}</div>
      <div style="height:64px;background:#1a1f1e;display:flex;align-items:center;justify-content:center;gap:34px;font-size:20px;color:#c9d0cd;font-weight:700"><span>🎤 Áudio</span><span>📹 Vídeo</span><span>💬 Chat</span><span>✋ Levantar a mão</span><span style="background:${RED};color:#fff;padding:6px 16px;border-radius:10px">Sair</span></div></div>`
    + btn(p.botao, p.bDelay || 3) + rod(); },
  // palco: auditório ao fundo, professor no palco, tag ao vivo
  palco: p => `<img src="file://${p.fundo}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:.55;animation:zoomin 6s linear forwards">
    <div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(18,21,20,.9) 0,rgba(18,21,20,.2) 45%,rgba(18,21,20,.95) 100%)"></div>
    <img src="file://${p.foto}" style="position:absolute;right:${p.fR || -60}px;bottom:0;height:${p.fH || 760}px;opacity:0;animation:subir .8s .6s forwards">`
    + tit(p.titulo, .1, 'right:420px') + `<div style="position:absolute;left:64px;top:${p.tagTop || 420}px;opacity:0;animation:pop .5s 1.4s forwards">${aovivoTag(p.tag || 'AO VIVO AGORA')}</div>`
    + sub(p.sub, p.sTop || 500, 1.8).replace('right:64px', 'right:440px') + btn(p.botao, 2.6).replace('left:150px;right:150px', 'left:64px;right:480px') + rod(),

  // ingresso com picote e carimbo (é amanhã, é hoje, isenção)
  ingresso: p => tit(p.titulo) + sub(p.sub, 64 + (p.hLinhas || 2) * 88 + 34, .8)
    + `<div class="card" style="left:90px;right:90px;top:${p.cTop || 400}px;height:330px;display:flex;overflow:visible;background:linear-gradient(120deg,#262c2a,#1f2423);opacity:0;animation:subir .7s 1s cubic-bezier(.2,.9,.3,1) forwards">
      <div style="width:250px;border-right:4px dashed #3a423f;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6px"><div style="font-size:24px;color:#8d9693;font-weight:700;letter-spacing:.12em">DEZ</div><div style="font-size:92px;font-weight:800;line-height:1">${p.dias || '18'}</div><div style="font-size:26px;font-weight:800;color:${L}">${p.hora || '10H'}</div></div>
      <div style="flex:1;padding:40px 44px;display:flex;flex-direction:column;justify-content:center;gap:14px"><div style="font-size:22px;letter-spacing:.16em;color:#8d9693;font-weight:700">INGRESSO</div><img src="${logo}" style="width:300px"><div style="font-size:30px;font-weight:700;color:#dfe5e2">${p.linha || '3 dias ao vivo · online'}</div><div style="font-size:26px;color:#8d9693">${p.nome || 'com o Prof. Marcio'}</div></div>
      <div style="position:absolute;right:26px;bottom:-34px;border:7px solid ${p.carCor || V};color:${p.carCor || V};font-size:${p.carFs || 40}px;font-weight:800;padding:10px 22px;border-radius:14px;letter-spacing:.04em;opacity:0;animation:carimbo .5s 2.4s cubic-bezier(.3,1.4,.5,1) forwards;background:rgba(18,21,20,.75)">${p.carimbo || 'CONFIRMADO'}</div></div>`
    + btn(p.botao, 3.2) + rod(),
  // agenda do dia: linhas com horário e check
  agenda: p => tit(p.titulo) + `<div class="card" style="left:80px;right:80px;top:${p.cTop || 300}px;padding:34px 40px;opacity:0;animation:subir .6s .7s forwards">
      <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:18px"><b style="font-size:28px;letter-spacing:.1em;color:${L}">${p.rotulo}</b><span style="font-size:24px;color:#8d9693;font-weight:700">${p.data || ''}</span></div>`
    + p.itens.map(([h, t], k) => `<div style="display:flex;align-items:center;gap:24px;padding:16px 0;border-top:2px solid #2f3634"><span style="width:110px;font-size:30px;font-weight:800;color:#8d9693;opacity:0;animation:fade .4s ${1.2 + k * .45}s forwards">${h}</span><span style="flex:1;font-size:34px;font-weight:700;clip-path:inset(0 100% 0 0);animation:wipe .5s ${1.25 + k * .45}s forwards">${t}</span>${chk(1.45 + k * .45, 44)}</div>`).join('')
    + `</div>` + btn(p.botao, 1.6 + p.itens.length * .45) + rod(),
  // conversa no WhatsApp: balões chegando um a um ([lado e|d, texto])
  conversa: p => tit(p.titulo) + `<div class="card" style="left:110px;right:110px;top:${p.cTop || 290}px;height:${p.cH || 520}px;background:#0f1a17;overflow:hidden;opacity:0;animation:subir .6s .6s forwards">
      <div style="height:84px;background:#1d2b27;display:flex;align-items:center;gap:18px;padding:0 28px"><div style="width:52px;height:52px;border-radius:50%;background:${L};display:flex;align-items:center;justify-content:center;font-weight:800;font-size:22px;color:#111">${p.ini || 'HT'}</div><div><div style="font-size:26px;font-weight:700">${p.contato || 'Imersão Holding Total'}</div><div style="font-size:20px;color:#8d9693">${p.status || 'online'}</div></div></div>
      <div style="padding:24px 26px;display:flex;flex-direction:column;gap:16px">`
    + p.msgs.map(([l, t], k) => `<div style="align-self:${l === 'd' ? 'flex-end' : 'flex-start'};max-width:78%;background:${l === 'd' ? '#005c4b' : '#202c33'};border-radius:20px;padding:16px 22px;font-size:29px;line-height:1.3;opacity:0;animation:subir .45s ${1.1 + k * .8}s cubic-bezier(.2,.9,.3,1) forwards">${t}</div>`).join('')
    + `</div></div>` + btn(p.botao, 1.4 + p.msgs.length * .8) + rod(),
  // contador: número que roda + barras comparando
  contador: p => tit(p.titulo) + `<div style="position:absolute;left:64px;right:64px;top:${p.nTop || 300}px;display:flex;gap:40px;align-items:flex-end;justify-content:center">`
    + p.barras.map(([rot, v, max, cor], k) => `<div style="width:260px;display:flex;flex-direction:column;align-items:center;gap:16px"><div style="height:${p.bH || 70}px;overflow:hidden;font-size:${p.nFs || 64}px;font-weight:800;line-height:${p.bH || 70}px;color:${cor}"><div style="--y:-${(p.bH || 70) * v.length - (p.bH || 70)}px;animation:rola 1.4s ${1 + k * .5}s cubic-bezier(.6,0,.2,1) forwards">${v.map(x => `<div>${x}</div>`).join('')}</div></div>
      <div style="width:200px;height:${p.alt || 300}px;background:#232827;border-radius:20px;position:relative;overflow:hidden"><div style="position:absolute;left:0;right:0;bottom:0;background:${cor};height:0;animation:sobeB 1.4s ${1 + k * .5}s cubic-bezier(.6,0,.2,1) forwards;--hh:${Math.round(max * 100)}%"></div></div><div style="font-size:28px;font-weight:700;color:#c9d0cd;text-align:center">${rot}</div></div>`).join('')
    + `</div><style>@keyframes sobeB{to{height:var(--hh)}}</style>` + sub(p.sub, p.sTop || 760, 2.6) + btn(p.botao, 3) + rod(),
  // celular com o login do Óbvio: e-mail digitando, senha, entrar, check
  login: p => tit(p.titulo) + `<div style="position:absolute;left:330px;top:${p.cTop || 270}px;width:420px;height:640px;border-radius:52px;background:#0d0f0f;border:10px solid #2f3634;padding:40px 30px;opacity:0;animation:subir .6s .6s forwards;box-shadow:0 30px 80px rgba(0,0,0,.5)">
      <img src="${logo}" style="width:250px;display:block;margin:10px auto 30px">
      <div style="font-size:18px;color:#8d9693;margin-bottom:8px;font-weight:700">E-MAIL DA SUA COMPRA</div><div style="height:62px;border:2px solid #2f3634;border-radius:14px;padding:0 16px;display:flex;align-items:center;font-size:22px;overflow:hidden"><span style="display:inline-block;overflow:hidden;white-space:nowrap;--w:290px;width:0;animation:digita 1.2s 1.2s steps(22) forwards">voce@seuemail.com.br</span></div>
      <div style="font-size:18px;color:#8d9693;margin:20px 0 8px;font-weight:700">SENHA DO PRIMEIRO ACESSO</div><div style="height:62px;border:2px solid ${L};border-radius:14px;padding:0 16px;display:flex;align-items:center;font-size:26px;font-weight:800;letter-spacing:.12em;color:${L}"><span style="display:inline-block;overflow:hidden;white-space:nowrap;--w:170px;width:0;animation:digita .8s 2.5s steps(8) forwards">12345678</span></div>
      <div style="margin-top:30px;height:66px;border-radius:16px;background:${L};color:#111;font-weight:800;font-size:26px;display:flex;align-items:center;justify-content:center;opacity:0;animation:pop .4s 3.4s forwards">ENTRAR</div>
      <div style="position:absolute;inset:0;border-radius:42px;background:rgba(13,15,15,.92);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:20px;opacity:0;animation:fade .35s 4.1s forwards">${chk(4.2, 130)}<div style="font-size:34px;font-weight:800">Check-in feito</div><div style="font-size:22px;color:#8d9693">Sua entrada está liberada</div></div></div>`
    + btn(p.botao, 4.6) + rod(),
  // tela da transmissão: player com tag AO VIVO, slide do tema, barra correndo
  tela: p => tit(p.titulo || 'Agora, *ao vivo*', .1) + `<div class="card" style="left:70px;right:70px;top:${p.cTop || 250}px;height:470px;overflow:hidden;background:#0c0e0e;opacity:0;animation:subir .6s .5s forwards">
      <div style="position:absolute;left:28px;top:26px">${aovivoTag('AO VIVO · ' + p.dia)}</div>
      <div style="position:absolute;left:0;right:0;top:100px;bottom:70px;display:flex;flex-direction:column;align-items:center;justify-content:center;padding:0 60px;text-align:center">
        <div style="font-size:${p.fs || 64}px;font-weight:800;line-height:1.08;letter-spacing:-.03em;clip-path:inset(0 100% 0 0);animation:wipe .8s 1.1s cubic-bezier(.6,0,.2,1) forwards">${p.tema}</div>
        <svg width="360" height="8" style="margin:26px 0"><line x1="0" y1="4" x2="360" y2="4" stroke="${L}" stroke-width="6" stroke-dasharray="360" stroke-dashoffset="360" style="animation:traco .6s 1.9s forwards"/></svg>
        <div style="font-size:32px;color:#c9d0cd;font-weight:600;opacity:0;animation:fade .6s 2.3s forwards">${p.sub}</div></div>
      <div style="position:absolute;left:28px;right:28px;bottom:26px;height:8px;background:#2f3634;border-radius:8px"><div style="height:8px;background:${RED};border-radius:8px;--w:${p.prog || 46}%;width:0;animation:barra 5s .6s linear forwards"></div></div></div>`
    + sub(p.texto, (p.cTop || 250) + 500, 2.6) + btn(p.botao || 'ENTRE AGORA', 3.1) + rod(),
  // notificações caindo na tela de bloqueio
  notif: p => tit(p.titulo) + `<div style="position:absolute;left:150px;right:150px;top:${p.cTop || 300}px;display:flex;flex-direction:column;gap:22px">`
    + `<div style="text-align:center;font-size:120px;font-weight:300;letter-spacing:-.02em;opacity:0;animation:fade .6s .5s forwards">${p.hora}</div>`
    + p.notifs.map(([app, t, s], k) => `<div style="background:rgba(60,68,66,.85);border-radius:30px;padding:24px 28px;display:flex;gap:20px;align-items:flex-start;opacity:0;animation:cair .5s ${1 + k * .7}s cubic-bezier(.2,.9,.3,1.2) forwards"><div style="width:62px;height:62px;border-radius:16px;background:${k === 0 ? RED : L};flex:none;display:flex;align-items:center;justify-content:center"><span style="width:20px;height:20px;border-radius:50%;background:#fff;${k === 0 ? 'animation:ping 1s infinite' : ''}"></span></div><div style="flex:1"><div style="display:flex;justify-content:space-between;font-size:21px;color:#c9d0cd;font-weight:700;letter-spacing:.04em"><span>${app}</span><span>agora</span></div><div style="font-size:30px;font-weight:800;margin-top:6px;line-height:1.2">${t}</div>${s ? `<div style="font-size:25px;color:#c9d0cd;margin-top:4px">${s}</div>` : ''}</div></div>`).join('')
    + `</div>` + btn(p.botao || 'ENTRE AGORA', 1.6 + p.notifs.length * .7) + rod(),
  // ao vivo: logo dentro do anel vermelho pulsando
  aovivo: p => `<div style="position:absolute;left:0;right:0;top:${p.aTop || 120}px;display:flex;justify-content:center"><div style="position:relative;width:330px;height:330px;opacity:0;animation:pop .6s .1s forwards">
      ${[0, .6, 1.2].map(d => `<div style="position:absolute;inset:0;border-radius:50%;border:8px solid ${p.cor || RED};animation:anel 1.8s ${d}s infinite"></div>`).join('')}
      <div style="position:absolute;inset:0;border-radius:50%;border:10px solid ${p.cor || RED};background:#1d2221;display:flex;align-items:center;justify-content:center"><img src="${logo}" style="width:230px"></div>
      <div style="position:absolute;left:50%;bottom:-26px;transform:translateX(-50%)">${aovivoTag(p.tag || 'AO VIVO', p.cor || RED)}</div></div></div>`
    + `<div style="position:absolute;left:64px;right:64px;top:${(p.aTop || 120) + 400}px;text-align:center;font-size:${p.fs || 110}px;font-weight:800;letter-spacing:-.04em;line-height:1;opacity:0;animation:subir .6s .8s forwards">${p.grande}</div>`
    + `<div style="position:absolute;left:64px;right:64px;top:${(p.aTop || 120) + 400 + (p.fs || 110) + 26}px;text-align:center;font-size:38px;font-weight:600;color:#c9d0cd;line-height:1.25;opacity:0;animation:subir .6s 1.3s forwards">${p.sub}</div>`
    + btn(p.botao, 2) + rod(),
  // relógio (pausa / volta): anel fechando e hora
  relogio: p => tit(p.titulo) + `<svg style="position:absolute;left:340px;top:${p.cTop || 330}px" width="400" height="400" viewBox="0 0 400 400"><circle cx="200" cy="200" r="180" fill="none" stroke="#2a302e" stroke-width="16"/><circle cx="200" cy="200" r="180" fill="none" stroke="${p.cor || L}" stroke-width="16" stroke-linecap="round" stroke-dasharray="1131" stroke-dashoffset="1131" transform="rotate(-90 200 200)" style="animation:traco 2.4s .6s cubic-bezier(.4,0,.2,1) forwards"/>
      <line x1="200" y1="200" x2="200" y2="70" stroke="#fff" stroke-width="10" stroke-linecap="round" style="transform-origin:200px 200px;animation:gira 2.4s .6s cubic-bezier(.4,0,.2,1) forwards"/><circle cx="200" cy="200" r="14" fill="${p.cor || L}"/></svg>`
    + `<div style="position:absolute;left:64px;right:64px;top:${(p.cTop || 330) + 440}px;text-align:center;font-size:40px;font-weight:700;color:#c9d0cd;opacity:0;animation:subir .6s 2.4s forwards">${p.sub}</div>` + btn(p.botao, 2.8) + rod(),
  // encerramento: checklist do dia todo marcado
  fim: p => tit(p.titulo) + `<div class="card" style="left:90px;right:90px;top:${p.cTop || 300}px;padding:30px 40px;opacity:0;animation:subir .6s .6s forwards">`
    + p.itens.map((t, k) => `<div style="display:flex;align-items:center;gap:24px;padding:14px 0;${k ? 'border-top:2px solid #2f3634' : ''}">${chk(1 + k * .3, 46)}<span style="font-size:32px;font-weight:700;opacity:0;animation:fade .3s ${1.1 + k * .3}s forwards">${t}</span></div>`).join('')
    + `</div>` + sub(p.sub, p.sTop || 860, 1.4 + p.itens.length * .3) + rod(),
};
Object.assign(cena, require('./cenas_d2.js')({ tit, btn, rod, sub, chk, aovivoTag, logo, L, V, RED }));
Object.assign(cena, require('./cenas_pitch.js')({ tit, btn, rod, sub, chk, L, V }));
const sleep = ms => new Promise(r => setTimeout(r, ms));
async function main() {
  fs.mkdirSync(saida, { recursive: true });
  const port = 9400 + Math.floor(Math.random() * 400); const prof = fs.mkdtempSync(path.join(require('os').tmpdir(), 'ch_'));
  const ch = spawn(chrome, ['--headless=new', '--disable-gpu', '--hide-scrollbars', `--remote-debugging-port=${port}`, `--user-data-dir=${prof}`, `--window-size=${W},${H}`, '--allow-file-access-from-files', 'about:blank'], { stdio: 'ignore' });
  let lista; for (let i = 0; i < 240; i++) { try { lista = await (await fetch(`http://127.0.0.1:${port}/json/list`)).json(); if (lista.find(x => x.type === 'page')) break; } catch (e) {} await sleep(250); }
  const ws = new WebSocket(lista.find(x => x.type === 'page').webSocketDebuggerUrl); await new Promise(r => ws.onopen = r);
  let id = 0; const pend = {}; ws.onmessage = e => { const m = JSON.parse(e.data); if (m.id && pend[m.id]) { pend[m.id](m); delete pend[m.id]; } };
  const cmd = (method, params = {}) => new Promise(r => { const i = ++id; pend[i] = r; ws.send(JSON.stringify({ id: i, method, params })); });
  await cmd('Page.enable'); await cmd('Emulation.setDeviceMetricsOverride', { width: W, height: H, deviceScaleFactor: 1, mobile: false });
  for (const [pid, p] of Object.entries(P)) {
    if (so.length && !so.includes(pid)) continue;
    if (!cena[p.cena]) { console.log('pula', pid, '(arte própria: ' + (p.fonte || p.cena) + ')'); continue; }
    const tmp = fs.mkdtempSync(path.join(saida, pid + '_')); const n = Math.round(FPS * (p.seg || 6));
    const f = path.join(tmp, 'p.html'); fs.writeFileSync(f, `<!doctype html><html><head><meta charset="utf-8"><style>${css}</style></head><body><div class="bg"></div>${cena[p.cena](p)}</body></html>`);
    await cmd('Page.navigate', { url: 'file://' + f }); await sleep(900);
    await cmd('Runtime.evaluate', { expression: 'document.fonts.ready.then(()=>1)', awaitPromise: true });
    for (let k = 0; k < n; k++) {
      const t = k * 1000 / FPS;
      await cmd('Runtime.evaluate', { expression: `document.getAnimations().forEach(a=>{a.pause();a.currentTime=${t}})` });
      const s = await cmd('Page.captureScreenshot', { format: 'png' }); fs.writeFileSync(path.join(tmp, String(k).padStart(3, '0') + '.png'), Buffer.from(s.result.data, 'base64'));
    }
    execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-framerate', String(FPS), '-i', path.join(tmp, '%03d.png'), '-vf', 'format=yuv420p', '-c:v', 'libx264', '-crf', '20', '-movflags', '+faststart', '-an', path.join(saida, pid + '.mp4')]);
    execFileSync('sips', ['-s', 'format', 'jpeg', '-s', 'formatOptions', '88', path.join(tmp, String(n - 1).padStart(3, '0') + '.png'), '--out', path.join(saida, pid + '.jpg')], { stdio: 'ignore' });
    fs.rmSync(tmp, { recursive: true, force: true }); console.log(pid);
  }
  ws.close(); ch.kill('SIGKILL');
}
main().catch(e => { console.error(e); process.exit(1); });
