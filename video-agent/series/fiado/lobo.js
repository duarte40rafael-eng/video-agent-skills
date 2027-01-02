// personagens do ep. 5: Lobisomem, seu Antônio, coleira, chave de fenda e rádio (carregar depois de cuca.js)
const PIJ=['#a9d3ea','#6f9fc4'];
const fenda=(x,y,r,s=1)=>grupo(x,y,r,s,()=>{caixa(-5,-64,10,56,3,'#dfe5ea',6);caixa(-13,-12,26,56,9,'#e0262f',7);traco([[-3,0],[-3,32]],'#ff8f8a',5)});
// coleira com plaquinha; ab = abertura (pendurada na mão), txt = o que está escrito
const coleira=(x,y,s,r=0,txt='')=>grupo(x,y,r,s,()=>{c.beginPath();c.ellipse(0,0,74,40,0,0,TAU);c.strokeStyle=INK;c.lineWidth=36;c.stroke();c.strokeStyle='#e0262f';c.lineWidth=20;c.stroke();for(let i=0;i<8;i++){const a=i/8*TAU+.2;oval(Math.cos(a)*74,S1(a)*40,5,5,'#ffd25e',0)}oval(0,50,12,12,'rgba(0,0,0,0)',7);placa(0,104,1,txt)});
const placa=(x,y,s,txt='',al=1)=>grupo(x,y,0,s,()=>{const os=(f,w)=>{for(const l of[-1,1])for(const d of[-1,1])oval(l*62,d*20-6,26,24,'#ffd25e',w);caixa(-62,-34,124,56,8,'#ffd25e',w)};os(0,16);os(0,0);traco([[-50,-24],[-10,-24]],'#fff3c0',6);if(txt){c.save();c.globalAlpha*=al;tx(txt,0,12,40,INK,'Mao',400);c.restore()}});
// listras do pijama dentro de um contorno
const listras=(f,w=9)=>{forma(f,PIJ[0],0);c.save();c.beginPath();f(c);c.clip();for(let i=-7;i<8;i++)R(i*36-9,-460,16,460,PIJ[1]);c.restore();c.beginPath();f(c);c.strokeStyle=INK;c.lineWidth=w;c.stroke()};
// Lobisomem: grandão de pijama rasgado. o.orelha -1 murcha..1 em pé, o.cauda, o.coca = pata coçando a orelha (tempo), o.fenda=0 tira a chave da orelha
function lobo(o={}){const P='#7d6a78',S='#5d4c5c',CL='#c9b5b4',b=o.b||0,or=o.orelha??.6,T={pele:P,iris:'#f2b81d',branco:'#fffbe6',...o},t=o.t||0;
 c.save();if(!o.semSombra)oval(0,2,175,20,'rgba(12,5,24,.35)',0);
 const q=(o.cauda||0)*34;if(!o.semCauda)forma(k=>{k.moveTo(90,-150);k.bezierCurveTo(190,-120,240,-190+q,262,-290+q);k.lineTo(286,-250+q);k.lineTo(306,-262+q);k.bezierCurveTo(330,-130+q*.5,210,-30,80,-70);k.closePath()},S);
 if(!o.semPernas)for(const l of[-1,1]){if(o.coca&&l>0)continue;grupo(l*66,-120,(o.passo||0)*S1(t*8)*l,1,()=>{forma(k=>{k.moveTo(-46,-30);k.lineTo(46,-30);k.lineTo(38,34);k.lineTo(20,20);k.lineTo(6,40);k.lineTo(-12,22);k.lineTo(-36,36);k.closePath()},PIJ[0]);for(const d of[-22,14])traco([[d,-24],[d,14]],PIJ[1],11);caixa(-26,30,52,72,14,P);forma(k=>{k.moveTo(-54,118);k.quadraticCurveTo(-58,78,0,76);k.quadraticCurveTo(60,78,56,118);k.closePath()},P);for(const d of[-18,14])traco([[d,98],[d,114]],INK,6)})}
 grupo(0,b,o.inclina||0,1,()=>{
 const om=[-128,-392],od=[128,-392],me=o.me||[-176,-226],md=o.md||[176,-226];
 if(o.atras)braco(om,me,P,P,62,1,{mao:o.mm,L:112});
 // corpo: peito peludo e pijama rasgado
 forma(k=>{k.moveTo(-96,-462);k.quadraticCurveTo(0,-486,96,-462);k.quadraticCurveTo(178,-430,164,-300);k.quadraticCurveTo(160,-190,118,-120);k.quadraticCurveTo(0,-96,-118,-120);k.quadraticCurveTo(-160,-190,-164,-300);k.quadraticCurveTo(-178,-430,-96,-462)},P);
 forma(k=>{k.moveTo(-60,-440);for(let i=0;i<=6;i++){k.lineTo(-54+i*18,-250+(i%2?34:0)+Math.abs(i-3)*-14)}k.lineTo(60,-440);k.closePath()},CL,0);
 for(const l of[-1,1])listras(k=>{k.moveTo(l*52,-474);k.quadraticCurveTo(l*184,-444,l*170,-300);k.lineTo(l*158,-196);k.lineTo(l*132,-222);k.lineTo(l*112,-180);k.lineTo(l*88,-216);k.lineTo(l*66,-186);k.quadraticCurveTo(l*92,-330,l*52,-474);k.closePath()});
 for(const[x,y]of[[-76,-300],[-78,-360]])oval(x,y,9,9,'#fff',5);
 grupo(0,-462,o.cabeca||0,1,()=>{
  // juba
  forma(k=>{const n=16;for(let i=0;i<=n;i++){const a=Math.PI*.86+i/n*Math.PI*1.28+(i%2?0:0),r=i%2?214:172;k.lineTo(Math.cos(a)*r*.98,-122+S1(a)*r*.96)}k.quadraticCurveTo(0,96,-150,-30);k.closePath()},S);
  for(const l of[-1,1])grupo(l*96,-238,l*lerp(1.5,.22,(or+1)/2)+(l>0&&o.coca?S1(o.coca*26)*.2:0),1,()=>{forma(k=>{k.moveTo(-44,24);k.quadraticCurveTo(-36,-90,l*6,-138);k.quadraticCurveTo(44,-84,46,24);k.closePath()},P);forma(k=>{k.moveTo(-22,14);k.quadraticCurveTo(-16,-58,l*4,-92);k.quadraticCurveTo(24,-54,24,14);k.closePath()},'#e09aa4',0)});
  forma(k=>{k.moveTo(-128,-140);k.bezierCurveTo(-134,-276,134,-276,128,-140);k.lineTo(170,-84);k.lineTo(128,-74);k.lineTo(142,-30);k.quadraticCurveTo(70,24,0,26);k.quadraticCurveTo(-70,24,-142,-30);k.lineTo(-128,-74);k.lineTo(-170,-84);k.closePath()},P);
  forma(k=>{k.moveTo(-46,-250);k.lineTo(-30,-204);k.lineTo(-8,-232);k.lineTo(6,-196);k.lineTo(26,-232);k.lineTo(46,-206);k.lineTo(52,-252);k.quadraticCurveTo(0,-274,-46,-250)},S,7);
  if(o.fenda!==0)fenda(150,-190,.75,1.05);
  olho(-52,-150,T,-1);olho(52,-150,T,1);cenho(-52,-150,-1,o.cenho||0,o.ch||52,16);cenho(52,-150,1,o.cenho2??o.cenho??0,o.ch2||o.ch||52,16);
  // focinho
  const ab=o.boca=='fala'?(o.ab||0)*44:o.boca=='grito'?66:o.boca=='o'?26:0;
  if(ab>3){forma(k=>{k.moveTo(-66,-34);k.quadraticCurveTo(-64,16+ab,0,20+ab);k.quadraticCurveTo(64,16+ab,66,-34);k.closePath()},CL,9);forma(k=>{k.moveTo(-54,-30);k.quadraticCurveTo(-48,4+ab,0,7+ab);k.quadraticCurveTo(48,4+ab,54,-30);k.closePath()},'#6e1a35',6);oval(0,ab*.8,28,Math.min(16,ab*.3),'#f0607a',0);for(const l of[-1,1])forma(k=>{k.moveTo(l*40-9,2+ab*.62);k.lineTo(l*40+9,2+ab*.62);k.lineTo(l*40,-18+ab*.62);k.closePath()},'#fffaf0',5)}
  forma(k=>{k.moveTo(-50,-104);k.quadraticCurveTo(0,-120,50,-104);k.quadraticCurveTo(100,-74,82,-30);k.quadraticCurveTo(44,-2,0,-22);k.quadraticCurveTo(-44,-2,-82,-30);k.quadraticCurveTo(-100,-74,-50,-104)},CL);
  if(o.boca=='rosna'){forma(k=>{k.moveTo(-70,-34);k.quadraticCurveTo(0,-62,70,-34);k.quadraticCurveTo(66,16,0,18);k.quadraticCurveTo(-66,16,-70,-34)},'#fffaf0',8);for(const x of[-44,-22,0,22,44])traco([[x,-46+Math.abs(x)*.2],[x,12-Math.abs(x)*.12]],INK,5);traco([[-66,-12],[0,-20],[66,-12]],INK,5)}
  else for(const l of[-1,1])forma(k=>{k.moveTo(l*56-12,-16);k.lineTo(l*56+12,-18);k.lineTo(l*56,16);k.closePath()},'#fffaf0',6);
  if(o.boca=='triste')traco([[-34,2],[0,-16],[34,2]],INK,8);if(o.boca=='lingua'){forma(k=>{k.moveTo(-18,-14);k.lineTo(24,-14);k.quadraticCurveTo(28,46,4,46);k.quadraticCurveTo(-18,44,-18,-14)},'#f0607a',7)}
  oval(0,-94,30,21,INK,0);oval(-9,-100,9,5,'#8a7a8a',0);traco([[0,-74],[0,-50],[0,-24]],INK,7);for(const l of[-1,1])for(const[x,y]of[[40,-54],[56,-44],[50,-66]])oval(l*x,y,3.5,3.5,S,0);
  if(o.lagrima)forma(k=>{k.moveTo(-90,-112);k.quadraticCurveTo(-68,-72,-90,-62);k.quadraticCurveTo(-112,-72,-90,-112)},'#9fdcff',6)});
 if(!o.atras)braco(om,me,P,P,62,o.le||1,{mao:o.mm,L:112});if(o.item)o.item();if(!o.coca)braco(od,md,P,P,62,o.ld||-1,{mao:o.mdm,L:112});
 if(o.coca){const w=S1(o.coca*26)*16;for(const[k,z]of[[INK,82],[P,62]]){c.beginPath();c.moveTo(74,-130);c.quadraticCurveTo(300,-190,240+w*.4,-420);c.quadraticCurveTo(220,-560,176+w,-640+w);c.strokeStyle=k;c.lineWidth=z;c.stroke()}grupo(170+w,-652+w,-.7,1,()=>{oval(0,0,46,34,P,9);for(const d of[-14,8])traco([[-34,d],[-16,d]],INK,6)})}
 });c.restore()}
