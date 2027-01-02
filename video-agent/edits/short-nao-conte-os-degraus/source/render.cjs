// render: node render.cjs saida.mp4 inicio fim (quadros, 30 fps); cada processo faz um trecho
const {chromium}=require('playwright'),{spawn}=require('child_process'),path=require('path');
(async()=>{const[o,a,b]=process.argv.slice(2),br=await chromium.launch(),p=await br.newPage({viewport:{width:1080,height:1920}});
p.on('pageerror',e=>{console.error('ERRO',e.message);process.exit(1)});await p.goto('file://'+path.join(__dirname,'historia.html'));await p.evaluate(()=>window.ready);
const f=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-c:v','mjpeg','-r','30','-i','-','-vf','scale=out_range=tv:out_color_matrix=bt709,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','17','-threads','1','-g','60','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709',o],{stdio:['pipe','inherit','inherit']});
for(let i=+a;i<+b;i++){const d=await p.evaluate(t=>{window.setT(t);return document.getElementById('c').toDataURL('image/jpeg',.95)},i/30);if(!f.stdin.write(Buffer.from(d.slice(23),'base64')))await new Promise(r=>f.stdin.once('drain',r))}
f.stdin.end();await new Promise(r=>f.on('close',r));await br.close()})()
