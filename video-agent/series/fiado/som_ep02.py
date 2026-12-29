# efeitos e trilha do episódio 2. uso: python3 som_ep02.py voz_ep02.wav mix.wav
from som_base import *
def gota(t,v=.12):f=600+g.integers(700);add(t,desliza(f,f*1.9,.07),v)
def splash(t,v=.5,d=.6):q=A(d);add(t,ru(d,400,5000)*np.exp(-q*7)*np.minimum(1,q*60),v);[gota(t+.05+i*.07,v*.2) for i in range(4)]
def rio(a,b,v=.12):L=b-a;q=A(L);add(a,ru(L,250,1300)*(.6+.4*np.sin(pi2*.4*q))*np.minimum(1,q*3)*np.minimum(1,(L-q)*3),v)
# voz cantada: harmônicos passando por vogais. erro = quanto desafina (semitons), tremor = vibrato
def cantora(ns,ds,erro=0,tremor=.012,v=.2,sem=1,racha=()):
    z=np.random.default_rng(sem);f=np.concatenate([np.full(int(d*SR),n*2**(z.uniform(-1,1)*erro/12)) for n,d in zip(ns,ds)]);k=int(.07*SR);f=np.convolve(np.pad(f,k,'edge'),np.ones(k)/k,'same')[k:-k];t=np.arange(len(f))/SR
    lento=np.interp(t,np.arange(0,t[-1]+1,.23),z.uniform(-1,1,len(np.arange(0,t[-1]+1,.23))));f=f*2**(lento*erro*.45/12)*(1+tremor*np.sin(pi2*(5.6+.8*lento)*t))
    for a,b in racha:f=np.where((t>a)&(t<b),f*1.75,f)
    p=pi2*np.cumsum(f)/SR;ab=.5+.5*np.sin(pi2*t/(sum(ds)/len(ds))*.5);x=0
    for h in range(1,17):
        fh=f*h;am=sum(w*np.exp(-((fh-F)/B)**2) for F,B,w in((480+420*ab,170,1),(1050+350*ab,220,.6),(2850,380,.35)));x=x+np.sin(h*p)*(am+.03)/h**.35
    x=(x+ru(len(x)/SR+.01,2500,6000)[:len(x)]*.05)*np.minimum(1,t*9)*np.minimum(1,(t[-1]-t)*7);x/=np.abs(x).max();y=np.zeros(len(x)+SR)
    for i,a in((0,1),(.07,.25),(.13,.18),(.21,.12)):j=int(i*SR);y[j:j+len(x)]+=x*a
    return y*v
