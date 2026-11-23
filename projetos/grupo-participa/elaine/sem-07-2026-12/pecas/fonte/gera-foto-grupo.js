// Foto do grupo do Seminário da Dra. Elaine (07/12/2026), no modelo da foto de 21/09. Uso: node gera-foto-grupo.js <pasta-de-saida>
const fs=require('fs'),path=require('path'),{execFileSync}=require('child_process');
const R=path.resolve(__dirname,'../../../referencias/fotos/recortes')+'/';
const chrome='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const O=path.resolve(process.argv[2]||'out');
const peca=(f,w,left,top,corte,fim,x='')=>`<!doctype html><meta charset=utf-8><link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@700&display=swap" rel="stylesheet"><style>
*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1080px;overflow:hidden;background:#15110e;position:relative}
.bg{position:absolute;inset:0;background:radial-gradient(circle at 50% 38%,#4a3524 0%,#2a1e16 38%,#120e0b 78%)}
.b{position:absolute;filter:blur(46px);opacity:.5}
.anel{position:absolute;left:20px;top:16px;width:1040px;height:1040px;border-radius:50%;border:9px solid #FF7A0A;box-shadow:0 0 26px rgba(255,122,10,.75),0 0 80px rgba(255,122,10,.28),inset 0 0 26px rgba(255,122,10,.55),inset 0 0 90px rgba(255,122,10,.18)}
.foto{position:absolute;left:${left}px;top:${top}px;width:${w}px;filter:drop-shadow(0 0 34px rgba(0,0,0,.55));-webkit-mask-image:linear-gradient(180deg,#000 0,#000 ${corte}px,transparent ${fim}px);${x}}
.escuro{position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,0) 46%,rgba(0,0,0,.55) 66%,rgba(0,0,0,.94) 86%,#000 100%)}
.data{position:absolute;left:0;right:0;top:704px;text-align:center;font:700 236px/1 'Space Grotesk',sans-serif;letter-spacing:-.015em;font-variant-numeric:tabular-nums;font-feature-settings:'tnum' 1;color:#f4f4f4;text-shadow:0 0 10px rgba(255,255,255,.18),0 6px 24px rgba(0,0,0,.6)}
</style><div class=bg></div><div class=b style="left:60px;top:90px;width:250px;height:420px;background:#6a4a2c"></div><div class=b style="right:40px;top:150px;width:210px;height:330px;background:#5a3c24"></div><div class=b style="right:250px;top:40px;width:120px;height:90px;background:#a8703a"></div>
<div class=anel></div><img class=foto src="file://${f}"><div class=escuro></div><div class=data>07/12</div>`;
const P={a:peca(R+'elaine_estudio_sorriso_3.png',1010,35,70,900,1100),b:peca(path.join(__dirname,'recorte_elaine_sem_oculos.png'),1080,0,18,655,735,'clip-path:polygon(31% 0,70% 0,70% 54%,74% 57%,86% 68%,86% 100%,12% 100%,15% 65%,24% 60%,30% 57%);'),c:peca(R+'elaine_estudio_sorriso_1.png',1010,35,70,900,1100)};
for(const [k,h] of Object.entries(P)){const f=path.join(O,k+'.html');fs.writeFileSync(f,h);const png=path.join(O,'sem12_foto_grupo_'+k+'.png');execFileSync(chrome,['--headless=new','--disable-gpu','--hide-scrollbars','--allow-file-access-from-files','--window-size=1080,1080','--virtual-time-budget=10000','--screenshot='+png,'file://'+f],{stdio:'ignore'});}
