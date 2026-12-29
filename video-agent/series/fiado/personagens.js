// FIADO: personagens desenhados em canvas. Origem (0,0) = chão entre os pés; y negativo sobe. Tudo por parâmetro, para animar depois.
const INK='#20132b',TAU=Math.PI*2;let c;
const usar=x=>{c=x;c.lineCap=c.lineJoin='round'};
function forma(f,cor,w=9){c.beginPath();f(c);c.fillStyle=cor;c.fill();if(w){c.strokeStyle=INK;c.lineWidth=w;c.stroke()}}
const oval=(x,y,a,b,cor,w=9,r=0)=>forma(k=>k.ellipse(x,y,a,b,r,0,TAU),cor,w);
const caixa=(x,y,l,h,r,cor,w=9)=>forma(k=>k.roundRect(x,y,l,h,r),cor,w);
function traco(p,cor,w){c.beginPath();c.moveTo(...p[0]);p.length==3?c.quadraticCurveTo(...p[1],...p[2]):p.length==4?c.bezierCurveTo(...p[1],...p[2],...p[3]):c.lineTo(...p[1]);c.strokeStyle=cor;c.lineWidth=w;c.stroke()}
function grupo(x,y,r,s,f){if(s===0)return;c.save();c.translate(x,y);c.rotate(r||0);Array.isArray(s)?c.scale(...s):c.scale(s||1,s||1);f();c.restore()}
// membro de dois segmentos: acha o cotovelo sozinho
function membro(a,b,L1,L2,lado){const dx=b[0]-a[0],dy=b[1]-a[1],d=Math.min(Math.hypot(dx,dy),L1+L2-1)||1,t=Math.atan2(dy,dx),k=Math.acos(Math.max(-1,Math.min(1,(L1*L1+d*d-L2*L2)/(2*L1*d))));const m=t+lado*k;const e=[a[0]+Math.cos(m)*L1,a[1]+Math.sin(m)*L1],h=[a[0]+Math.cos(t)*d,a[1]+Math.sin(t)*d];return[e,h]}
function braco(a,b,cor,pele,w,lado,o={}){const[e,h]=membro(a,b,o.L||78,o.L||78,lado),an=Math.atan2(h[1]-e[1],h[0]-e[0]);
 const p=()=>{c.beginPath();c.moveTo(...a);c.quadraticCurveTo(e[0],e[1],h[0],h[1])};
 grupo(h[0],h[1],an,1,()=>mao(pele,o.mao||'solta',lado));
 p();c.strokeStyle=INK;c.lineWidth=w+18;c.stroke();p();c.strokeStyle=cor;c.lineWidth=w;c.stroke();if(o.punho)grupo(h[0],h[1],an,1,()=>caixa(-16,-w/2-7,20,w+14,8,o.punho));return h}
function mao(pele,t,l){if(t=='aponta'){caixa(20,-9,48,17,8,pele,8);oval(20,0,25,22,pele,8)}
 else if(t=='aberta'){for(const[a,L]of[[-.75,40],[-.28,48],[.18,46],[.62,38]])grupo(18,0,a,1,()=>caixa(8,-8,L,16,8,pele,8));oval(20,0,25,24,pele,8);oval(24,0,17,16,pele,0)}
 else{oval(20,0,27,23,pele,8);traco([[26,-6],[38,-3]],INK,5);traco([[25,6],[37,7]],INK,5)}}
function olho(x,y,o,l){const w=o.arreg?35:30,h=(o.arreg?44:36)*(1-(o.pisca||0)),i=o.iris;
 if(o.feliz){traco([[x-28,y+8],[x,y-28],[x+28,y+8]],INK,11);return}
 if(h<5){traco([[x-28,y],[x,y+10],[x+28,y]],INK,10);return}
 c.save();c.beginPath();c.ellipse(x,y,w,h,0,0,TAU);c.fillStyle=o.branco||'#fffaf0';c.fill();c.clip();
 const px=x+(o.olhar?.[0]||0)*13,py=y+(o.olhar?.[1]||0)*13;oval(px,py,20,23,i,0);oval(px,py,o.arreg?9:12,o.arreg?11:15,INK,0);oval(px-7,py-9,6.5,7.5,'#fff',0);
 if(o.meia){c.fillStyle=o.pele;c.fillRect(x-60,y-h-4,120,h*o.meia*1.25);}
 if(o.agua){c.fillStyle='rgba(150,215,255,.75)';c.beginPath();c.ellipse(x,y+h*.95,w,h*.42,0,0,TAU);c.fill()}c.restore();
 c.beginPath();c.ellipse(x,y,w,h,0,0,TAU);c.strokeStyle=INK;c.lineWidth=7;c.stroke();if(o.meia)traco([[x-w-2,y-h+h*o.meia*1.25-4],[x+w+2,y-h+h*o.meia*1.25-4]],INK,9);
 if(o.cilios)for(const k of[0,1])traco([[x+l*(w-3),y-h*.45-k*9],[x+l*(w+13),y-h*.62-k*14]],INK,6)}