# 1. navio, cozinha, Saci
rio(0,T[2],.16);add(T[1]-.15,cantora([587,698,880,784],[.35,.3,.45,.6],.1,.012,.2),1)
t=A(1.5);add(.5,np.sign(np.sin(pi2*np.cumsum(120+30*np.sin(pi2*2.3*t))/SR))*np.hanning(len(t)),.05);splash(T[1]+.6,.7,1);add(T[1]+.55,bat(60,.6,7),.8)
splash(T[2]-.03,.5);rio(T[2],T[3],.1);add(T[2]+.2,miau(.01),0)
tada(T[3],(523,784),.13);tada(T[4]+.05)
carimbo(T[5]+.62,1.4);add(T[6],sopro(.25),.25);add(T[6]+.35,nota(988,.15,20),.2);add(T[6]+.43,nota(1319,.6,6),.2)
add(T[7],ru(.45,2500,7000)*np.hanning(int(.45*SR)),.2)
for i in range(7):gota(T[7]+.3+i*.13,.16)
# 2. a chegada
rio(T[8]-.1,T[9],.2)
for i in range(9):gota(T[8]+g.random()*2,.14)
add(T[8]+1.25,desliza(220,520,.3),.2);splash(T[8]+1.3,.3)
add(T[9]-.15,bat(70,.6,7),1);add(T[9]-.15,ru(1.6,200,3500)*np.exp(-A(1.6)*1.8),1);splash(T[9]+.3,.6,1)
splash(T[10]+.3,.6);add(T[10]+.32,bat(120,.2,22),.6);rio(T[10],T[13],.07)
for i in range(4):add(T[11]+.05+i*.26,ru(.2,1800,6500)*np.hanning(int(.2*SR)),.28);add(T[11]+.1+i*.26,caixinha(1568+i*196,.7),.06)
add(T[13]+.55,nota(784,.4,8),.13)
L=1.4;q=A(L);add(T[14]+.1,ru(L,200,2200)*(q/L)**2,.5);add(T[14]+.1,desliza(200,700,L),.12);add(T[14]+1.0,bat(80,.4,10),.8)
rio(T[15],T[23],.06);gota(T[15]+.3);gota(T[15]+.7);add(T[16],nota(659,.35,9),.13)
add(T[17],bat(200,.08,45),.5);add(T[17]+.12,bat(200,.08,45),.5);add(T[18]+.05,nota(523,.4,7),.12);add(T[18]+.25,nota(698,.5,6),.12)
add(T[19],nota(196,.5,6),.2);add(T[19]+.25,nota(185,.6,5),.2)
for x in np.arange(T[20]+.1,T[20]+1.2,.12):add(x,ru(.1,3000,8000)*np.hanning(int(.1*SR)),.17)
# 3. presentes
pop(T[21]+.15);add(T[21]+.25,caixinha(1568),.12)
for i in range(12):add(T[22]+i*.05,caixinha(880*2**(i/12),.6),.09)
tada(T[22]+.4,(523,659,784,1047),.13);pop(T[23]+.15);add(T[24],bat(300,.12,30),.7);add(T[24]+.1,bat(260,.12,30),.5);add(T[24]+.2,nota(247,.5,6),.15)
add(T[25]+.45,bat(60,.5,8),.8);add(T[25]+.5,sopro(.6,800,4000),.35)
for x in(98,103.8):add(T[25]+.45,nota(x,1,2.4),.25)
rio(T[26]-.05,T[27],.25);splash(T[26]+.2,.4);add(T[27],sopro(.8,500,3000)*np.linspace(.3,1,int(.8*SR)),.5)
# 4. ela cantou
c0=T[28]+.5;ns=[587,698,880,784,932,622];ds=[.3,.28,.62,.33,.3,1.05];add(c0,cantora(ns,ds,1.5,.05,1,7,((.95,1.08),(2.05,2.25))),.85)
add(c0,bat(55,.8,5),1);t=A(2.8);add(c0,np.sin(pi2*2637*t*(1+.004*np.sin(pi2*7*t)))*np.minimum(1,t*2)*np.minimum(1,(2.8-t)*5),.035)
# 5. a lenda
add(T[29]-.05,folha(.3),.5);add(T[29],caixinha(587),.12);add(T[29]+.25,caixinha(880),.12);rio(T[29],T[33],.07);add(T[30],cantora([587,698,659],[.35,.35,.5],.9,.04,.13,3),1)
for i in range(3):add(T[31]+i*.28,desliza(900,300,.4),.14);splash(T[31]+.68+i*.28,.6)
carimbo(T[32]+.18,1.2);t=A(T[34]-T[33]);add(T[33]-.05,ru(len(t)/SR,60,260)*np.minimum(1,t*4)*np.minimum(1,(t[-1]-t)*4),.6)
for i in range(16):add(T[33]+g.random()*1.8,desliza(260+g.integers(300),700+g.integers(400),.08),.12)
for i in range(3):add(T[34]+i*.12,nota(2600+i*300,.06,60),.2)
add(T[34]+.4,quebra(),.7);add(T[35]+.1,desliza(700,380,.35),.12);add(T[35]+.55,desliza(620,330,.45),.12)
pop(T[35]+.75);add(T[36],desliza(500,650,.2),.1);tada(T[37]+.2,(659,784,988),.1);add(T[37]+.9,ru(.8,60,300)*(.5+.5*np.sign(np.sin(pi2*24*A(.8)))),.25)
add(T[38],miau(.7)[::-1],.3);add(T[38],ru(.6,3000,9000)*np.hanning(int(.6*SR)),.4);add(T[38],bat(70,.4,10),.8)
# 6. entendeu
rio(T[39]-.1,T[41],.25);splash(T[39]+.3,.4);add(T[39]+.1,cantora([880,784,932,698,831],[.4,.4,.5,.4,1.6],1.3,.045,.16,9),1);add(T[41],bp(cantora([880,784,932],[.5,.5,.7],1.3,.045,1,5),60,420),.5)
add(T[42]+.3,bat(90,.3,14),.7);tada(T[42]+.3,(784,988,1319),.15);rio(T[43],T[45]-.4,.05);add(T[44]-.05,bat(50,.7,6),.5)
# 7. silêncio
add(T[45]-.42,sopro(.25,300,5000)[::-1],.35);add(T[45]-.2,bat(45,.9,5),.7);gota(T[46]+.35,.2);gota(T[47]-.1,.1);add(T[47]+.1,rangido(.35),.03);add(T[47]+.7,rangido(.3),.03)
add(T[48]+.3,desliza(440,220,.9),.08);rio(T[50],T[51],.07);add(T[51]+.1,bat(180,.15,25),.4);add(T[52]-.05,nota(1200,.2,25),.25);add(T[52]+.1,ru(.4,3000,9000)*np.hanning(int(.4*SR)),.25);tada(T[52]+.3,(392,494,587),.1);add(T[53]-.05,sopro(.35,1000,5000),.3)
for k in(53,54,55,56):
    for t in np.arange(T[k],E[k],.13):add(t,ru(.1,3000,8000)*np.hanning(int(.1*SR)),.1)
