// Exporta as peças de grupo da proposta2027.html em JSON (texto final, GIF, horário, público). Uso: node dump2027.js > pecas2027.json
const fs=require('fs'),path=require('path');const s=fs.readFileSync(path.join(__dirname,'proposta2027.html'),'utf8');
const a=s.indexOf("const SALA=");const b=s.indexOf("const GR=[");
const o=Function(s.slice(a,b)+';return {AT,AN,G:Object.fromEntries(Object.entries(G).map(([k,v])=>[k,v.n]))}')();
const web=o.AT.filter(x=>!x.ht),ht=o.AT.filter(x=>!x.web);
console.log(JSON.stringify({web,ht,ant:o.AN,G:o.G},null,1));
