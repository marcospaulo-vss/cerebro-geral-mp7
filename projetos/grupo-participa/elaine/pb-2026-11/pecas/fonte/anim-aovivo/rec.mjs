import {spawn} from 'node:child_process'; import fs from 'node:fs';
const [D,v,dur,fps]=[process.argv[2],process.argv[3],+process.argv[4],+process.argv[5]];
const port=9300+Math.floor(Math.random()*500);
const ch=spawn('/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',['--headless=new','--disable-gpu','--hide-scrollbars',`--remote-debugging-port=${port}`,`--user-data-dir=${D}/prof_${v}`,'--window-size=1080,1080','about:blank'],{stdio:'ignore'});
const sleep=ms=>new Promise(r=>setTimeout(r,ms));
let list; for(let i=0;i<50;i++){try{list=await (await fetch(`http://127.0.0.1:${port}/json/list`)).json();break}catch{await sleep(200)}}
const ws=new WebSocket(list.find(x=>x.type==='page').webSocketDebuggerUrl);
await new Promise(r=>ws.onopen=r); let id=0; const pend={};
ws.onmessage=m=>{const d=JSON.parse(m.data); if(d.id&&pend[d.id]){pend[d.id](d);delete pend[d.id]}};
const call=(method,params={})=>new Promise(r=>{const i=++id;pend[i]=r;ws.send(JSON.stringify({id:i,method,params}))});
await call('Emulation.setDeviceMetricsOverride',{width:1080,height:1080,deviceScaleFactor:1,mobile:false});
await call('Page.enable'); await call('Page.navigate',{url:`file://${D}/p.html?v=${v}`});
await sleep(1500); await call('Runtime.evaluate',{expression:'document.fonts.ready.then(()=>1)',awaitPromise:true}); await sleep(300);
fs.mkdirSync(`${D}/f_${v}`,{recursive:true});
const N=Math.round(dur*fps);
for(let f=0;f<N;f++){await call('Runtime.evaluate',{expression:`render(${f/fps})`});
  const r=await call('Page.captureScreenshot',{format:'jpeg',quality:92});
  fs.writeFileSync(`${D}/f_${v}/${String(f).padStart(4,'0')}.jpg`,Buffer.from(r.result.data,'base64'));}
ws.close(); ch.kill(); console.log(v,N,'quadros');