function boca(x,y,t,ab=0,dente){const m=(f,cor)=>forma(f,cor,8);
 if(t=='sorriso'){c.save();m(k=>{k.moveTo(x-46,y-10);k.quadraticCurveTo(x,y+4,x+50,y-16);k.quadraticCurveTo(x+38,y+48,x-4,y+44);k.quadraticCurveTo(x-40,y+38,x-46,y-10)},'#6e1a35');c.clip();c.fillStyle='#fffaf0';c.beginPath();c.moveTo(x-50,y-14);c.quadraticCurveTo(x,y+4,x+54,y-20);c.lineTo(x+48,y+6);c.quadraticCurveTo(x,y+24,x-46,y+10);c.fill();if(dente){c.fillStyle='#6e1a35';c.fillRect(x+6,y-8,12,30)}oval(x,y+48,26,14,'#f0607a',0);c.restore();c.beginPath();c.moveTo(x-46,y-10);c.quadraticCurveTo(x,y+4,x+50,y-16);c.quadraticCurveTo(x+38,y+48,x-4,y+44);c.quadraticCurveTo(x-40,y+38,x-46,y-10);c.strokeStyle=INK;c.lineWidth=8;c.stroke()}
 else if(t=='lado')traco([[x-26,y+6],[x+8,y+18],[x+38,y-10]],INK,9);
 else if(t=='assobio'){oval(x,y+4,13,15,'#d9707a',7);oval(x,y+4,5,6,INK,0)}
 else if(t=='grito'){oval(x,y+16,34,40,'#6e1a35',8);oval(x,y+40,20,11,'#f0607a',0);caixa(x-20,y-20,40,12,5,'#fffaf0',0)}
 else if(t=='onda')traco([[x-30,y+10],[x-12,y-14],[x+10,y+26],[x+30,y+2]],INK,9);
 else if(t=='bico')traco([[x-22,y+14],[x,y-6],[x+22,y+14]],INK,9);
 else if(t=='fala')oval(x,y+6+ab*6,26,8+ab*24,'#6e1a35',8);
 else traco([[x-22,y+4],[x,y+10],[x+22,y+4]],INK,9)}
const cenho=(x,y,l,a,h,w=13)=>traco([[x-l*26,y-h+a*13],[x,y-h-9],[x+l*27,y-h-a*9]],INK,w);

