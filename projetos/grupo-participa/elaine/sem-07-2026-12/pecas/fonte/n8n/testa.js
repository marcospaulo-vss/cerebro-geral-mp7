// teste local com dados fictícios: node testa.js
const fs=require('fs');const src=fs.readFileSync(__dirname+'/consolida.js','utf8');
const M={Leads:{ok:true,r:[['23/11/2026 16:48','Ana Silva','Ana@x.com','(21) 98765-4321','ig','cpc','c1','ad1','','ak1','L1',''],['23/11/2026 16:50','Ana S','ana@x.com','21987654321','','','','','','ak1','L2',''],['23/11/2026 17:00','teste luis','t@x.com','5521987654567','','','','','','ak1','L3',''],['23/11/2026 17:01','Bia','bia@x.com','123','','','','','','ak1','L4','']]},
Pesquisa:{ok:true,r:[['23/11/2026 16:49','pesquisa_parcial','L1','','','','a','','1 a 3 mi','','','','','','','','',''],['23/11/2026 16:52','pesquisa_completa','L1','','','','a','2','1 a 3 mi','sim','Médico','sim','','','','','','']]},
'LEADS 360 atual':{ok:true,r:[]},'MATRIZ atual':{ok:true,r:[['','','','','','','','','',''],['CHAVE','NOME','','','','','','','','']]},
'Log da Infobip':{results:[{bulkId:'sem-07-2026-12-api-00',messageId:'m1',destination:'5521987654321',status:{groupName:'DELIVERED'},error:{name:'NO_ERROR'},sentAt:'2026-11-23T20:00:00Z'},{bulkId:'sv-pb',messageId:'z',destination:'5521987654321',status:{groupName:'DELIVERED'}}]}};
const A={Grupo:[{telefone:'5521987654321',evento:'ENTROU',grupo:'#1',quando:'2026-11-23 17:10'}],Cliques:[{telefone:'5521987654321',botao:'SEM07_GRUPO',quando:'2026-11-23 17:05'}],Sairam:[{}],Envios:[{chave:'api|5521987654321',telefone:'5521987654321',email:'ana@x.com',codigo:'sem-07-2026-12-api-00',quando:'2026-11-23 17:02',status:'200 PENDING'},{chave:'email|bia@x.com',telefone:'',email:'bia@x.com',codigo:'sem-07-2026-12-email-00',quando:'x',status:'NA LISTA 733'}],Entregas:[{}],'Campanhas do evento':[{id:3979,codigo:'sem-07-2026-12-email-00'}],'AC aberturas':[{0:{email:'bia@x.com'}}],'AC cliques':[{0:{info:[]}}]};
const roda=()=>new Function('$',src)(n=>({first:()=>({json:M[n]||(A[n]||[])[0]}),all:()=>(A[n]||[]).map(json=>({json}))}));
let o=roda();for(const x of o)console.log(x.json.intervalo,JSON.stringify(x.json.valores).slice(0,900));
// 2ª rodada: nada mudou => só o carimbo e o resumo
const l=o.find(x=>x.json.intervalo.includes('LEADS 360')).json.valores.map(r=>r.map(v=>String(v).replace(/^'/,'')));M['LEADS 360 atual'].r=l;
const m=o.find(x=>/MATRIZ'!A/.test(x.json.intervalo)).json.valores.map(r=>r.map(v=>String(v).replace(/^'/,'')));const c=o.find(x=>/MATRIZ'!J4/.test(x.json.intervalo)).json.valores;M['MATRIZ atual'].r=[[...Array(9).fill(''),...c[0]],[...Array(9).fill('x'),...c[1]],...m];
console.log('2a rodada:',roda().map(x=>x.json.intervalo).join(' | '),'| colunas',l[0].length);
