// quadros de conferência: node shot.cjs saida.png t1 t2 ...
const {chromium}=require('playwright'),{execFileSync}=require('child_process'),fs=require('fs'),path=require('path');
(async()=>{const[o,...ts]=process.argv.slice(2),b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1920}});
p.on('pageerror',e=>console.log('ERRO',e.message));await p.goto('file://'+path.join(__dirname,'historia.html'));await p.evaluate(()=>window.ready);
const d=fs.mkdtempSync('/tmp/s-');for(let i=0;i<ts.length;i++){await p.evaluate(t=>window.setT(+t),ts[i]);await p.screenshot({path:`${d}/${String(i).padStart(2,'0')}.png`})}
await b.close();execFileSync('ffmpeg',['-v','error','-y','-i',`${d}/%02d.png`,'-vf',`scale=360:-1,tile=5x${Math.ceil(ts.length/5)}`,'-frames:v','1',o]);fs.rmSync(d,{recursive:true})})()
