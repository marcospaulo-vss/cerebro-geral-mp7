// Artes do onboarding (API) na identidade da foto do grupo. Uso: node gera-artes-onboarding.js <pasta-de-saida>
const fs=require('fs'),path=require('path'),{execFileSync}=require('child_process');
const R=path.resolve(__dirname,'../../../referencias/fotos/recortes')+'/';
const chrome='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const O=path.resolve(process.argv[2]||'out');fs.mkdirSync(O,{recursive:true});
const css=`*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1080px;overflow:hidden;background:#100c09;position:relative;font-family:'DM Sans',sans-serif;color:#fff}
.bg{position:absolute;inset:0;background:radial-gradient(circle at 50% 30%,#4a3524 0%,#2a1e16 34%,#100c09 72%)}
.anel{position:absolute;left:215px;top:40px;width:650px;height:650px;border-radius:50%;border:7px solid #FF7A0A;box-shadow:0 0 24px rgba(255,122,10,.7),inset 0 0 24px rgba(255,122,10,.45)}
.foto{position:absolute;left:230px;top:78px;width:620px;-webkit-mask-image:linear-gradient(180deg,#000 0,#000 440px,transparent 640px)}
.esc{position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,0) 40%,rgba(8,6,4,.9) 60%,#080604 72%)}
.c{position:absolute;left:60px;right:60px;top:640px;text-align:center}
.k{color:#FF7A0A;font-weight:700;font-size:25px;letter-spacing:5px;margin-bottom:16px}
h1{font:700 74px/1.04 'Space Grotesk',sans-serif;letter-spacing:-.02em;color:#f6f6f6}
.s{font-size:31px;margin-top:20px;color:rgba(255,255,255,.75)}
.bar{width:620px;height:18px;border-radius:9px;background:rgba(255,255,255,.14);margin:0 auto 14px}.bar i{display:block;width:98%;height:100%;border-radius:9px;background:#FF7A0A}
.cta{display:inline-block;margin-top:28px;padding:20px 46px;border-radius:99px;background:linear-gradient(180deg,#FF8E1F,#E86F00);font-weight:700;font-size:33px}`;
const p=c=>`<!doctype html><meta charset=utf-8><link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@500;700&family=Space+Grotesk:wght@700&display=swap" rel=stylesheet><style>${css}</style><div class=bg></div><div class=anel></div><img class=foto src="file://${R}elaine_estudio_sorriso_3.png"><div class=esc></div><div class=c>${c}</div>`;
const P={sem_07_insc:p(`<div class=k>SUA INSCRIÇÃO ESTÁ REGISTRADA</div><h1>Seminário de Estruturação<br>Patrimonial da Família</h1><div class=s>7, 8 e 9 de dezembro · Dra. Elaine Montenegro</div>`),
sem_07_grupo:p(`<div class=bar><i></i></div><div class=k>98% CONCLUÍDA</div><h1>Falta só 1 passo:<br>entre no grupo.</h1><div class=cta>Toque no link abaixo</div>`)};
for(const[k,h]of Object.entries(P)){const f=path.join(O,k+'.html'),png=path.join(O,k+'.png');fs.writeFileSync(f,h);execFileSync(chrome,['--headless=new','--disable-gpu','--hide-scrollbars','--allow-file-access-from-files','--window-size=1080,1080','--virtual-time-budget=10000','--screenshot='+png,'file://'+f],{stdio:'ignore'});execFileSync('sips',['-s','format','jpeg','-s','formatOptions','90',png,'--out',path.join(O,k+'.jpg')],{stdio:'ignore'});fs.unlinkSync(f);fs.unlinkSync(png)}