# 8. as duas
rio(T[57],T[61],.06);add(T[59]+.05,cantora([392,440,494],[.3,.3,.5],.3,.015,.09,2),1)
nd=[494,440,392,440,494,587];dd=[.36,.3,.3,.3,.36,.7]

s0=E[60]-.35;add(s0,cantora(nd,dd,.8,.03,1,11),.24);add(s0+.05,cantora([n*.5 for n in nd],dd,.9,.025,1,12),.26)
add(T[62]+.1,nota(784,.3,9),.13);add(T[62]+.25,nota(988,.5,6),.13)
# 9. pago e ralo
L=T[64]-T[63];add(T[63],ru(L,100,500)*np.linspace(0,1,int(L*SR))**2,.35);carimbo(T[64]-.02,1.5);add(T[65],sopro(.25),.25);add(T[65]+.3,nota(988,.15,20),.2);add(T[65]+.38,nota(1319,.6,6),.2)
rio(T[66],T[68],.22);L=1.5;q=A(L);add(T[67]-.05,ru(L,200,1400)*(.5+.5*np.sin(pi2*np.cumsum(3+7*q)/SR))*np.minimum(1,(L-q)*4),.45);add(T[67],desliza(900,180,1.2),.13);add(T[67]+1.2,desliza(180,620,.12),.3)
# 10. madrugada
for x in np.arange(T[68],T[80],1.7):gota(x+.3,.06)
add(T[70]+.05,sopro(.8,900,3500),.22)
for i in range(3):add(T[71]+.1+i*.28,sopro(.24,1200,4500),.25)
add(T[72]+.25,desliza(700,150,1),.12);add(T[72]+1.0,ru(.4,2500,8000)*np.hanning(int(.4*SR)),.1)
for x in(98,103.8):add(T[72]+.2,nota(x,2,1.4),.17)
for k in(73,74):add(T[k],ru(.35,3000,8000)*np.hanning(int(.35*SR)),.2);add(T[k]+.45,ru(.22,2000,7000)*np.hanning(int(.22*SR)),.35);add(T[k]+.45,bat(110,.2,22),.4)
pop(T[75]+.5);add(T[76],rangido(.4),.03);add(T[76]+.7,nota(147,2.4,1.2),.2);add(T[76]+.7,nota(155.6,2.4,1.2),.13)
for x in(65.4,69.3,98,138.6):add(E[78]-.45,nota(x,2.4,1.1),.2)
add(T[79]+.3,ru(.5,2500,7000)*np.hanning(int(.5*SR)),.13)
# 11. a mão
t=A(T[83]-T[82]+.4);add(T[82],np.sin(pi2*120*t)*.5*np.minimum(1,t*3)+.25*np.sin(pi2*240*t)*np.minimum(1,t*3),.09);add(T[83]-.45,desliza(400,1500,1.3),.09)
for i,x in enumerate((1175,988,880,740)):add(T[83]+i*.28,caixinha(x),.15)
for x in(73.4,77.8,110,155.6):add(T[83]-.05,nota(x,3.2,.9),.22)
carimbo(E[83]+.92,1)
# trilha
cama(0,T[2],(73.4,110,146.8,174.6),.05);baixo(T[2],T[5],(98,110,123.5,110),.15,170);baixo(T[5],T[8]-.1);cama(T[8]-.1,T[9]-.15,(73.4,77.8,110),.05);baixo(T[9]-.1,T[13],(73.4,87.3,98,87.3),.17,190)
baixo(T[13],T[19],(82.4,98,123.5,98),.12,150);baixo(T[19],T[25]+.4,(98,123.5,110,123.5),.14,176);cama(T[26],T[28]+.3,(73.4,77.8,110),.05)
baixo(T[29],T[33],(87.3,110,130.8,110),.12,140);baixo(T[34],T[39],(98,110,123.5,110),.15,184);baixo(T[39],T[42]+.2,(73.4,77.8,73.4,82.4),.17,210,False);cama(T[42]+.4,T[45]-.35,(130.8,164.8,196),.035)
A1,A2=T[48],T[61];cama(A1,T[53],(146.8,174.6,220),.04);cama(T[53],T[57],(130.8,164.8,196,246.9),.036);cama(T[57],A2,(98,146.8,196,246.9),.036)
for i,t in enumerate(np.arange(A1+.3,T[59],.62)):add(t,caixinha((587,698,880,698,523,659,784,659)[i%8]),.07,mu)
baixo(T[61]-.05,T[63],(98,123.5,110,123.5),.14,160);baixo(T[65],T[68],(98,123.5,147,123.5),.14,176)
cama(T[68],T[73],(110,130.8,164.8),.035);cama(T[73],T[80],(65.4,69.3,98,123.5),.045);cama(T[80],D,(73.4,87.3,110,138.6),.045)
mistura()
