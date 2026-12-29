// personagens e cenários do ep. 4: Cuca, Cobrador, bebê, berço e o quarto da Duda (carregar depois de rua.js)
const bobe=(x,y,r=0,s=1,k='#ff8fb8')=>grupo(x,y,r,s,()=>{caixa(-42,-25,84,50,24,'#6a4aa8',8);caixa(-27,-29,54,58,12,k,7);for(const d of[-13,0,13])traco([[d,-17],[d,17]],'rgba(255,255,255,.65)',5)});
// boca comprida de jacaré. t: nada | fala | sorriso | triste | grito | o
function bocaJ(t,ab=0){const f=t=='sorriso'?26:t=='triste'?-24:4,a=t=='fala'?ab*62:t=='grito'?78:t=='o'?40:0,y=-58;
 if(t=='o'){oval(0,-34,30,26,'#6e1a35',8);return}
 const cima=q=>{q.moveTo(-112,y-f*.5);q.bezierCurveTo(-60,y+f*.7+12,60,y+f*.7+12,112,y-f*.5)};
 if(a>5){forma(q=>{cima(q);q.bezierCurveTo(96,y+a*1.25+10,-96,y+a*1.25+10,-112,y-f*.5)},'#6e1a35',8);oval(0,y+a*.72+8,44,Math.min(15,a*.24),'#f0607a',0)}
 else{c.beginPath();cima(c);c.strokeStyle=INK;c.lineWidth=9;c.stroke()}
 for(const x of[-78,-46,46,78]){const yy=y+(f*.7+12)*.75*(1-(x/112)**2)-f*.5*(x/112)**2;forma(q=>{q.moveTo(x-11,yy);q.lineTo(x+11,yy);q.lineTo(x,yy+21);q.closePath()},'#fffaf0',6)}}