function duda(o={}){const P='#c98558',S='#b06e45',CB='#3b1f2b',CL='#5c3140',b=o.b||0,T={pele:P,iris:'#7a4a20',cilios:1,...o};
 c.save();
 if(!o.semSombra)oval(0,2,125,18,'rgba(12,5,24,.35)',0);
 // pernas: jeans e meias trocadas
 for(const l of[-1,1])grupo(l*36,-180,o.passo?o.passo*Math.sin((o.t||0)*9)*l:0,1,()=>{c.translate(-l*36,180);const x=l*36;caixa(x-19,-58,38,44,8,l<0?'#ff8fb0':'#7fd6a8');traco([[x-15,-40],[x+15,-40]],'rgba(255,255,255,.75)',7);
  forma(k=>{k.moveTo(x-30,-2);k.lineTo(x-28,-26);k.quadraticCurveTo(x,-38,x+24,-26);k.quadraticCurveTo(x+l*10+40,-20,x+40,-2);k.closePath()},'#f4efe6');traco([[x-28,-7],[x+37,-7]],'#e0523f',7);
  forma(k=>{k.moveTo(x-31,-190);k.lineTo(x+31,-190);k.lineTo(x+25,-52);k.lineTo(x-25,-52);k.closePath()},'#4a63a8');caixa(x-29,-66,58,17,6,'#7f97d6',8)});
 grupo(0,b-0,o.inclina||0,1,()=>{
 const om=[-74,-306],od=[74,-306],me=o.me||[-108,-178],md=o.md||[108,-178];
 const cr='#e8573f';
 if(o.atras)braco(om,me,cr,P,40,1,{punho:'#ffd25e',mao:o.mm});
 // camiseta
 forma(k=>{k.moveTo(-62,-334);k.quadraticCurveTo(0,-350,62,-334);k.lineTo(74,-176);k.quadraticCurveTo(0,-160,-74,-176);k.closePath()},'#fff3dc');
 // casaco de crochê da vó: quadradinhos coloridos
 for(const l of[-1,1]){c.save();const pt=k=>{k.moveTo(l*30,-342);k.quadraticCurveTo(l*70,-338,l*88,-300);k.lineTo(l*100,-150);k.quadraticCurveTo(l*66,-138,l*34,-146);k.quadraticCurveTo(l*44,-240,l*30,-342)};forma(pt,cr,0);c.beginPath();pt(c);c.clip();
  const q=['#ffd25e','#3fb8a5','#ff9fc0','#8c6ae0'];for(let i=0;i<5;i++)for(let j=0;j<2;j++){const x=l*(48+j*44),y=-318+i*42,k=q[(i*3+j+(l>0?1:0))%4];caixa(x-19,y-19,38,38,7,k,0);caixa(x-11,y-11,22,22,5,'#fff3dc',0);oval(x,y,6,6,k=='#ffd25e'?'#e8573f':'#ffd25e',0)}c.restore();c.beginPath();pt(c);c.strokeStyle=INK;c.lineWidth=9;c.stroke()}
 // cabelo atrás
 oval(-6,-520,150,128,CB);for(const[x,y,r]of[[-128,-446,46],[126,-446,44],[-142,-506,42],[138,-506,42]])oval(x,y,r,r*1.05,CB);oval(-6,-500,136,120,CB,0);
 // pescoço
 caixa(-24,-366,48,40,14,S);
 grupo(0,-352,o.cabeca||0,1,()=>{
  // coque com lápis
  grupo(26,-262,.08,1,()=>{grupo(0,0,-.62,1,()=>{caixa(-138,-9,246,18,4,'#ffc53d',7);forma(k=>{k.moveTo(108,-9);k.lineTo(140,0);k.lineTo(108,9);k.closePath()},'#f3d3a2',7);caixa(-154,-10,22,20,6,'#ff8fb0',7)});
   for(const[x,y,r]of[[-44,6,38],[42,8,38],[-22,-34,40],[24,-34,40],[0,2,46]])oval(x,y,r,r,CB);oval(0,-8,52,40,CB,0);traco([[-34,-30],[-12,-56],[14,-44]],CL,9);traco([[14,-6],[38,-22],[50,0]],CL,9);caixa(-46,32,92,24,12,'#3fb8a5',8)});
  for(const l of[-1,1]){oval(l*122,-104,24,30,P);oval(l*124,-102,10,14,S,0);oval(l*126,-66,9,9,'#ffd25e',6)}
  forma(k=>{k.moveTo(-122,-150);k.bezierCurveTo(-124,-262,124,-262,122,-150);k.bezierCurveTo(126,-52,66,4,0,4);k.bezierCurveTo(-66,4,-126,-52,-122,-150)},P);
  oval(-76,-58,25,15,'rgba(235,90,80,.42)',0);oval(76,-58,25,15,'rgba(235,90,80,.42)',0);for(const[x,y]of[[-88,-68],[-74,-62],[-62,-70],[62,-70],[76,-62],[90,-68]])oval(x,y,3.4,3.4,'#8f5233',0);
  olho(-50,-108,T,-1);olho(50,-108,T,1);
  // franja cacheada
  forma(k=>{k.moveTo(-134,-138);k.bezierCurveTo(-150,-270,-30,-286,10,-270);k.bezierCurveTo(120,-276,148,-200,134,-138);k.bezierCurveTo(124,-168,114,-190,100,-204);k.bezierCurveTo(84,-180,52,-182,44,-208);k.bezierCurveTo(26,-184,-6,-184,-14,-210);k.bezierCurveTo(-32,-180,-62,-182,-72,-206);k.bezierCurveTo(-96,-190,-118,-172,-134,-138)},CB);
  traco([[-94,-220],[-66,-250],[-30,-242]],CL,10);traco([[34,-246],[70,-250],[96,-222]],CL,10);
  cenho(-50,-108,-1,o.cenho||0,o.ch||48);cenho(50,-108,1,o.cenho2??o.cenho??0,o.ch2||o.ch||48);
  traco([[-8,-72],[2,-64],[12,-72]],'#7d4527',8);boca(0,-40,o.boca,o.ab);
  if(o.suor)forma(k=>{k.moveTo(108,-196);k.quadraticCurveTo(130,-160,108,-152);k.quadraticCurveTo(88,-160,108,-196)},'#9fdcff',6)});
 if(!o.atras)braco(om,me,cr,P,40,1,{punho:'#ffd25e',mao:o.mm});if(o.item)o.item();braco(od,md,cr,P,40,o.ld||-1,{punho:'#ffd25e',mao:o.md_||o.mdm})
 });c.restore()}

