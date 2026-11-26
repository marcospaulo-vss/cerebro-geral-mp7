// Calcula as fórmulas do modelo (npm i hyperformula@3.0.0). Uso: node calcular.js formulas.json valores.json
const {HyperFormula}=require(process.env.HF||'hyperformula');const fs=require('fs');
const d=JSON.parse(fs.readFileSync(process.argv[2])),out={};let erros=0,tot=0;
const rc=a=>{const[,c,r]=a.match(/([A-Z]+)(\d+)/);return[+r-1,[...c].reduce((x,y)=>x*26+y.charCodeAt(0)-64,0)-1]};
for(const L in d){const g={};for(const S in d[L]){g[S]=[];for(const a in d[L][S]){const[r,c]=rc(a);while(g[S].length<=r)g[S].push([]);const row=g[S][r];while(row.length<=c)row.push(null);const v=d[L][S][a];row[c]=typeof v==='string'&&!v.startsWith('=')?"'"+v:v;}}
 const hf=HyperFormula.buildFromSheets(g,{licenseKey:'gpl-v3',precisionRounding:14});out[L]={};
 for(const S in d[L]){out[L][S]={};const id=hf.getSheetId(S);for(const a in d[L][S]){const f=d[L][S][a];if(typeof f!=='string'||!f.startsWith('='))continue;tot++;const[r,c]=rc(a);let v=hf.getCellValue({sheet:id,row:r,col:c});
  if(v&&typeof v==='object'){erros++;if(erros<15)console.log(L,S,a,v.value,v.message,f.slice(0,160));v='#ERRO';}out[L][S][a]=v===null?'':v;}}}
fs.writeFileSync(process.argv[3],JSON.stringify(out));console.log('formulas',tot,'erros',erros);