// Cuca: jacaré de roupão, bobe e pantufa. Serve em pé ou sentada na beira da cama (o colo fica em y=-150). o.semPernas, o.semCauda
function cuca(o={}){const P='#5fae52',S='#3f8a3f',CL='#a6d977',RB='#e0608f',RE='#b8406e',b=o.b||0,T={pele:P,iris:'#e8a51d',branco:'#fffbe6',cilios:1,...o},rs=o.resp||0;
 c.save();if(!o.semSombra)oval(0,2,165,20,'rgba(12,5,24,.35)',0);
 if(!o.semCauda){const q=(o.cauda||0)*16;forma(k=>{k.moveTo(60,-150);k.bezierCurveTo(150,-60,230,-10,312,-66+q);k.bezierCurveTo(262,4,150,30,40,-20);k.closePath()},P);for(const[x,y]of[[150,-66],[196,-46],[242,-46+q*.5]])forma(k=>{k.moveTo(x-16,y+8);k.lineTo(x+4,y-24);k.lineTo(x+20,y+8);k.closePath()},S,7)}
 if(!o.semPernas)for(const l of[-1,1])grupo(l*46,-90,(o.passo||0)*S1((o.t||0)*9)*l,1,()=>{caixa(-24,-30,48,92,16,P);forma(k=>{k.moveTo(-42,88);k.quadraticCurveTo(-48,46,0,44);k.quadraticCurveTo(52,46,46,88);k.closePath()},'#ffd25e');oval(-18,52,13,11,'#fff3dc',6);oval(10,48,14,12,'#fff3dc',6);oval(28,58,11,10,'#fff3dc',6)});
 grupo(0,b,o.inclina||0,1,()=>{
 const om=[-88,-292],od=[88,-292],me=o.me||[-112,-168],md=o.md||[112,-168];
 const rp=k=>{k.moveTo(-60,-336);k.quadraticCurveTo(0,-352,60,-336);k.quadraticCurveTo(112,-310,118+rs*6,-220);k.quadraticCurveTo(146,-150,138,-84);k.quadraticCurveTo(0,-60,-138,-84);k.quadraticCurveTo(-146,-150,-118-rs*6,-220);k.quadraticCurveTo(-112,-310,-60,-336)};
 forma(rp,RB,0);c.save();c.beginPath();rp(c);c.clip();for(let i=0;i<8;i++)for(let j=0;j<8;j++)oval(-140+j*42+(i%2)*21,-330+i*36,6.5,6.5,'#ff9fc0',0);R(-150,-98,300,30,'#fff3dc');c.restore();c.beginPath();rp(c);c.strokeStyle=INK;c.lineWidth=9;c.stroke();
 traco([[0,-300],[8,-200],[4,-78]],RE,8);forma(k=>{k.moveTo(-34,-344);k.lineTo(34,-344);k.lineTo(0,-262);k.closePath()},CL,7);
 for(const l of[-1,1])forma(k=>{k.moveTo(l*30,-352);k.quadraticCurveTo(l*76,-334,l*66,-296);k.lineTo(l*2,-226);k.quadraticCurveTo(l*14,-300,l*30,-352)},'#fff3dc',8);
 caixa(-116,-208,232,28,12,RE,8);oval(0,-194,20,18,RE,7);
 if(o.atras)braco(om,me,RB,P,46,1,{punho:'#fff3dc',mao:o.mm,L:80});
 grupo(0,-338,o.cabeca||0,1,()=>{
  forma(k=>{k.moveTo(-104,-60);k.bezierCurveTo(-184,-120,-168,-300,0,-306);k.bezierCurveTo(168,-300,184,-120,104,-60);k.closePath()},'#6a4aa8');
  bobe(-128,-168,-1.15);bobe(128,-168,1.15);bobe(-88,-262,-.6);bobe(88,-262,.6);bobe(0,-300,0,1.1);
  forma(k=>{k.moveTo(-108,-110);k.bezierCurveTo(-116,-240,-80,-258,-54,-256);k.bezierCurveTo(-24,-256,-14,-232,0,-232);k.bezierCurveTo(14,-232,24,-256,54,-256);k.bezierCurveTo(80,-258,116,-240,108,-110);k.closePath()},P);
  for(const[x,y,r]of[[-16,-214,6],[8,-206,5],[-4,-190,4]])oval(x,y,r,r,S,0);
  for(const l of[-1,1]){if(!(T.pisca>.8)&&!o.feliz)forma(k=>k.ellipse(l*50,-184,38,45,0,Math.PI,TAU),'#c58af0',0)}
  olho(-50,-178,T,-1);olho(50,-178,T,1);if(!o.semOlheira)for(const l of[-1,1])traco([[l*28,-134],[l*50,-124],[l*74,-134]],S,6);
  cenho(-50,-178,-1,o.cenho||0,o.ch||54,12);cenho(50,-178,1,o.cenho2??o.cenho??0,o.ch2||o.ch||54,12);
  // focinho
  const mq=(d=0)=>k=>{k.moveTo(-134,-74);k.bezierCurveTo(-138,-136,-70,-134,-44,-138);k.quadraticCurveTo(0,-126,44,-138);k.bezierCurveTo(70,-134,138,-136,134,-74);k.bezierCurveTo(132,6+d,60,16+d,0,16+d);k.bezierCurveTo(-60,16+d,-132,6+d,-134,-74)},ab=(o.boca=='fala'?(o.ab||0)*34:o.boca=='grito'?42:0);
  forma(mq(ab),P);forma(k=>{k.moveTo(-104,-14);k.quadraticCurveTo(0,-4+ab,104,-14);k.quadraticCurveTo(70,10+ab,0,11+ab);k.quadraticCurveTo(-70,10+ab,-104,-14)},CL,0);
  for(const l of[-1,1]){oval(l*26,-112,10,7,INK,0);oval(l*104,-88,17,11,'rgba(255,110,120,.5)',0)}
  bocaJ(o.boca,o.ab);
  if(o.lagrima)forma(k=>{k.moveTo(-84,-150);k.quadraticCurveTo(-64,-114,-84,-104);k.quadraticCurveTo(-104,-114,-84,-150)},'#9fdcff',6)});
 if(!o.atras)braco(om,me,RB,P,46,o.le||1,{punho:'#fff3dc',mao:o.mm,L:80});if(o.item)o.item();braco(od,md,RB,P,46,o.ld||-1,{punho:'#fff3dc',mao:o.mdm,L:80})
 });c.restore()}