function saci(o={}){const P='#5b3324',S='#47261a',V='#e0262f',VE='#ab1626',b=o.b||0,T={pele:P,iris:'#f2a51d',branco:'#fff6df',...o};
 c.save();if(!o.semSombra)oval(0,2,95,15,'rgba(12,5,24,.35)',0);
 // uma perna só
 const pe=o.pe||[0,0];caixa(pe[0]-17,-96+pe[1],34,72,10,P);
 if(o.tenis){forma(k=>{k.moveTo(-32,-2);k.lineTo(-29,-40);k.quadraticCurveTo(0,-50,24,-36);k.quadraticCurveTo(62,-30,60,-2);k.closePath()},'#ffd23f');traco([[-30,-8],[57,-8]],'#fff',9);traco([[2,-34],[20,-26]],'#fff',6);traco([[10,-40],[28,-32]],'#fff',6)}
 else{forma(k=>{k.moveTo(-24,-2);k.quadraticCurveTo(-28,-34,0,-36);k.quadraticCurveTo(54,-30,54,-2);k.closePath()},P);for(const x of[34,44])traco([[x,-14],[x+2,-5]],S,4)}
 grupo(0,b,o.inclina||0,1,()=>{
 // bermuda com a perna vazia dobrada e presa
 forma(k=>{k.moveTo(-66,-176);k.lineTo(66,-176);k.lineTo(62,-128);k.quadraticCurveTo(46,-112,30,-120);k.lineTo(28,-84);k.lineTo(-30,-84);k.lineTo(-34,-120);k.quadraticCurveTo(-54,-112,-64,-128);k.closePath()},'#e9c98f');traco([[-26,-96],[24,-96]],'#b98f52',5);traco([[40,-138],[54,-128]],INK,5);traco([[54,-138],[40,-128]],INK,5);
 const om=[-66,-292],od=[66,-292],me=o.me||[-104,-176],md=o.md||[104,-176];
 if(o.atras)braco(om,me,VE,P,38,1,{punho:V,mao:o.mm,L:74});
 forma(k=>{k.moveTo(-58,-326);k.quadraticCurveTo(0,-344,58,-326);k.quadraticCurveTo(86,-300,84,-158);k.quadraticCurveTo(0,-142,-84,-158);k.quadraticCurveTo(-86,-300,-58,-326)},V);
 forma(k=>{k.moveTo(-46,-216);k.lineTo(46,-216);k.lineTo(60,-166);k.quadraticCurveTo(0,-156,-60,-166);k.closePath()},VE,7);caixa(-80,-168,160,18,9,VE,8);
 // capuz pontudo atrás
 const pt=o.ponta||0;grupo(0,-342,o.cabeca||0,1,()=>{
 forma(k=>{k.moveTo(-134,-40);k.bezierCurveTo(-164,-210,-84,-268,-10,-300);k.bezierCurveTo(50,-344,132+pt*30,-372+pt*40,186+pt*40,-300+pt*60);k.bezierCurveTo(140+pt*20,-300+pt*30,118,-262,122,-214);k.bezierCurveTo(158,-160,150,-80,134,-40);k.bezierCurveTo(90,26,-90,26,-134,-40)},V);
 traco([[-40,-270],[20,-300],[86,-316]],'#ff6a5e',10);traco([[104,-232],[96,-262],[122,-290]],VE,9);oval(190+pt*40,-292+pt*60,17,17,globalThis.GORRO||'#ffd23f');
 oval(0,-108,119,116,VE,8);
 forma(k=>{k.moveTo(-104,-134);k.bezierCurveTo(-104,-228,104,-228,104,-134);k.bezierCurveTo(108,-40,58,4,0,4);k.bezierCurveTo(-58,4,-108,-40,-104,-134)},P,8);
 // cabelinho crespo aparecendo
 c.save();c.beginPath();c.ellipse(0,-108,113,110,0,0,TAU);c.clip();for(const[x,y]of[[-62,-206],[-34,-216],[-4,-220],[26,-218],[56,-208]])oval(x,y,21,21,'#1b1016',0);c.restore();
 oval(-68,-52,21,12,'rgba(230,80,60,.4)',0);oval(68,-52,21,12,'rgba(230,80,60,.4)',0);
 olho(-44,-108,T,-1);olho(44,-108,T,1);cenho(-44,-108,-1,o.cenho||0,o.ch||50,14);cenho(44,-108,1,o.cenho2??o.cenho??0,o.ch2||o.ch||50,14);
 traco([[-12,-70],[0,-60],[13,-70]],'#30170f',8);boca(0,-36,o.boca,o.ab,1);
 if(o.lagrima)forma(k=>{k.moveTo(-66,-72);k.quadraticCurveTo(-48,-40,-66,-32);k.quadraticCurveTo(-84,-40,-66,-72)},'#9fdcff',6)});
 traco([[-22,-318],[-26,-280],[-20,-252]],'#fff3dc',7);traco([[22,-318],[27,-284],[22,-262]],'#fff3dc',7);
 if(!o.atras)braco(om,me,V,P,38,o.le||1,{punho:VE,mao:o.mm,L:74});if(o.item)o.item();braco(od,md,V,P,38,o.ld||-1,{punho:VE,mao:o.mdm,L:74})
 });c.restore()}
