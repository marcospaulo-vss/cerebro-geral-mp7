// tipo: script · atualizado: 2026-12-10
// GIFs do Dia 4 do sem-07 (nova oportunidade). Pedido do MP (10/12): "o GIF está tudo a mesma coisa, bora diferenciar".
// Um modelo por horário (padrão aprovado em 08/12, gerador do ALP gif-dia2): calendário, enquete, dúvidas chegando, cartas, encaminhar,
// notificação do YouTube, contagem, avatar ao vivo, barra, chat da live, agradecimento. Foto parada, só texto e elementos se mexem.
// Uso: node gera.js <saida> [ids...]  →  sem_07_n4_<id>.mp4 (1080x1350, 12 qps, 4 s) e .jpg
const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const [saida, ...so] = process.argv.slice(2); const H = __dirname;
const R = path.resolve(H, '../../../../');  // sem-07-2026-12
const FOT = path.resolve(R, '../referencias/fotos'), MAR = path.join(R, 'painel/marca');
const chrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const FPS = 12, SEG = 4;
const base = `@font-face{font-family:N;src:url(neuetra-400.woff2);font-weight:400}@font-face{font-family:N;src:url(neuetra-500.woff2);font-weight:500}
@font-face{font-family:N;src:url(neuetra-700.woff2);font-weight:700 900}
*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1350px;overflow:hidden;font-family:N,sans-serif;color:#fff;background:#141c26;position:relative}
.o{color:#ee7d31}.se{font-family:"Instrument Serif",serif;font-style:italic;font-weight:400}
.logo{position:absolute;width:86px;height:86px;background:url(sem-simbolo.svg) center/contain no-repeat;filter:brightness(0) invert(1)}
.rod{position:absolute;bottom:46px;font-size:24px;line-height:1.15;letter-spacing:.04em}.rod b{font-weight:700}
@keyframes in{from{opacity:0;transform:translateY(40px)}to{opacity:1;transform:none}}@keyframes pop{0%{transform:scale(.3);opacity:0}70%{transform:scale(1.1);opacity:1}100%{transform:scale(1);opacity:1}}
@keyframes pulsa{0%,100%{opacity:1}50%{opacity:.25}}@keyframes brilho{from{transform:translateX(-150%) skewX(-20deg)}to{transform:translateX(1200%) skewX(-20deg)}}
.an{opacity:0;animation:in .6s ease-out forwards}`;
const rod = (c = '#fff') => `<div class="rod" style="left:60px;color:${c}"><b>ELAINE</b><br>MONTENEGRO</div><div class="rod" style="right:60px;text-align:right;color:${c}"><b>ESTRUTURAÇÃO</b><br>PATRIMONIAL DA FAMÍLIA</div>`;
const av = (s, f = 'f2.jpg', x = '') => `<div style="width:${s}px;height:${s}px;border-radius:50%;background:url(${f}) center 18%/140%;flex:none;${x}"></div>`;
const P = {
// 11h57 · calendário: a página vira para HOJE, carimbo "nova oportunidade"
sem_07_n4_g068: `<style>body{background:#f3efe8;color:#141c26}.cal{position:absolute;left:170px;top:170px;width:740px;height:700px;background:#fff;border-radius:34px;box-shadow:0 30px 70px rgba(20,28,38,.25);overflow:hidden;text-align:center}
.cal .top{background:#ee7d31;color:#fff;font-weight:700;font-size:44px;letter-spacing:.18em;padding:34px}.cal .d{font-size:330px;font-weight:900;line-height:1;margin-top:20px}.cal .w{font-size:46px;font-weight:700;letter-spacing:.14em;color:#3c4550}
.fl{position:absolute;left:170px;top:170px;width:740px;height:700px;background:#fff;border-radius:34px;text-align:center;transform-origin:top;animation:vira .8s .5s ease-in forwards;box-shadow:0 10px 30px rgba(0,0,0,.15)}
.fl .top{background:#3c4550;color:#fff;font-weight:700;font-size:44px;letter-spacing:.18em;padding:34px;border-radius:34px 34px 0 0}.fl .d{font-size:330px;font-weight:900;line-height:1;margin-top:20px;color:#9aa}
@keyframes vira{to{transform:perspective(1400px) rotateX(-100deg);opacity:0}}
.st{position:absolute;left:520px;top:690px;transform:rotate(-12deg) scale(3);opacity:0;border:8px solid #ee7d31;color:#ee7d31;font-weight:900;font-size:40px;letter-spacing:.08em;padding:14px 26px;border-radius:14px;background:#fff;white-space:nowrap;left:440px;animation:carimbo .35s 1.6s ease-in forwards}
@keyframes carimbo{to{transform:rotate(-12deg) scale(1);opacity:1}}
.t{position:absolute;left:60px;right:60px;top:960px;text-align:center;font-size:62px;font-weight:700;line-height:1.1}</style>
<div class="cal"><div class="top">DEZEMBRO · 19H30</div><div class="d">10</div><div class="w">QUINTA · HOJE</div></div>
<div class="fl"><div class="top">DEZEMBRO</div><div class="d">09</div></div>
<div class="st">NOVA OPORTUNIDADE</div>
<div class="t an" style="animation-delay:2.2s">Não assistiu ontem? <span class="se o">Assista hoje.</span><br>Assistiu? <span class="se o">Traga a sua dúvida.</span></div>${rod('#141c26')}`,
// 12h27 · enquete: cartão de enquete do WhatsApp com barras enchendo
sem_07_n4_g069: `<style>body{background:#ee7d31}.h{position:absolute;left:60px;right:60px;top:110px;font-size:110px;font-weight:900;line-height:.95;letter-spacing:-.02em}
.pl{position:absolute;left:60px;right:60px;top:430px;background:#fff;color:#111b21;border-radius:30px;padding:40px 44px;box-shadow:0 30px 70px rgba(0,0,0,.25)}
.pl small{display:block;color:#667781;font-size:26px;font-weight:700;letter-spacing:.06em}.pl .q{font-size:44px;font-weight:700;margin:10px 0 24px}
.op{margin-top:22px;font-size:34px;font-weight:500}.op .b{height:14px;background:#e9edef;border-radius:8px;margin-top:10px;overflow:hidden}.op .b i{display:block;height:100%;width:0;background:#00a884;border-radius:8px;animation:enche 1.6s ease-out forwards}
@keyframes enche{to{width:var(--w)}}.op .ck{display:inline-block;width:34px;height:34px;border-radius:50%;border:3px solid #8696a0;vertical-align:-6px;margin-right:14px}
.ok{position:absolute;left:60px;right:60px;top:1080px;text-align:center;font-size:52px;font-weight:700;color:#141c26}</style>
<div class="h an">Você assistiu<br>ontem?</div>
<div class="pl an" style="animation-delay:.3s"><small>📊 ENQUETE</small><div class="q">Você assistiu à noite de ontem?</div>
<div class="op"><span class="ck"></span>Assisti inteira<div class="b"><i style="--w:62%;animation-delay:1s"></i></div></div>
<div class="op"><span class="ck"></span>Assisti uma parte<div class="b"><i style="--w:44%;animation-delay:1.2s"></i></div></div>
<div class="op"><span class="ck"></span>Não consegui assistir<div class="b"><i style="--w:78%;animation-delay:1.4s"></i></div></div>
<div class="op"><span class="ck"></span>Vou assistir hoje, 19h30<div class="b"><i style="--w:55%;animation-delay:1.6s"></i></div></div></div>
<div class="ok an" style="animation-delay:2.6s">Vote aqui embaixo 👇</div>${rod('#141c26')}`,
// 14h27 · dúvidas chegando (post-its) e o grande "?"
sem_07_n4_g070: `<style>.q{position:absolute;right:10px;top:330px;font-family:"Instrument Serif",serif;font-size:620px;line-height:1;color:#ee7d31;opacity:.18;animation:pop .7s .1s both}
.h{position:absolute;left:60px;right:60px;top:140px;font-size:96px;font-weight:900;line-height:1;letter-spacing:-.02em}
.pi{position:absolute;width:440px;background:#f3efe8;color:#141c26;padding:30px 32px;font-size:36px;font-weight:700;line-height:1.15;border-radius:6px;box-shadow:0 18px 40px rgba(0,0,0,.45);opacity:0;animation:cola .45s ease-out forwards}
.pi small{display:block;color:#ee7d31;font-size:24px;letter-spacing:.12em;margin-bottom:8px}@keyframes cola{0%{opacity:0;transform:scale(1.4) rotate(var(--r))}100%{opacity:1;transform:scale(1) rotate(var(--r))}}
.c{position:absolute;left:60px;right:60px;top:1120px;font-size:48px;font-weight:700}</style>
<div class="q">?</div><div class="h an">Ficou com dúvida?<br><span class="se o">Hoje é o dia.</span></div>
<div class="pi" style="left:60px;top:470px;--r:-4deg;animation-delay:.8s"><small>DÚVIDA</small>Meu patrimônio é pequeno. Serve?</div>
<div class="pi" style="left:560px;top:520px;--r:3deg;animation-delay:1.3s"><small>DÚVIDA</small>Tenho imóvel em outro estado.</div>
<div class="pi" style="left:90px;top:800px;--r:2deg;animation-delay:1.8s"><small>DÚVIDA</small>Já fiz testamento. E agora?</div>
<div class="pi" style="left:580px;top:830px;--r:-3deg;animation-delay:2.3s"><small>DÚVIDA</small>A família ainda não sabe.</div>
<div class="c an" style="animation-delay:2.8s">Hoje, 19h30 · <span class="o">traga a sua.</span></div>${rod()}`,
// 15h57 · enquete: cartas viradas, uma é escolhida
sem_07_n4_g071: `<style>body{background:#1d232b}.h{position:absolute;left:60px;right:60px;top:110px;text-align:center;font-size:100px;font-weight:900;line-height:1}
.cd{position:absolute;top:470px;width:300px;height:430px;border-radius:24px;background:#f3efe8;color:#141c26;padding:34px 28px;font-size:38px;font-weight:700;line-height:1.15;box-shadow:0 20px 50px rgba(0,0,0,.5);opacity:0;animation:da .5s ease-out forwards}
.cd b{display:block;font-size:90px;color:#ee7d31;line-height:1;margin-bottom:20px}@keyframes da{from{opacity:0;transform:translateY(200px) rotate(var(--r))}to{opacity:1;transform:rotate(var(--r))}}
.sel{animation:da .5s ease-out forwards,esc .5s 2.2s ease-out forwards}@keyframes esc{to{transform:translateY(-50px) rotate(0) scale(1.08);background:#ee7d31;color:#fff}}
.c{position:absolute;left:60px;right:60px;top:1050px;text-align:center;font-size:50px;font-weight:700}</style>
<div class="h an">Qual é a<br><span class="se o">sua dúvida?</span></div>
<div class="cd" style="left:40px;--r:-8deg;animation-delay:.6s"><b>1</b>Patrimônio pequeno serve?</div>
<div class="cd sel" style="left:390px;--r:0deg;animation-delay:.9s"><b>2</b>Imóvel em outro estado</div>
<div class="cd" style="left:740px;--r:8deg;animation-delay:1.2s"><b>3</b>Já fiz testamento</div>
<div class="c an" style="animation-delay:2.6s">Vote aqui embaixo 👇 · hoje, 19h30</div>${rod()}`,
// 16h57 · encaminhar: tela de encaminhar do WhatsApp com contatos marcados
sem_07_n4_g072: `<style>body{background:#0b141a}.top{position:absolute;left:0;right:0;top:0;height:150px;background:#1f2c34;display:flex;align-items:center;padding:0 50px;font-size:42px;font-weight:700}
.h{position:absolute;left:60px;right:60px;top:200px;font-size:76px;font-weight:900;line-height:1.02}
.ct{position:absolute;left:60px;right:60px;height:130px;display:flex;align-items:center;gap:30px;font-size:44px;font-weight:500;border-bottom:1px solid #22313b;opacity:0;animation:in .4s ease-out forwards}
.ct .a{width:96px;height:96px;border-radius:50%;background:#3c4550;display:flex;align-items:center;justify-content:center;font-size:48px}.ct .k{margin-left:auto;width:56px;height:56px;border-radius:50%;border:4px solid #8696a0;position:relative}
.ct .k:after{content:"✓";position:absolute;inset:-4px;border-radius:50%;background:#00a884;color:#0b141a;font-size:38px;font-weight:900;display:flex;align-items:center;justify-content:center;transform:scale(0);animation:pop .35s forwards;animation-delay:inherit}
.env{position:absolute;right:60px;top:1040px;width:150px;height:150px;border-radius:50%;background:#00a884;color:#0b141a;font-size:80px;display:flex;align-items:center;justify-content:center;opacity:0;animation:pop .5s 2.9s forwards}
.c{position:absolute;left:60px;top:1070px;font-size:44px;font-weight:700;width:760px}</style>
<div class="top">← Encaminhar para…</div>
<div class="h an">Alguém da sua família <span class="o">não conseguiu assistir?</span></div>
<div class="ct" style="top:460px;animation-delay:.6s"><div class="a">❤️</div>Meu marido / minha esposa<div class="k" style="animation-delay:1.3s"></div></div>
<div class="ct" style="top:600px;animation-delay:.9s"><div class="a">👧</div>Filhos<div class="k" style="animation-delay:1.8s"></div></div>
<div class="ct" style="top:740px;animation-delay:1.2s"><div class="a">👵</div>Pai e mãe<div class="k" style="animation-delay:2.3s"></div></div>
<div class="c an" style="animation-delay:2.7s">Hoje, 19h30, <span class="o">assistam juntos.</span></div><div class="env">➤</div>`,
// 18h27 · notificação do YouTube com sino
sem_07_n4_g073: `<style>.bg{position:absolute;inset:-40px;background:url(f3.jpg) center 20%/cover;filter:blur(14px) brightness(.35)}
.nt{position:absolute;left:60px;right:60px;top:-260px;background:#fff;color:#111;border-radius:34px;padding:34px 36px;display:flex;gap:28px;box-shadow:0 20px 60px rgba(0,0,0,.5);animation:desce .7s .3s cubic-bezier(.2,1.3,.4,1) forwards}
@keyframes desce{to{top:150px}}.l1{display:flex;justify-content:space-between;color:#666;font-size:26px;font-weight:700}.l1 span{color:#E0262B}
.l2{font-size:38px;font-weight:700;margin-top:8px;line-height:1.1}.l3{font-size:30px;margin-top:8px;color:#333;line-height:1.25}
.sino{display:inline-block;animation:sino .5s 1.1s 4 ease-in-out}@keyframes sino{0%,100%{transform:rotate(0)}25%{transform:rotate(-22deg)}75%{transform:rotate(22deg)}}
.big{position:absolute;left:60px;right:60px;top:620px;font-size:150px;font-weight:900;line-height:.92;letter-spacing:-.03em}
.sub{position:absolute;left:60px;right:60px;top:960px;font-size:50px;font-weight:500;line-height:1.2}</style>
<div class="bg"></div>
<div class="nt">${av(120, 'f2.jpg')}<div style="flex:1"><div class="l1"><span><span class="sino">🔔</span> YouTube · lembrete</span>agora</div><div class="l2">Dra. Elaine Montenegro vai entrar ao vivo</div><div class="l3">Hoje, 19h30: a nova oportunidade</div></div></div>
<div class="big an" style="animation-delay:1.3s">Daqui<br><span class="o">a pouco.</span></div>
<div class="sub an" style="animation-delay:2s">Papel e caneta na mão. <span class="se o">E a sua dúvida anotada.</span></div>${rod()}`,
// 18h57 · contagem regressiva grande, placa "A SALA ESTÁ ABERTA"
sem_07_n4_g074: `<style>body{background:radial-gradient(circle at 50% 40%,#2a3442,#141c26 65%)}.pl{position:absolute;left:50%;top:140px;transform:translateX(-50%) rotate(-3deg);background:#ee7d31;color:#141c26;font-weight:900;font-size:54px;letter-spacing:.1em;padding:22px 46px;border-radius:16px;white-space:nowrap;animation:balanca 1.2s ease-in-out infinite alternate}
@keyframes balanca{from{transform:translateX(-50%) rotate(-3deg)}to{transform:translateX(-50%) rotate(3deg)}}
.lb{position:absolute;left:0;right:0;top:380px;text-align:center;font-size:40px;font-weight:700;letter-spacing:.2em;color:#9aa6b2}
.cd{position:absolute;left:0;right:0;top:460px;text-align:center;font-size:190px;font-weight:900;letter-spacing:-.02em;font-variant-numeric:tabular-nums}
.un{position:absolute;left:0;right:0;top:690px;display:flex;justify-content:center;gap:230px;font-size:30px;font-weight:700;color:#9aa6b2;letter-spacing:.14em}
.t{position:absolute;left:60px;right:60px;top:880px;text-align:center;font-size:64px;font-weight:700;line-height:1.1}</style>
<div class="pl">A SALA ESTÁ ABERTA</div><div class="lb">COMEÇA EM</div><div class="cd" id="cd">00:33:00</div><div class="un"><span>H</span><span>MIN</span><span>S</span></div>
<div class="t an" style="animation-delay:1s">Hoje, 19h30.<br><span class="se o">Traga a sua dúvida.</span></div>${rod()}
<script>window.quadro=t=>{const v=1980-Math.floor(t/250);const m=Math.floor(v/60),x=v%60;document.getElementById('cd').textContent='00:'+String(m).padStart(2,'0')+':'+String(x).padStart(2,'0')}</script>`,
// 19h27 · avatar de live com anel vermelho
sem_07_n4_g076: `<style>.bg{position:absolute;inset:-40px;background:url(f3.jpg) center 20%/cover;filter:blur(18px) brightness(.28)}
.av{position:absolute;left:240px;top:150px;width:600px;height:600px;border-radius:50%;background:url(f2.jpg) center 15%/135%;border:14px solid #141c26}
.a1,.a2{position:absolute;left:216px;top:126px;width:648px;height:648px;border-radius:50%;border:12px solid #E0262B}
.a2{animation:onda 1.3s infinite ease-out}@keyframes onda{from{transform:scale(1);opacity:.9}to{transform:scale(1.22);opacity:0}}
.tag{position:absolute;left:50%;top:722px;transform:translateX(-50%);background:#E0262B;font-weight:900;font-size:46px;letter-spacing:.1em;padding:10px 34px;border-radius:12px;border:6px solid #141c26}
.big{position:absolute;left:60px;right:60px;top:860px;text-align:center;font-size:120px;font-weight:900;line-height:.95;letter-spacing:-.03em}
.sub{position:absolute;left:60px;right:60px;top:1130px;text-align:center;font-size:42px;font-weight:700}</style>
<div class="bg"></div><div class="a2"></div><div class="a1"></div><div class="av"></div><div class="tag">AO VIVO</div>
<div class="big an" style="animation-delay:.4s">Começou.<br><span class="se o">Estou ao vivo.</span></div><div class="sub an" style="animation-delay:1.2s">Escreva CHEGUEI no chat ›</div>`,
// 19h57 · barra "ainda dá tempo"
sem_07_n4_g077: `<style>body{background:#f3efe8;color:#141c26}.big{position:absolute;left:60px;right:60px;top:130px;font-size:170px;font-weight:900;line-height:.88;letter-spacing:-.04em}
.box{position:absolute;left:60px;right:60px;top:620px;background:#141c26;color:#fff;border-radius:24px;padding:44px}
.box small{font-weight:700;font-size:28px;letter-spacing:.14em}.box small i{display:inline-block;width:18px;height:18px;border-radius:50%;background:#E0262B;margin-right:12px;animation:pulsa 1s infinite}
.bar{margin-top:30px;height:34px;background:#2a3442;border-radius:20px;overflow:hidden}.bar b{display:block;height:100%;width:0;background:#ee7d31;border-radius:20px;animation:enche 2.2s .6s ease-out forwards}@keyframes enche{to{width:30%}}
.mk{display:flex;justify-content:space-between;margin-top:16px;font-size:26px;color:#9aa6b2}.tx{margin-top:34px;font-size:46px;font-weight:700;line-height:1.15}
.c{position:absolute;left:60px;right:60px;top:1100px;font-size:50px;font-weight:900}</style>
<div class="big an">Ainda<br>dá <span class="o">tempo.</span></div>
<div class="box an" style="animation-delay:.4s"><small><i></i>AO VIVO AGORA</small><div class="bar"><b></b></div><div class="mk"><span>começou</span><span>a hora das dúvidas</span></div>
<div class="tx">A gente está no começo. <span class="o">A sua pergunta ainda cabe.</span></div></div>
<div class="c an" style="animation-delay:2.4s">Entre agora ›</div>${rod('#141c26')}`,
// 20h27 · chat da live: perguntas subindo, a dúvida destacada
sem_07_n4_g078: `<style>body{background:#0f0f0f}.top{position:absolute;left:0;right:0;top:0;height:130px;background:#212121;display:flex;align-items:center;gap:20px;padding:0 50px;font-size:36px;font-weight:700}
.top i{width:20px;height:20px;border-radius:50%;background:#E0262B;animation:pulsa 1s infinite}
.cx{position:absolute;left:0;right:0;top:130px;height:760px;overflow:hidden}.ls{position:absolute;left:50px;right:50px;top:0;animation:sobe 3.2s .2s linear forwards}@keyframes sobe{to{transform:translateY(-150px)}}
.m{display:flex;gap:20px;align-items:flex-start;font-size:34px;line-height:1.25;margin:26px 0;color:#ddd}.m .a{width:60px;height:60px;border-radius:50%;flex:none}.m b{color:#aaa;font-weight:500;margin-right:12px}
.hl{background:#ee7d31;color:#141c26;border-radius:18px;padding:22px;font-weight:700}.hl b{color:#141c26}
.big{position:absolute;left:60px;right:60px;top:930px;font-size:78px;font-weight:900;line-height:1.02}</style>
<div class="top"><i></i>Chat ao vivo · Seminário</div>
<div class="cx"><div class="ls">
<div class="m"><div class="a" style="background:#5b8"></div><div><b>Rita</b>CHEGUEI, de Campinas</div></div>
<div class="m"><div class="a" style="background:#a6c"></div><div><b>João</b>VOLTEI 🙌</div></div>
<div class="m"><div class="a" style="background:#c85"></div><div><b>Márcia</b>NOVO, assistindo com meu marido</div></div>
<div class="m"><div class="a" style="background:#58c"></div><div><b>Paulo</b>DÚVIDA: imóvel em outro estado entra?</div></div>
<div class="m hl"><div class="a" style="background:#141c26"></div><div><b>Você</b>DÚVIDA: meu patrimônio é pequeno. Serve para mim?</div></div>
<div class="m"><div class="a" style="background:#6a6"></div><div><b>Sônia</b>Que explicação clara!</div></div>
<div class="m"><div class="a" style="background:#c66"></div><div><b>Carlos</b>DÚVIDA: e se eu já fiz doação?</div></div>
</div></div>
<div class="big an" style="animation-delay:2.2s">Esta é a hora<br><span class="se o">de perguntar.</span></div>${rod()}`,
// 21h27 · obrigada: foto grande e corações subindo
sem_07_n4_g079: `<style>.ft{position:absolute;inset:0;background:url(f1.jpg) center 15%/cover}.sh{position:absolute;inset:0;background:linear-gradient(180deg,rgba(20,28,38,0) 35%,rgba(20,28,38,.95) 75%)}
.big{position:absolute;left:60px;right:60px;top:860px;font-family:"Instrument Serif",serif;font-style:italic;font-size:150px;line-height:.95}
.sub{position:absolute;left:60px;right:60px;top:1060px;font-size:42px;font-weight:700;letter-spacing:.06em}
.ln{position:absolute;left:60px;top:1030px;height:6px;width:0;background:#ee7d31;animation:risca .8s 1.4s ease-out forwards}@keyframes risca{to{width:420px}}
.co{position:absolute;bottom:-120px;font-size:80px;animation:voa 3s ease-in forwards}@keyframes voa{to{transform:translateY(-1300px);opacity:.2}}</style>
<div class="ft"></div><div class="sh"></div>
<div class="co" style="left:120px;animation-delay:.2s">🧡</div><div class="co" style="left:420px;animation-delay:.7s">🧡</div><div class="co" style="left:760px;animation-delay:.4s">🧡</div><div class="co" style="left:900px;animation-delay:1.1s">🧡</div><div class="co" style="left:260px;animation-delay:1.4s">🧡</div>
<div class="logo" style="right:60px;top:60px"></div>
<div class="big an" style="animation-delay:.5s">Obrigada.</div><div class="ln"></div>
<div class="sub an" style="animation-delay:1.8s">O PATRIMÔNIO ESPERA. <span class="o">A VIDA NÃO.</span></div>${rod()}`,
// ===== carrinho (proposta do replay, 10/12): um modelo por horário, preço e prazo grandes =====
// 20h57 · dossiê da Sessão abre e mostra os caminhos com números
sem_07_n4_o2057: `<style>.h{position:absolute;left:60px;right:60px;top:120px;font-size:92px;font-weight:900;line-height:1;letter-spacing:-.02em}
.ds{position:absolute;left:90px;right:90px;top:400px;height:520px;background:#f3efe8;color:#141c26;border-radius:26px;padding:44px;box-shadow:0 30px 70px rgba(0,0,0,.45);animation:pop .7s .3s both}
.ds small{font-size:26px;font-weight:700;letter-spacing:.14em;color:#ee7d31}.ds .t{font-size:50px;font-weight:900;margin:8px 0 30px}
.br{display:flex;align-items:center;gap:20px;margin-top:22px;font-size:32px;font-weight:700}.br b{flex:none;width:250px}.br i{display:block;height:34px;width:0;border-radius:8px;animation:enche .9s ease-out forwards}
@keyframes enche{to{width:var(--w)}}
.pr{position:absolute;left:60px;right:60px;top:990px;text-align:center;font-size:96px;font-weight:900;color:#ee7d31}.pz{position:absolute;left:60px;right:60px;top:1110px;text-align:center;font-size:42px;font-weight:700;letter-spacing:.06em}</style>
<div class="h an">O que eu apresentei<br><span class="se o">hoje.</span></div>
<div class="ds"><small>SESSÃO DE VIABILIDADE</small><div class="t">Os números da sua família</div>
<div class="br"><b>Inventário</b><i style="--w:420px;background:#c0392b;animation-delay:1.1s"></i></div>
<div class="br"><b>Doação</b><i style="--w:260px;background:#e0a96d;animation-delay:1.4s"></i></div>
<div class="br"><b>Estrutura</b><i style="--w:120px;background:#2e8b57;animation-delay:1.7s"></i></div></div>
<div class="pr an" style="animation-delay:2.3s">R$ 1.497</div><div class="pz an" style="animation-delay:2.6s">SÓ ATÉ AS 23H59 DE HOJE</div>${rod()}`,
// 21h27 · obrigada: foto da Elaine, faixa laranja com o prazo
sem_07_n4_o2127: `<style>.ft{position:absolute;inset:0;background:url(f2.jpg) center 15%/cover}.sh{position:absolute;inset:0;background:linear-gradient(180deg,rgba(20,28,38,0) 30%,rgba(20,28,38,.96) 70%)}
.big{position:absolute;left:60px;right:60px;top:800px;font-family:"Instrument Serif",serif;font-style:italic;font-size:130px;line-height:.95}
.fx{position:absolute;left:0;top:1060px;height:110px;width:0;background:#ee7d31;animation:risca .8s 1.4s ease-out forwards;overflow:hidden;white-space:nowrap}@keyframes risca{to{width:1080px}}
.fx span{display:block;padding:24px 60px;font-size:52px;font-weight:900;letter-spacing:.02em}</style>
<div class="ft"></div><div class="sh"></div><div class="logo" style="right:60px;top:60px"></div>
<div class="big an" style="animation-delay:.4s">Obrigada,<br>guardião.</div>
<div class="fx"><span>R$ 1.497 · ATÉ AS 23H59 DE HOJE</span></div>${rod()}`,
// 21h57 · conversa em casa: bolhas do WhatsApp entre o casal
sem_07_n4_o2157: `<style>body{background:#efeae2;color:#111b21}.h{position:absolute;left:60px;right:60px;top:110px;font-size:84px;font-weight:900;line-height:1;color:#141c26}
.b{position:absolute;max-width:720px;padding:26px 32px;font-size:40px;line-height:1.2;border-radius:22px;box-shadow:0 2px 3px rgba(0,0,0,.12);opacity:0;animation:pop .45s ease-out forwards}
.b small{display:block;font-size:24px;font-weight:700;margin-bottom:6px}.e{left:60px;background:#fff}.d{right:60px;background:#d9fdd3}
.pr{position:absolute;left:60px;right:60px;top:1110px;text-align:center;font-size:46px;font-weight:900;color:#141c26}.pr b{color:#ee7d31}</style>
<div class="h an">Essa decisão<br><span class="se o">não se toma sozinho.</span></div>
<div class="b e" style="top:420px;animation-delay:.8s"><small style="color:#ee7d31">Amor</small>Viu o que a Dra. Elaine mostrou hoje?</div>
<div class="b d" style="top:600px;animation-delay:1.5s">Vi. A gente precisa ver isso pelos nossos filhos.</div>
<div class="b e" style="top:780px;animation-delay:2.2s"><small style="color:#ee7d31">Amor</small>Então vamos decidir hoje. 🧡</div>
<div class="pr an" style="animation-delay:2.8s">Sessão de Viabilidade · <b>R$ 1.497 até 23h59</b></div>${rod('#141c26')}`,
// 22h27 · número do inventário: contador sobe até 40%, depois o preço da Sessão
sem_07_n4_o2227: `<style>.l1{position:absolute;left:60px;right:60px;top:140px;font-size:50px;font-weight:700}
.n{position:absolute;left:40px;right:40px;top:220px;font-size:400px;font-weight:900;line-height:1;color:#c0392b;letter-spacing:-.04em}
.l2{position:absolute;left:60px;right:60px;top:640px;font-size:50px;font-weight:700;line-height:1.15}
.vs{position:absolute;left:60px;right:60px;top:850px;padding:40px;border:4px solid #ee7d31;border-radius:26px;opacity:0;animation:pop .6s 2.3s forwards}
.vs small{font-size:30px;font-weight:700;letter-spacing:.1em;color:#ee7d31}.vs div{font-size:96px;font-weight:900;margin-top:6px}</style>
<div class="l1 an">Um inventário pode levar até</div><div class="n" id="n">0%</div>
<div class="l2 an" style="animation-delay:.6s">do patrimônio da família.</div>
<div class="vs"><small>SABER ANTES CUSTA</small><div>R$ 1.497 <span style="font-size:44px">até 23h59</span></div></div>${rod()}
<script>window.quadro=t=>{document.getElementById('n').textContent=Math.min(40,Math.round(40*Math.min(1,t/1800)))+'%'}</script>`,
// 22h57 · relógio: ponteiro gira, "pouco mais de uma hora"
sem_07_n4_o2257: `<style>.rl{position:absolute;left:290px;top:150px;width:500px;height:500px;border-radius:50%;border:14px solid #fff}
.rl i{position:absolute;left:50%;bottom:50%;width:14px;margin-left:-7px;background:#ee7d31;border-radius:7px;transform-origin:bottom}
.p1{height:170px;transform:rotate(330deg)}.p2{height:220px;background:#fff!important;animation:gira 3.5s linear forwards}@keyframes gira{from{transform:rotate(300deg)}to{transform:rotate(345deg)}}
.c{position:absolute;left:50%;top:50%;width:40px;height:40px;margin:-20px;border-radius:50%;background:#ee7d31}
.h{position:absolute;left:60px;right:60px;top:720px;text-align:center;font-size:84px;font-weight:900;line-height:1}
.s{position:absolute;left:60px;right:60px;top:930px;text-align:center;font-size:46px;font-weight:500;line-height:1.2}
.pr{position:absolute;left:60px;right:60px;top:1100px;text-align:center;font-size:52px;font-weight:900;color:#ee7d31}</style>
<div class="rl"><i class="p1"></i><i class="p2"></i><div class="c"></div></div>
<div class="h an" style="animation-delay:.3s">Pouco mais de<br><span class="se o">uma hora.</span></div>
<div class="s an" style="animation-delay:1.2s">Quem resolve em vida <b>escolhe como.</b></div>
<div class="pr an" style="animation-delay:2s">R$ 1.497 ATÉ AS 23H59</div>${rod()}`,
// 23h27 · contagem 00:30:00 correndo + frase do depoimento
sem_07_n4_o2327: `<style>body{background:#ee7d31}.k{position:absolute;left:60px;right:60px;top:110px;font-size:40px;font-weight:700;letter-spacing:.14em;color:#141c26}
.cd{position:absolute;left:40px;right:40px;top:180px;font-size:230px;font-weight:900;letter-spacing:-.02em;color:#fff;font-variant-numeric:tabular-nums}
.q{position:absolute;left:60px;right:60px;top:560px;background:#141c26;border-radius:28px;padding:50px;font-family:"Instrument Serif",serif;font-style:italic;font-size:82px;line-height:1.05;animation:pop .6s 1s both}
.pr{position:absolute;left:60px;right:60px;top:1010px;text-align:center;font-size:58px;font-weight:900;color:#141c26}</style>
<div class="k">O VALOR DE R$ 1.497 ACABA EM</div><div class="cd" id="c">00:30:00</div>
<div class="q">“Hoje ele dorme<br>mais tranquilo.”</div>
<div class="pr an" style="animation-delay:2.2s">A sua decisão pode ser hoje.</div>${rod('#141c26')}
<script>window.quadro=t=>{const s=1800-Math.floor(t/1000);document.getElementById('c').textContent='00:'+String(Math.floor(s/60)).padStart(2,'0')+':'+String(s%60).padStart(2,'0')}</script>`,
// 23h42 · 17 grande e barra esvaziando
sem_07_n4_o2342: `<style>.n{position:absolute;left:0;right:0;top:120px;text-align:center;font-size:520px;font-weight:900;line-height:1;color:#ee7d31;animation:pop .7s both}
.m{position:absolute;left:0;right:0;top:640px;text-align:center;font-size:70px;font-weight:700;letter-spacing:.2em}
.bar{position:absolute;left:90px;right:90px;top:790px;height:40px;border-radius:20px;background:#2a3542;overflow:hidden}.bar i{display:block;height:100%;width:30%;background:#ee7d31;animation:esv 3.5s linear forwards}@keyframes esv{to{width:6%}}
.h{position:absolute;left:60px;right:60px;top:900px;text-align:center;font-size:60px;font-weight:900;line-height:1.1}</style>
<div class="n">17</div><div class="m an" style="animation-delay:.5s">MINUTOS</div><div class="bar"><i></i></div>
<div class="h an" style="animation-delay:1.4s">para o valor de <span class="o">R$ 1.497</span><br><span class="se">deixar de valer.</span></div>${rod()}`,
// 23h57 · despedida: foto, corações e "2 minutos"
sem_07_n4_o2357: `<style>.ft{position:absolute;inset:0;background:url(f3.jpg) center 15%/cover}.sh{position:absolute;inset:0;background:linear-gradient(180deg,rgba(20,28,38,.1) 30%,rgba(20,28,38,.96) 72%)}
.pl{position:absolute;left:60px;top:70px;background:#c0392b;color:#fff;font-weight:900;font-size:40px;letter-spacing:.06em;padding:16px 30px;border-radius:40px;animation:pulsa 1s infinite}
.big{position:absolute;left:60px;right:60px;top:830px;font-family:"Instrument Serif",serif;font-style:italic;font-size:120px;line-height:.95}
.sub{position:absolute;left:60px;right:60px;top:1080px;font-size:42px;font-weight:700;letter-spacing:.04em}
.co{position:absolute;bottom:-120px;font-size:80px;animation:voa 3s ease-in forwards}@keyframes voa{to{transform:translateY(-1300px);opacity:.2}}</style>
<div class="ft"></div><div class="sh"></div>
<div class="co" style="left:140px;animation-delay:.3s">🧡</div><div class="co" style="left:520px;animation-delay:.9s">🧡</div><div class="co" style="left:860px;animation-delay:.5s">🧡</div>
<div class="pl">FALTAM 2 MINUTOS</div>
<div class="big an" style="animation-delay:.5s">Fiquem<br>com Deus.</div>
<div class="sub an" style="animation-delay:1.6s">R$ 1.497 <span class="o">ATÉ AS 23H59</span></div>${rod()}`,
};
fs.mkdirSync(saida, { recursive: true });
const cp = (a, b) => fs.copyFileSync(a, path.join(saida, b));
cp(path.join(FOT, 'elaine_estudio_sorriso_1.jpg'), 'f1.jpg'); cp(path.join(FOT, 'elaine_estudio_sorriso_2.jpg'), 'f2.jpg'); cp(path.join(FOT, 'elaine_estudio_sorriso_3.jpg'), 'f3.jpg');
for (const w of ['400', '500', '700']) cp(path.join(MAR, `neuetra-${w}.woff2`), `neuetra-${w}.woff2`); cp(path.join(MAR, 'sem-simbolo.svg'), 'sem-simbolo.svg');
for (const [id, corpo] of Object.entries(P)) {
  if (so.length && !so.includes(id)) continue;
  const tmp = fs.mkdtempSync(path.join(saida, id + '_')); const n = FPS * SEG;
  for (let k = 0; k < n; k++) {
    const t = Math.round(k * 1000 / FPS);
    const html = `<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&display=block" rel="stylesheet"><style>${base}</style></head><body>${corpo}
<script>document.fonts.ready.then(()=>{document.getAnimations().forEach(a=>{a.pause();a.currentTime=${t}});window.quadro&&window.quadro(${t})})</script></body></html>`;
    const f = path.join(saida, id + '_f.html'); fs.writeFileSync(f, html);
    execFileSync(chrome, ['--headless=new', '--disable-gpu', '--hide-scrollbars', '--allow-file-access-from-files', '--window-size=1080,1350', '--virtual-time-budget=4000', '--screenshot=' + path.join(tmp, String(k).padStart(3, '0') + '.png'), 'file://' + f], { stdio: 'ignore' });
  }
  execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-framerate', String(FPS), '-i', path.join(tmp, '%03d.png'), '-vf', 'format=yuv420p', '-c:v', 'libx264', '-crf', '21', '-movflags', '+faststart', '-an', path.join(saida, id + '.mp4')]);
  execFileSync('sips', ['-s', 'format', 'jpeg', '-s', 'formatOptions', '88', path.join(tmp, String(n - 1).padStart(3, '0') + '.png'), '--out', path.join(saida, id + '.jpg')], { stdio: 'ignore' });
  fs.rmSync(tmp, { recursive: true }); fs.unlinkSync(path.join(saida, id + '_f.html')); console.log(id);
}
