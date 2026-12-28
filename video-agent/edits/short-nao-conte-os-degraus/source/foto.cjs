const {chromium}=require('playwright');(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log('ERRO',e.message));
await p.goto('file://'+process.argv[2]);await p.evaluate(()=>window.ready);await p.evaluate(()=>{VT=0;x.setTransform(1,0,0,1,0,0);
 rect(0,0,W,H,rg(540,430,760,[0,'#3f9a8c'],[.6,'#1d5560'],[1,'#070d1c']));
 for(let i=0;i<8;i++)rect(i*150+20,0,5,1080,'rgba(0,0,0,.16)');
 T('19',362,400,340,'#ff4b45',{f:'Cap',w:900});
 x.save();x.globalAlpha=1;sombra(790,1330,2.25,LIA,1,0);x.restore();
 at(400,1700,2.7,()=>kid({mouth:'o',wide:1,look:.75,turn:.35,brow:.9,noshadow:1},NICO));
 light('rgb(118,112,150)',[[430,600,860,AM,.95]]);
 at(790,1330-345*2.25,2.25,()=>{for(const d of[-1,1]){glow(d*32,6,46,'rgba(255,225,140,.9)');el(d*32,6,13,18,'#ffeaa8')}});
 const g=x.createRadialGradient(540,540,380,540,540,640);g.addColorStop(0,'rgba(0,0,0,0)');g.addColorStop(1,'rgba(4,5,16,.7)');rect(0,0,W,1080,g)});
await p.screenshot({path:process.argv[3],clip:{x:0,y:0,width:1080,height:1080}});await b.close()})()