const S1=Math.sin,K0=(x,y,s,o)=>grupo(x,y,0,s,()=>cuca(o));
// O Cobrador: terno, sem rosto, carimbo no lugar da boca. o.semCarimbo, o.sombra (só a silhueta)
function cobrador(o={}){const T='#241d3d',TE_='#17122b',P='#e6dccb';c.save();if(!o.semSombra)oval(0,2,120,16,'rgba(0,0,0,.5)',0);
 for(const l of[-1,1]){caixa(l*34-24,-230,48,216,8,TE_);forma(k=>{k.moveTo(l*34-26,-2);k.quadraticCurveTo(l*34-28,-34,l*34,-34);k.quadraticCurveTo(l*34+30,-34,l*34+32,-2);k.closePath()},'#0d0a18')}
 forma(k=>{k.moveTo(-50,-520);k.lineTo(50,-520);k.quadraticCurveTo(118,-508,116,-440);k.lineTo(92,-190);k.lineTo(-92,-190);k.lineTo(-116,-440);k.quadraticCurveTo(-118,-508,-50,-520)},T);
 forma(k=>{k.moveTo(-36,-524);k.lineTo(36,-524);k.lineTo(0,-350);k.closePath()},'#f4efe6',7);forma(k=>{k.moveTo(-13,-516);k.lineTo(13,-516);k.lineTo(8,-490);k.lineTo(17,-390);k.lineTo(0,-358);k.lineTo(-17,-390);k.lineTo(-8,-490);k.closePath()},'#c4202a',7);
 for(const l of[-1,1])forma(k=>{k.moveTo(l*36,-526);k.lineTo(l*78,-478);k.lineTo(l*54,-456);k.lineTo(l*66,-440);k.lineTo(0,-340);k.closePath()},'#352b58',7);for(const y of[-300,-250])oval(0,y,7,7,'#6d6296',4);
 const me=o.me||[-126,-240],md=o.md||[126,-240];braco([-96,-470],me,T,P,42,1,{punho:'#f4efe6',mao:o.mm,L:122});if(o.mala!==0)grupo(md[0]+4,md[1]+34,0,1,()=>{caixa(-26,-22,52,30,10,'#5b2f2a',8);caixa(-72,0,144,104,12,'#7a3b2c',9);caixa(-14,40,28,20,4,'#ffd25e',6)});braco([96,-470],md,T,P,42,-1,{punho:'#f4efe6',mao:o.mdm,L:122});
 caixa(-20,-556,40,44,10,'#cdbfa8',8);grupo(0,-540,o.cabeca||0,1,()=>{forma(k=>{k.moveTo(-78,-120);k.bezierCurveTo(-82,-226,82,-226,78,-120);k.bezierCurveTo(80,-40,40,4,0,4);k.bezierCurveTo(-40,4,-80,-40,-78,-120)},P);
  c.save();c.globalAlpha*=.35;for(const l of[-1,1])oval(l*30,-112,20,12,'#a8987f',0);c.restore();
  forma(k=>{k.moveTo(-82,-138);k.bezierCurveTo(-90,-250,90,-250,82,-138);k.quadraticCurveTo(70,-186,20,-190);k.quadraticCurveTo(-50,-190,-82,-138)},'#17122b',8);
  if(!o.semCarimbo)grupo(0,-48,0,o.car??1,()=>{caixa(-50,-26,100,52,8,'#e0262f',8);caixa(-41,-17,82,34,4,'#fff3dc',0);c.save();c.scale(-1,1);tx('PAGO',0,12,30,'#e0262f');c.restore()})});c.restore()}