function vento(x,y,s,t=0){grupo(x,y,0,s,()=>{for(let i=0;i<4;i++){const w=62+i*30,yy=-i*24;c.beginPath();c.ellipse(Math.sin(t+i)*8,yy,w,12+i*3,0,.15+i*.4+t,4.6+i*.4+t);c.strokeStyle=`rgba(214,240,255,${.75-i*.12})`;c.lineWidth=9-i;c.stroke()}})}
function caderno(x,y,r,s){grupo(x,y,r,s,()=>{caixa(-50,-66,104,134,8,'#fff3dc');caixa(-56,-70,104,134,8,'#5a2f8c');caixa(-56,-70,20,134,6,'#3f1f68',7);caixa(-26,-44,64,36,5,'#fff3dc',6);c.fillStyle=INK;c.font='900 17px Cap,sans-serif';c.textAlign='center';c.fillText('FIADO',6,-19)})}
function tenis(x,y,s,r=0){grupo(x,y,r,s,()=>{forma(k=>{k.moveTo(-32,-2);k.lineTo(-29,-40);k.quadraticCurveTo(0,-50,24,-36);k.quadraticCurveTo(62,-30,60,-2);k.closePath()},'#ffd23f');traco([[-30,-8],[57,-8]],'#fff',9);traco([[2,-34],[20,-26]],'#fff',6)})}
// Iara: diva do rio. Origem = chão sob a cauda. Cauda enrolada para a direita; o.cauda = balanço, o.semCauda = só o tronco (dentro d'água)
function iara(o={}){const P='#a9683f',S='#8d5230',CB='#12333f',CL='#2f7480',V='#19a58c',VE='#0f7d6d',AM='#ffd25e',b=o.b||0,q=o.cauda||0,T={pele:P,iris:'#19a58c',cilios:1,...o};
 const mecha=(p)=>forma(k=>{k.moveTo(...p[0]);for(let i=1;i<p.length;i+=3)k.bezierCurveTo(...p[i],...p[i+1],...p[i+2]);k.closePath()},CB);
 c.save();if(!o.semSombra)oval(40,2,190,20,'rgba(12,5,24,.35)',0);
 grupo(0,b,o.inclina||0,1,()=>{
 // cabelo comprido atrás
 grupo(0,-352,(o.cabeca||0)*.6,1,()=>mecha([[-10,-272],[-190,-280],[-176,-90],[-168,10],[-162,90],[-214,150],[-186,262+q*8],[-160,236],[-140,238],[-126,268+q*6],[-110,226],[-92,226],[-74,246],[-40,180],[40,180],[74,246],[92,226],[110,226],[126,268-q*6],[140,238],[160,236],[186,262-q*8],[214,150],[162,90],[168,10],[176,-90],[170,-280],[-10,-272]]));
 // cauda
 if(!o.semCauda){const fx=250,fy=-128+q*16;
  forma(k=>{k.moveTo(fx-14,fy+18);k.bezierCurveTo(fx-60,fy-40,fx-70,fy-96,fx-26,fy-128);k.bezierCurveTo(fx-10,fy-96,fx+2,fy-80,fx+14,fy-66);k.bezierCurveTo(fx+34,fy-92,fx+70,fy-104,fx+104,fy-92);k.bezierCurveTo(fx+92,fy-40,fx+60,fy,fx+14,fy+26);k.closePath()},AM);for(const[x,y]of[[-34,-84],[62,-66]])traco([[fx,fy+4],[fx+x*.5,fy+y*.45],[fx+x,fy+y]],'#d99a2b',6);
  const cd=k=>{k.moveTo(-64,-182);k.bezierCurveTo(-96,-120,-112,-6,-20,-4);k.lineTo(120,-4);k.bezierCurveTo(210,-4,262,-50,fx+18,fy+14);k.lineTo(fx-20,fy+2);k.bezierCurveTo(214,-78,180,-70,132,-74);k.bezierCurveTo(90,-80,74,-110,64,-182);k.closePath()};forma(cd,V,0);c.save();c.beginPath();cd(c);c.clip();for(let i=0;i<7;i++)for(let j=0;j<13;j++){c.beginPath();c.arc(-120+j*34+(i%2)*17,-176+i*28,17,.15,Math.PI-.15);c.strokeStyle=(i+j)%3?VE:'#5fe0c4';c.lineWidth=5;c.stroke()}c.restore();c.beginPath();cd(c);c.strokeStyle=INK;c.lineWidth=9;c.stroke()}
 const om=[-66,-300],od=[66,-300],me=o.me||[-108,-182],md=o.md||[108,-182];
 // regata de lantejoula dourada, gola alta
 const bl=k=>{k.moveTo(-40,-346);k.quadraticCurveTo(0,-336,40,-346);k.quadraticCurveTo(80,-322,74,-262);k.lineTo(76,-172);k.quadraticCurveTo(0,-146,-76,-172);k.lineTo(-74,-262);k.quadraticCurveTo(-80,-322,-40,-346)};forma(bl,'#ff7aa8',0);c.save();c.beginPath();bl(c);c.clip();for(let i=0;i<9;i++)for(let j=0;j<8;j++)oval(-86+j*24+(i%2)*12,-344+i*22,8,8,(i*5+j*3)%7==0?'#fff0c0':(i+j)%2?'#ff9fc0':'#e85a8c',0);c.restore();c.beginPath();bl(c);c.strokeStyle=INK;c.lineWidth=9;c.stroke();
 caixa(-24,-366,48,34,14,S);traco([[-40,-338],[0,-306],[40,-338]],INK,17);traco([[-40,-338],[0,-306],[40,-338]],'#fff3dc',7);oval(0,-316,13,13,AM,6);
 grupo(0,-352,o.cabeca||0,1,()=>{
  for(const l of[-1,1])grupo(l*122,-58,(o.cabeca||0)*-1.5+q*.06*l,1,()=>{traco([[0,-18],[0,4]],INK,6);oval(0,24,20,22,'#fff3dc',7);forma(k=>{k.ellipse(0,24,20,22,0,Math.PI,TAU);k.closePath()},'#e0262f',6)});
  forma(k=>{k.moveTo(-120,-150);k.bezierCurveTo(-124,-262,124,-262,120,-150);k.bezierCurveTo(122,-52,62,4,0,4);k.bezierCurveTo(-62,4,-122,-52,-120,-150)},P);
  oval(-74,-56,24,14,'rgba(255,110,120,.42)',0);oval(74,-56,24,14,'rgba(255,110,120,.42)',0);
  if(!o.feliz)for(const l of[-1,1])forma(k=>k.ellipse(l*50,-114,35,41*(1-(o.pisca||0)*.6),0,Math.PI,TAU),'#8c6ae0',0);
  olho(-50,-108,T,-1);olho(50,-108,T,1);cenho(-50,-108,-1,o.cenho||0,o.ch||54,10);cenho(50,-108,1,o.cenho2??o.cenho??0,o.ch2||o.ch||54,10);
  traco([[-8,-72],[2,-64],[12,-72]],'#6b3a1e',8);boca(0,-38,o.boca,o.ab);
  // cabelo repartido e mechas da frente
  mecha([[-14,-262],[-130,-272],[-160,-160],[-146,-70],[-138,-64],[-130,-66],[-124,-78],[-126,-140],[-96,-196],[-14,-262]]);mecha([[-14,-262],[110,-280],[164,-170],[146,-70],[138,-64],[130,-66],[124,-78],[122,-150],[70,-200],[-14,-262]]);
  traco([[-112,-196],[-92,-232],[-52,-248]],CL,10);traco([[34,-248],[92,-236],[116,-192]],CL,10);
  // vitória-régia
  grupo(96,-226,.25,1,()=>{for(let i=0;i<8;i++)grupo(0,0,i/8*TAU,1,()=>oval(0,-30,14,24,i%2?'#ffd9e8':'#fff',7));for(let i=0;i<6;i++)grupo(0,0,i/6*TAU+.3,1,()=>oval(0,-15,9,14,'#ffb3cf',5));oval(0,0,11,11,AM,5)});
  if(o.lagrima)forma(k=>{k.moveTo(-72,-74);k.quadraticCurveTo(-54,-42,-72,-34);k.quadraticCurveTo(-90,-42,-72,-74)},'#9fdcff',6);
 });
 for(const[om_,m,l,mm]of[[om,me,o.le||1,o.mm],[od,md,o.ld||-1,o.mdm]]){if(l==(o.ld||-1)&&m===md&&o.item)o.item();braco(om_,m,P,P,34,l,{punho:AM,mao:mm,L:74})}
 });c.restore()}
