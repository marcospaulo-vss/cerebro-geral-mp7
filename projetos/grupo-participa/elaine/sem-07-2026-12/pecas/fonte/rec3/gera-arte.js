// Recuperação por etapa (30/11, ordem do Marcos Paulo): 3 artes, uma por público. Mesma composição do grupo novo. Uso: node gera-arte.js <saida>
const fs=require('fs'),path=require('path'),{execFileSync}=require('child_process');
const R=path.resolve(__dirname,'../../../../referencias/fotos/recortes')+'/',chrome='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',O=path.resolve(process.argv[2]);fs.mkdirSync(O,{recursive:true});
const base=`*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1080px;overflow:hidden;background:#100c09;position:relative;font-family:'DM Sans',sans-serif;color:#fff}.f{position:absolute}.k{color:#FF7A0A;font-weight:700;font-size:26px;letter-spacing:5px}h1{font:700 104px/1.02 'Space Grotesk',sans-serif;letter-spacing:-.02em;color:#f6f6f6}h1 b{color:#FF7A0A}.s{font-size:34px;color:rgba(255,255,255,.85);line-height:1.35}.cta{display:inline-block;padding:24px 50px;border-radius:99px;background:linear-gradient(180deg,#FF8E1F,#E86F00);font-weight:700;font-size:34px}.d{font-size:29px;color:rgba(255,255,255,.85)}.d b{color:#FF8E1F}.bg{position:absolute;inset:0}`;
const A={
 sem_07_rec_familia:['O QUE MUDA PARA A SUA FAMÍLIA','O que é seu,','<b>inteiro</b> para<br>os seus filhos.','Sem inventário, sem conta bloqueada, sem venda com pressa.','ENTRAR NO GRUPO'],
 sem_07_rec_carlos:['A FAMÍLIA DO SEU CARLOS','1 ano e meio','de <b>inventário.</b>','Conta bloqueada e a sala vendida abaixo do preço para pagar o imposto.','ENTRAR NO GRUPO'],
 sem_07_rec_convite:['O SEU CONVITE','Falta só','<b>um toque.</b>','Você tentou entrar no grupo. Este botão abre o convite direto.','ABRIR O CONVITE'],
};
for(const[n,[k,l1,l2,s,cta]]of Object.entries(A)){
 const h=`<div class=bg style="background:linear-gradient(115deg,#1b120b 0%,#100c09 55%,#3a230f 100%)"></div><img class=f src="file://${R}elaine_estudio_sorriso_3.png" style="right:-170px;top:60px;width:720px;-webkit-mask-image:linear-gradient(180deg,#000 75%,transparent 100%)"><div class=bg style="background:linear-gradient(90deg,#100c09 38%,rgba(16,12,9,.6) 60%,rgba(16,12,9,0) 82%)"></div><div class=f style="left:70px;top:120px;width:680px"><div class=k>${k}</div><h1 style="margin-top:24px">${l1}</h1><h1>${l2}</h1><div class=s style="margin-top:34px;width:540px">${s}</div><div class=cta style="margin-top:46px">${cta}</div><div class=d style="margin-top:40px"><b>7, 8 e 9 de dezembro</b> · 19h30 · YouTube</div></div>`;
 const f=path.join(O,n+'.html'),png=path.join(O,n+'.png');
 fs.writeFileSync(f,`<!doctype html><meta charset=utf-8><link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;700&family=Space+Grotesk:wght@700&display=swap" rel=stylesheet><style>${base}</style>${h}`);
 execFileSync(chrome,['--headless=new','--disable-gpu','--hide-scrollbars','--virtual-time-budget=4000','--window-size=1080,1080','--screenshot='+png,'file://'+f],{stdio:'ignore'});
 execFileSync('sips',['-s','format','jpeg','-s','formatOptions','88',png,'--out',png.replace('.png','.jpg')],{stdio:'ignore'});console.log(png.replace('.png','.jpg'));
}