const cobr=(x,y,s,o)=>grupo(x,y,0,s,()=>cobrador(o));
function bebe(x,y,s,o={}){grupo(x,y,o.r||0,s,()=>{const r=o.resp||0;forma(k=>{k.moveTo(-70,-20);k.bezierCurveTo(-110,60-r*4,-70,150,0,152);k.bezierCurveTo(70,150,110,60-r*4,70,-20);k.closePath()},o.k||'#e8573f');if(o.croche)for(const[a,b,q]of[[-34,44,'#ffd25e'],[34,44,'#3fb8a5'],[-34,98,'#8c6ae0'],[34,98,'#ff9fc0'],[0,72,'#fff3dc']])caixa(a-18,b-18,36,36,6,q,5);
 oval(0,-62,78,72,o.pele||'#c98558');oval(-46,-40,15,10,'rgba(235,90,80,.45)',0);oval(46,-40,15,10,'rgba(235,90,80,.45)',0);traco([[-8,-130],[20,-170],[24,-128]],'#3b1f2b',10);for(const l of[-1,1])o.choro?traco([[l*44,-84],[l*28,-68],[l*44,-56]],INK,8):traco([[l*30-15,-64],[l*30,-54],[l*30+15,-64]],INK,8);if(o.choro){oval(0,-28,30,24,'#6e1a35',8);oval(0,-14,16,8,'#f0607a',0);for(const l of[-1,1])for(let i=0;i<3;i++){const q=((o.t||0)*1.8+i/3)%1;oval(l*(50+q*110),-70-S1(q*3.1)*50+q*60,9,12,'#9fdcff',5)}}else oval(0,-30,8,6+r*3,'#d9707a',5)})}
const berco=(x,y,s,f)=>grupo(x,y,0,s,()=>{caixa(-250,-300,500,60,18,'#f0e2c8',9);caixa(-236,-250,472,150,10,'#fff7e6',8);for(let i=0;i<9;i++)caixa(-226+i*54,-250,16,170,6,'#d9b98a',6);if(f)f();caixa(-262,-150,524,34,12,'#f0e2c8',9);for(let i=0;i<9;i++)caixa(-232+i*56,-120,18,130,6,'#f0e2c8',7);caixa(-262,0,524,34,12,'#f0e2c8',9);for(const l of[-1,1]){caixa(l*250-17,-320,34,410,12,'#d9b98a',9);oval(l*250,-326,24,24,'#ffd25e',7)}});
// o quarto: cama de lado, cabeceira à esquerda. luz 0..1 = abajur; o.dia = manhã
const COLCHA=['#e8573f','#ffd25e','#3fb8a5','#8c6ae0','#ff9fc0'];
function colcha(x0,x1,y0,y1,onda=0){const f=k=>{k.moveTo(x0,y0+26);k.quadraticCurveTo((x0+x1)/2,y0-22-onda,x1,y0+18);k.lineTo(x1+14,y1);for(let i=8;i>=0;i--){const x=lerp(x0-8,x1+14,i/8);k.quadraticCurveTo(x+(x1-x0)/16,y1+22,x,y1)}k.closePath()};forma(f,'#fff3dc',0);c.save();c.beginPath();f(c);c.clip();for(let i=0;i*78<x1-x0+40;i++)for(let j=0;j*78<y1-y0+60;j++){const x=x0-6+i*78,y=y0-22+j*78;caixa(x+4,y+4,70,70,8,COLCHA[(i*3+j*2)%5],0);caixa(x+18,y+18,42,42,6,'#fff3dc',0);oval(x+39,y+39,11,11,COLCHA[(i*3+j*2+2)%5],0)}c.restore();c.beginPath();f(c);c.strokeStyle=INK;c.lineWidth=11;c.stroke()}
function quarto(v,o={}){const l=o.luz??1;parede();
 caixa(640,360,300,330,14,o.dia?'#8fd3ff':'#141338',12);c.save();c.beginPath();c.rect(646,366,288,318);c.clip();if(o.ceu)o.ceu();else if(o.dia)oval(720,450,44,44,'#ffd23f',0);else{lua(740,450,.8);for(const[x,y]of[[680,600],[850,420],[890,600],[800,640]])oval(x,y,4,4,'#fff',0)}c.restore();R(784,366,12,318,INK);R(646,520,288,12,INK);
 const w=(o.vento||0);for(const d of[-1,1])forma(k=>{k.moveTo(790+d*180,336);k.lineTo(790+d*62,336);k.quadraticCurveTo(790+d*(82+w*60),560,790+d*(178-w*90),730);k.lineTo(790+d*196,728);k.closePath()},'#3fb8a5');caixa(590,320,400,24,12,'#ffd25e');
 // desenhos da Duda na parede
 for(const[x,y,r,f]of o.antigo?[[400,500,.04,()=>{oval(0,-16,26,26,'#ffd23f',6);for(let i=0;i<8;i++){const a=i/8*TAU;traco([[Math.cos(a)*36,-16+S1(a)*36],[Math.cos(a)*48,-16+S1(a)*48]],'#ffb03d',6)}}]]:[[330,470,-.06,()=>{oval(0,10,40,18,'#6fb1f0',6);coracao(0,-26,.6)}],[480,560,.07,()=>{pe(-8,34,.9,0)}]])grupo(x,y,r,1,()=>{caixa(-62,-76,124,152,5,'#fffaf0',8);f();R(-20,-86,40,18,'rgba(255,210,94,.9)')});
 R(-400,1500,1900,1100,'#6d3b45');for(let i=0;i<6;i++)R(-400,1500+i*i*18,1900,4,'rgba(32,19,43,.35)');R(-400,1486,1900,18,INK);R(-400,1490,1900,9,'#a9634f');
 if(o.atras)o.atras();
 if(!o.semCama){for(const x of[72,980])caixa(x,1500,44,130,8,'#7a3b2c',10);caixa(30,1000,90,560,26,'#a9634f',12);oval(75,996,34,34,'#ffd25e',9);
 caixa(100,1392,910,90,34,'#fff3dc',11);caixa(92,1460,926,84,14,'#a9634f',11);
 if(!o.semTravesseiro)grupo(230,1370,-.1,1,()=>{caixa(-118,-50,236,104,46,'#dfe9ff',10);traco([[-80,-18],[-40,-28],[0,-20]],'#fff',8)});
 if(o.cama)o.cama();if(o.colcha!==0){const q=o.colcha||{};colcha(q.x0??170,q.x1??1004,q.y0??1372,q.y1??1530,q.onda||0)}}
 if(o.frente)o.frente();
 if(l<1)tinta('#0b0a2a',.55*(1-l));}