function escova(x,y,r,s=1){grupo(x,y,r,s,()=>{caixa(-10,-6,20,86,9,'#8c6ae0',8);for(let i=0;i<4;i++)for(const l of[-1,1])traco([[l*20,-62+i*16],[l*36,-62+i*16]],INK,5);oval(0,-38,27,42,'#8c6ae0',8);oval(0,-38,15,28,'#c9b6ff',0)})}
// Curupira: cabelo de fogo e pés para trás. o.t = tempo (labareda e passo), o.fogo = altura do fogo (0 = apagado), o.passo = tamanho da passada
function chama(t,al,k,n=6){const L=[95,175,235,265,205,150,85],X=i=>-112+i*224/n,Y=x=>-128-108*Math.sqrt(Math.max(0,1-(x/128)**2)),s=Math.sin;
 return q=>{q.moveTo(-128*k,-70);let vx=-134*k,vy=-104;q.quadraticCurveTo(-140*k,-84,vx,vy);for(let i=0;i<=n;i++){const x=X(i),l=(L[i]*(.88+.12*s(t*9+i*2.1))+14*s(t*13+i*4))*al+16,tx=(x*1.2+(s(t*5.5+i*1.6)*20+8)*al)*k,ty=(Y(x)+20-l)*k,z=i<n?(x+X(i+1))/2:134,wx=z*1.02*k,wy=i<n?(Y(z)-l*.16)*k:-104;
  q.bezierCurveTo(vx-22,vy-l*.42,tx-34+s(t*7+i)*10,ty+l*.52,tx,ty);q.bezierCurveTo(tx-4,ty+l*.3,wx+26,wy-l*.34,wx,wy);vx=wx;vy=wy}q.quadraticCurveTo(140*k,-84,128*k,-70);q.closePath()}}