const L0=(x,y,s,o)=>grupo(x,y,0,s,()=>lobo(o));
// seu Antônio, o tio Tonho: pijama listrado, bigode e a chave de fenda na orelha. o.novo = dez anos mais moço, de camisa de oficina
function tonho(o={}){const P='#b97a4e',S='#96603a',G=o.novo?'#3b2a30':'#d9d3dc',b=o.b||0,T={pele:P,iris:'#a8741d',...o};
 c.save();if(!o.semSombra)oval(0,2,125,18,'rgba(12,5,24,.35)',0);
 if(!o.semPernas)for(const l of[-1,1]){caixa(l*36-26,-190,52,162,12,o.novo?'#4a5a7a':PIJ[0]);if(!o.novo)for(const d of[-10,10])traco([[l*36+d,-176],[l*36+d,-40]],PIJ[1],9);forma(k=>{k.moveTo(l*36-34,-2);k.quadraticCurveTo(l*36-38,-40,l*36,-40);k.quadraticCurveTo(l*36+42,-40,l*36+42,-2);k.closePath()},o.novo?'#5b3a2c':'#a8503a')}
 grupo(0,b,o.inclina||0,1,()=>{const om=[-78,-300],od=[78,-300],me=o.me||[-108,-178],md=o.md||[108,-178],K=o.novo?'#4f9a8a':PIJ[0],f=k=>{k.moveTo(-60,-336);k.quadraticCurveTo(0,-352,60,-336);k.quadraticCurveTo(104,-310,96,-168);k.quadraticCurveTo(0,-140,-96,-168);k.quadraticCurveTo(-104,-310,-60,-336)};
 if(o.novo)forma(f,K);else listras(f);traco([[0,-300],[0,-160]],INK,6);for(const y of[-270,-225,-180])oval(12,y,7,7,'#fff',5);if(o.novo)caixa(28,-280,46,44,6,'#3f8073',7);
 for(const l of[-1,1])forma(k=>{k.moveTo(0,-326);k.lineTo(l*44,-352);k.lineTo(l*52,-300);k.closePath()},o.novo?'#3f8073':'#fff',7);caixa(-22,-366,44,34,12,S);
 grupo(0,-352,o.cabeca||0,1,()=>{for(const l of[-1,1]){oval(l*116,-104,26,34,P);oval(l*118,-100,11,16,S,0)}
  if(o.novo)forma(k=>{k.moveTo(-122,-120);k.bezierCurveTo(-140,-276,140,-276,122,-120);k.closePath()},G);
  forma(k=>{k.moveTo(-112,-140);k.bezierCurveTo(-112,-262,112,-262,112,-140);k.bezierCurveTo(118,-44,64,6,0,6);k.bezierCurveTo(-64,6,-118,-44,-112,-140)},P);
  if(o.novo)forma(k=>{k.moveTo(-116,-150);k.bezierCurveTo(-110,-266,110,-266,116,-150);k.quadraticCurveTo(70,-206,10,-200);k.quadraticCurveTo(-60,-196,-116,-150)},G);
  else{for(const l of[-1,1])for(const[x,y,r]of[[112,-158,26],[104,-188,24],[122,-130,22]])oval(l*x,y,r,r,G,7);traco([[-30,-232],[0,-250],[34,-228]],G,9);for(const y of[-190,-174])traco([[-34,y],[0,y-6],[34,y]],S,5)}
  for(const l of[-1,1])oval(l*72,-56,22,13,'rgba(235,90,80,.42)',0);if(o.fenda!==0)fenda(136,-150,.5,1);
  olho(-46,-112,T,-1);olho(46,-112,T,1);for(const l of[-1,1])cenho(l*46,-112,l,o.cenho||0,o.ch||46,18);boca(0,-26,o.boca,o.ab);
  oval(0,-78,22,17,P,8);forma(k=>{k.moveTo(0,-66);k.quadraticCurveTo(-38,-76,-62,-38);k.quadraticCurveTo(-30,-30,0,-46);k.quadraticCurveTo(30,-30,62,-38);k.quadraticCurveTo(38,-76,0,-66)},G,8);
  if(o.lagrima)for(const l of[-1,1])forma(k=>{k.moveTo(l*70,-74);k.quadraticCurveTo(l*70+18,-42,l*70,-34);k.quadraticCurveTo(l*70-18,-42,l*70,-74)},'#9fdcff',6)});
 braco(om,me,K,P,40,o.le||1,{mao:o.mm});if(o.item)o.item();braco(od,md,K,P,40,o.ld||-1,{mao:o.mdm})});c.restore()}