const abajur=(x,y,on=1)=>{if(on)brilho(x,y-150,620,`rgba(255,205,110,${.42*on})`);caixa(x-9,y-120,18,110,5,'#ffd25e',8);oval(x,y-8,46,14,'#ffd25e',8);forma(k=>{k.moveTo(x-42,y-220);k.lineTo(x+42,y-220);k.lineTo(x+78,y-110);k.lineTo(x-78,y-110);k.closePath()},on?'#fff0b8':'#8d88a0',9)};
const zzz=(v,x,y,s=1,k='#fff')=>{for(let i=0;i<3;i++){const q=(v*.45+i/3)%1;c.save();c.globalAlpha*=S1(q*Math.PI);tw('z',x+q*110*s+S1(v*3+i)*10,y-q*230*s,(50+q*70)*s,k,16*s,.15);c.restore()}};
const carneiro=(x,y,s,r,susto)=>grupo(x,y,r,s,()=>{for(const a of[-40,-14,18,42])caixa(a-6,26,13,48,5,'#3b2a4a',6);for(const[a,b,q]of[[-52,0,34],[-24,-30,38],[18,-34,38],[50,-4,34],[24,22,34],[-24,24,34]])oval(a,b,q,q*.92,'#fff',8);oval(0,-4,52,36,'#fff',0);oval(78,-26,28,32,'#3b2a4a',7);if(susto){for(const d of[66,90]){oval(d,-34,10,12,'#fff',4);oval(d,-34,4,4,INK,0)}oval(78,-10,7,8,'#ff9fc0',0)}else{for(const d of[66,90])traco([[d-6,-32],[d,-26],[d+6,-32]],'#fff',5)}});
const bolsa=(x,y,s,r=0,ab=0)=>grupo(x,y,r,s,()=>{c.beginPath();c.arc(0,-56,46,Math.PI,0);c.strokeStyle=INK;c.lineWidth=22;c.stroke();c.strokeStyle='#8c6ae0';c.lineWidth=9;c.stroke();if(ab){oval(0,-56,86,24,'#2a1a40',9);bobe(-26,-72,.5,.7);bobe(30,-70,-.4,.6,'#ffd25e')}forma(k=>{k.moveTo(-88,-56);k.quadraticCurveTo(0,-28,88,-56);k.lineTo(72,50);k.quadraticCurveTo(0,66,-72,50);k.closePath()},'#8c6ae0',9);oval(0,0,14,14,'#ffd25e',6)});