function peTras(x,y,s=1,P='#b9663a'){grupo(x,y,0,s,()=>{for(const[a,b,r]of[[-62,-11,10],[-58,-20,10],[-50,-27,10],[-40,-32,10]])oval(a,b,r,r*.95,P,7);forma(k=>{k.moveTo(24,-2);k.quadraticCurveTo(34,-34,8,-40);k.quadraticCurveTo(-46,-42,-56,-16);k.quadraticCurveTo(-60,-2,-44,-2);k.closePath()},P,8)})}
function curupira(o={}){const P='#b9663a',S='#8f4826',V='#4f9a3d',VE='#2f6e33',b=o.b||0,t=o.t||0,f=o.fogo??1,T={pele:P,iris:'#3f9d3a',branco:'#fffbe6',...o};
 c.save();if(!o.semSombra)oval(0,2,110,16,'rgba(12,5,24,.35)',0);
 for(const l of[-1,1])grupo(l*32,-150,(o.passo||0)*Math.sin(t*9)*l,1,()=>{caixa(-17,20,34,112,12,P);peTras(4,150,1,P)});
 grupo(0,b,o.inclina||0,1,()=>{
 forma(k=>{k.moveTo(-66,-190);k.lineTo(66,-190);k.lineTo(62,-88);k.lineTo(8,-88);k.lineTo(0,-116);k.lineTo(-8,-88);k.lineTo(-62,-88);k.closePath()},'#7a4a2c');
 const om=[-62,-292],od=[62,-292],me=o.me||[-102,-176],md=o.md||[102,-176];
 // túnica de folhas
 forma(k=>{k.moveTo(-54,-326);k.quadraticCurveTo(0,-342,54,-326);k.quadraticCurveTo(80,-300,78,-160);k.lineTo(-78,-160);k.quadraticCurveTo(-80,-300,-54,-326)},V);
 for(let j=0;j<3;j++)for(let i=0;i<5-(j%2);i++){const x=-62+i*31+(j%2)*15,y=-262+j*44;forma(k=>{k.moveTo(x-19,y);k.quadraticCurveTo(x-20,y+34,x,y+50);k.quadraticCurveTo(x+20,y+34,x+19,y);k.closePath()},(i+j)%2?V:'#6fb84a',6);traco([[x,y+6],[x,y+34]],VE,4)}
 forma(k=>{k.moveTo(-56,-326);k.quadraticCurveTo(0,-342,56,-326);k.lineTo(72,-250);k.quadraticCurveTo(0,-232,-72,-250);k.closePath()},V,8);traco([[-30,-300],[-44,-272]],'#8fd069',6);
 caixa(-22,-362,44,36,12,S);traco([[-40,-332],[0,-286],[40,-332]],INK,14);traco([[-40,-332],[0,-286],[40,-332]],'#e9c98f',5);oval(0,-296,13,17,'#8a4b2c',7);oval(-4,-301,3,4,'#d99a5b',0);
 grupo(0,-352,o.cabeca||0,1,()=>{
  if(f>.04){forma(chama(t,f,1),'#e0262f',9);forma(chama(t+.05,f*.74,.95),'#ff7a1f',0);forma(chama(t+.1,f*.44,.92),'#ffd23f',0)}
  else{forma(k=>{k.moveTo(-122,-100);k.bezierCurveTo(-140,-260,-60,-250,-52,-272);k.lineTo(-22,-246);k.lineTo(4,-282);k.lineTo(26,-246);k.lineTo(58,-268);k.bezierCurveTo(64,-240,140,-250,122,-100);k.closePath()},'#4b3538');}
  for(const l of[-1,1]){forma(k=>{k.moveTo(l*104,-128);k.quadraticCurveTo(l*156,-166,l*172,-150);k.quadraticCurveTo(l*160,-96,l*108,-80);k.closePath()},P,8);traco([[l*116,-112],[l*148,-138]],S,6)}
  forma(k=>{k.moveTo(-114,-138);k.bezierCurveTo(-114,-240,114,-240,114,-138);k.bezierCurveTo(116,-46,60,4,0,4);k.bezierCurveTo(-60,4,-116,-46,-114,-138)},P);
  // franja de fogo (ou de carvão)
  const fr=k=>{k.moveTo(-116,-142);k.bezierCurveTo(-112,-250,112,-250,116,-142);k.quadraticCurveTo(98,-168,82,-196);k.quadraticCurveTo(66,-168,46,-164);k.quadraticCurveTo(42,-190,26,-202);k.quadraticCurveTo(8,-172,-14,-168);k.quadraticCurveTo(-18,-192,-34,-202);k.quadraticCurveTo(-56,-172,-78,-166);k.quadraticCurveTo(-80,-188,-90,-190);k.quadraticCurveTo(-104,-166,-116,-142)};
  forma(fr,f>.04?'#ff7a1f':'#4b3538',8);if(f>.04)traco([[-70,-212],[-30,-232],[20,-226]],'#ffd23f',9);
  for(const l of[-1,1]){oval(l*70,-54,22,13,'rgba(235,80,60,.42)',0);for(const d of[0,14])traco([[l*56,-66+d],[l*86,-70+d]],'#2f8f46',6)}
  olho(-46,-108,T,-1);olho(46,-108,T,1);const kc=c.strokeStyle;cenho(-46,-108,-1,o.cenho||0,o.ch||48,15);cenho(46,-108,1,o.cenho2??o.cenho??0,o.ch2||o.ch||48,15);
  traco([[-10,-72],[0,-63],[11,-72]],S,8);boca(0,-38,o.boca,o.ab);if(o.suor)forma(k=>{k.moveTo(100,-186);k.quadraticCurveTo(122,-150,100,-142);k.quadraticCurveTo(80,-150,100,-186)},'#9fdcff',6);
  if(o.lagrima)forma(k=>{k.moveTo(-68,-74);k.quadraticCurveTo(-50,-42,-68,-34);k.quadraticCurveTo(-86,-42,-68,-74)},'#9fdcff',6)});
 braco(om,me,P,P,34,o.le||1,{punho:VE,mao:o.mm,L:74});if(o.item)o.item();braco(od,md,P,P,34,o.ld||-1,{punho:VE,mao:o.mdm,L:74})
 });c.restore()}
function pao(x,y,s=1,r=0){grupo(x,y,r,s,()=>{for(const[a,g]of[[-18,-.18],[14,.14]])grupo(a,-70,g,1,()=>{caixa(-17,-70,34,120,17,'#e0a04f',7);for(const d of[-46,-20])traco([[-8,d],[9,d-9]],'#a8660c',5)});forma(k=>{k.moveTo(-44,-64);k.lineTo(-28,-54);k.lineTo(-12,-64);k.lineTo(6,-54);k.lineTo(24,-64);k.lineTo(44,-56);k.lineTo(38,56);k.lineTo(-38,56);k.closePath()},'#f3e3c0',8);c.save();c.font='400 30px Mao';c.textAlign='center';c.fillStyle='#b3202a';c.fillText('pão',0,16);c.restore()})}