const A0=(x,y,s,o)=>grupo(x,y,0,s,()=>tonho(o));
const radio=(x,y,s,v,on=1)=>grupo(x,y,on?S1(v*30)*.012:0,s,()=>{traco([[150,-210],[230,-400]],INK,16);traco([[150,-210],[230,-400]],'#dfe5ea',6);oval(232,-404,12,12,'#e0262f',6);for(const l of[-1,1])caixa(l*150-20,-14,40,22,6,'#5b2f2a',8);caixa(-220,-220,440,214,34,'#c06b3a',13);oval(-110,-112,80,80,'#5b2f2a',10);for(let i=-3;i<4;i++)traco([[-110-Math.sqrt(1-(i/4)**2)*66,-112+i*19],[-110+Math.sqrt(1-(i/4)**2)*66,-112+i*19]],'#e9a86a',6);caixa(0,-186,190,66,10,'#ffe9a8',9);for(let i=0;i<7;i++)traco([[18+i*26,-176],[18+i*26,-158+(i%3?0:8)]],INK,5);const p=60+S1(v*1.3)*40;traco([[p+40,-180],[p+40,-126]],'#e0262f',7);for(const d of[40,110,166])oval(d,-66,24,24,'#ffd25e',8);for(const d of[40,110,166])traco([[d,-66],[d+S1(d)*14,-84]],INK,6)});
