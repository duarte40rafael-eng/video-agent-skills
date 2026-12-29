# efeitos e trilha do episódio 5. uso: python3 som_ep05.py voz_ep05.wav mix.wav
from som_base import *
def grilos(a,b,v=.035):
    for t in np.arange(a,b-.3,.62):
        q=A(.24);add(t+g.random()*.1,np.sin(pi2*4300*q)*(np.sin(pi2*27*q)>0)*np.hanning(len(q)),v)
def noite(a,b,v=.1):add(a,vento(b-a,v),1);grilos(a,b)
def passos(a,b,p=.35,v=.3):
    for t in np.arange(a,b,p):passo(t,v)
def boing(t,v=.14):add(t,desliza(300,620,.16),v);add(t+.15,desliza(620,260,.25),v)
def ronco(t,d=.9,v=.5):q=A(d);add(t,ru(d,60,700)*(.35+.65*(np.sin(pi2*27*q)>0))*np.hanning(len(q)),v)
def uivo(t,d=1.6,v=.12):
    q=A(d);f=np.interp(q/d,(0,.25,.7,1),(330,640,600,380))*(1+.012*np.sin(pi2*5*q));p=pi2*np.cumsum(f)/SR;add(t,(np.sin(p)+.4*np.sin(2*p)+.15*np.sin(3*p))*np.minimum(1,q*6)*np.minimum(1,(d-q)*4),v)
def rosnado(a,b,v=.5):q=A(b-a);add(a,ru(b-a,50,600)*(.4+.6*(np.sin(pi2*33*q)>0))*np.minimum(1,q*6)*np.minimum(1,(b-a-q)*5),v)
def escrita(k):
    for t in np.arange(T[k]+.05,E[k],.13):add(t,ru(.1,3000,8000)*np.hanning(int(.1*SR)),.09)
def gritos(t,d=.45,v=.1):
    for i in range(4):
        q=A(d);f=(210+i*47)*(1+.35*np.sin(np.pi*q/d));p=pi2*np.cumsum(f)/SR;add(t+i*.03,sum(np.sin(k*p)/k for k in(1,2,3,4))*np.hanning(len(q)),v)
# música do rádio da vó (melodia própria), com som de alto-falante pequeno
RADIO=(392,494,587,494,440,523,659,523,392,494,587,784,740,587,494,392)
def tocaradio(a,b,v=.12,p=.24):
    x=np.zeros(int((b-a+1)*SR))
    for i,t in enumerate(np.arange(0,b-a-.1,p)):
        for f,z in((RADIO[i%16],1),(RADIO[i%16]*1.5,.4)):
            y=nota(f,p*1.6,6);j=int(t*SR);y=y[:len(x)-j];x[j:j+len(y)]+=y*z
    x=x[:int((b-a)*SR)];add(a,bp(x,450,2600)*np.minimum(1,np.linspace(0,b-a,len(x))*4)*np.minimum(1,np.linspace(b-a,0,len(x))*4),v)
def chiado(a,b,v=.1):q=A(b-a);add(a,ru(b-a,1500,6000)*(.5+.5*np.sin(pi2*3.1*q)*np.sin(pi2*.9*q)),v)
def tumtum(a,b,p=1.05,v=.5):
    for t in np.arange(a,b-.2,p):add(t,bat(50,.4,10),v);add(t+.2,bat(44,.4,11),v*.7)
# 1. abertura
noite(0,T[2],.09)
for t in(.3,.62,.94):add(t,bat(95,.3,16),1.1);add(t,ru(.05,500,3000)*np.exp(-A(.05)*50),.5)
add(1.1,rangido(.6),.06);boing(T[1]+.35,.1);add(T[1]+.5,nota(2637,.3,12),.12);add(T[1]+.6,nota(3136,.3,12),.09);ronco(T[1]+.9,.3,.2)
pop(T[2],.2);tada(T[2],(523,784),.12);tada(T[3]+.2)
# 2. dois metros, o favor
for k in(4,5):add(T[k]-.02,bat(52,.8,6),1)
for i in range(8):add(T[4]+i*.06,nota(500+i*90,.05,40),.12)
add(T[5]+.55,nota(3136,.7,6),.16);add(T[5]+.6,nota(4186,.7,6),.1);rosnado(T[5],E[5]+.3,.25)
add(T[6]-.05,bat(48,.8,5),.8);add(T[6]+.2,sopro(.3,300,1500),.2);add(T[7],desliza(520,240,E[7]-T[7]),.1);tique(T[7],T[8]-.1,.14)
pop(T[8]+.15,.2)
for i in range(int((T[11]-T[9]-.1)/.115)):add(T[9]+i*.115,ru(.07,1200,5000)*np.hanning(int(.07*SR)),.38)
add(T[10],sopro(.25,500,3000),.35);boing(T[11]+.25);add(T[11]+.3,nota(220,.5,6),.12)
# 3. plaquinha
add(T[12]+.4,nota(2637,.3,12),.1);add(T[12]+.6,nota(3136,.3,12),.08);add(T[13]-.1,sopro(.35,400,3500),.35);add(T[13]+.35,nota(2637,.6,7),.13);add(T[14],desliza(500,240,.5),.12);add(T[14]+.1,nota(196,.7,5),.13)
# 4. lua cheia, gritos
noite(T[15],T[16],.07);add(T[15]+.3,ru(.9,300,2400)*np.linspace(0,1,int(.9*SR))**2,.25);add(T[15]+1.2,bat(45,.9,4),1.1);uivo(T[15]+1.25,1.15,.13)
for i in range(4):add(T[16]+.1+i*.28,rangido(.14),.04);add(T[16]+.24+i*.28,bat(150,.15,28),.4)
for i in range(3):add(T[17]+i*.16,bat(58,.4,9),.8);gritos(T[17]+i*.16,.42,.07+.02*i)
for i in range(17):add(T[18]+i*.1,bat(130+i*3,.12,26),.35);
for i in range(4):gritos(T[18]+.1+i*.38,.3,.03)
add(T[18]+1.5,desliza(620,180,1.1),.12)
# 5. chutes
add(T[19]+.3,nota(523,.25,10),.1)
for k in(20,21):
    pop(T[k],.2)
    for d in(0,.14):add(T[k]+.24+d,nota(147,.13,8),.3)
pop(T[22],.2);add(T[22]+.2,nota(311,.5,5),.14);rosnado(T[23]+.35,T[24]-.1,.75);add(T[23]+.35,bat(44,.9,4),1);add(T[23]+.8,sopro(.3,400,3000),.3)
# 6. bilhete
add(T[24]-.05,folha(.3),.5);add(T[24]+.85,folha(.6),.7);add(T[25]-.25,sopro(.3,1000,5000),.25);escrita(25);escrita(26);chiado(T[25]+.9,E[25],.05);tocaradio(T[25]+.9,E[25]+.2,.06)
# 7. lembrança
add(T[27]+.25,sopro(1.1,300,1800),.25)
for i,x in enumerate((523,659,784,988,1319)):add(T[28]-.35+i*.07,caixinha(x,1.6),.1)
chiado(T[29]-.05,T[30]-.1,.13);tocaradio(T[28],T[31]-.05,.15)
for i in range(7):q=A(.13);p=pi2*np.cumsum(230-60*q/.13)/SR*np.ones(len(q));add(T[30]+.35+i*.19,sum(np.sin(k*(pi2*np.cumsum(200-300*q)/SR))/k for k in(1,2,3))*np.hanning(len(q)),.1)
# 8. o nome
for k in(31,32):add(T[k]-.05,bat(50,.5,8),.6);add(T[k]+.05,caixinha((523,659)[k-31]),.12)
tada(T[33],(523,659,784,1047),.2);add(T[33]-.02,bat(60,.6,7),1)
for i in range(7):add(T[33]+.45+i*.065,ru(.05,3000,8000)*np.hanning(int(.05*SR)),.2)
add(T[34]+.35,desliza(400,150,.45),.12);add(T[34]+.8,bat(42,1,4),1.4)
add(T[35],desliza(300,1000,.62),.14);add(T[35],sopro(.95,500,4500),.5);pop(T[35]+.6,.4)
for i,x in enumerate((784,988,1175,1568)):add(T[35]+.62+i*.07,caixinha(x),.1)
add(T[36]+.1,nota(2637,.4,10),.1)
for t in(T[36]+1.1,T[37]+1.9):add(t,sopro(.35,700,2500),.12)
# 9. pago
L=T[39]-T[38];add(T[38],ru(L,100,500)*np.linspace(0,1,int(L*SR))**2,.35);carimbo(T[39]-.02,1.5);add(T[40],sopro(.25),.25);add(T[40]+.3,nota(988,.15,20),.2);add(T[40]+.38,nota(1319,.6,6),.2)
# 10. a porta, a voz
add(T[41]-.1,rangido(.5),.04)
for x in(.5,1.6,2.9):
    for i in range(3):add(T[41]+x+i*.13,desliza(2300+i*200,3100,.09),.045)
pop(T[43]+.15,.2)
for i,x in enumerate((523,659,784)):add(T[43]+.35+i*.2,caixinha(x,1),.1)
t=A(.7);add(T[44]-.1,np.sin(pi2*np.cumsum(500*np.exp(-t*3.2))/SR)*np.exp(-t*2.5),.2);add(T[44]+.35,bat(44,.9,4),.8);tumtum(T[45],T[46]-.1,1,.5)
# 11. a conta
add(T[46]+.1,folha(.4),.5);pop(T[47]+.3,.2)
for k in range(4):
    add(T[48+k],bat(90,.3,14),.6);x=T[48+k]+(E[48+k]-T[48+k])*(.5 if k<2 else .35);add(x+.02,nota((784,659,523,440)[k],.5,6),.13);add(x+.3,ru(.2,1500,6000)*np.hanning(int(.2*SR)),.35)
F=T[51]+.95;add(F-.02,bat(42,1,4),1.2);add(F+.45,ru(.25,1500,6000)*np.hanning(int(.25*SR)),.45)
# 12. a pergunta
tumtum(T[52],T[54]-.1,.95,.65);add(T[53]+.5,desliza(300,150,1.4),.06);add(T[54]+.1,sopro(.5,400,2500),.2)
add(E[54]+.15,sopro(.7,200,1100),.3);tumtum(T[55],E[55]+.8,1.15,.5)
for i,x in enumerate((988,784,659,494)):add(E[55]+.05+i*.24,caixinha(x),.11)
carimbo(E[55]+1.07,1)
# trilha
cama(0,T[1],(65.4,69.3,98),.05);baixo(T[1],T[2]-.1,(98,123.5,110,123.5),.14,160);baixo(T[2],T[4]-.1,(98,110,123.5,110),.15,170)
cama(T[4]-.05,T[8],(73.4,98,146.8),.045);baixo(T[8],T[11]-.05,(98,123.5,147,123.5),.15,176);cama(T[12],T[15]-.1,(110,130.8,164.8),.036)
baixo(T[15],T[18]+1.5,(82.4,98,110,98),.16,172);cama(T[18]+1.4,T[19],(98,116.5,146.8),.04);baixo(T[19],T[22]-.05,(98,123.5,110,123.5),.15,170);baixo(T[23]+.8,T[24]-.1,(73.4,87.3,98,87.3),.13,180)
cama(T[24],T[27],(130.8,164.8,196),.036);cama(T[27],T[31],(130.8,164.8,196,246.9),.035);cama(T[31]-.05,T[33]-.05,(98,146.8,196),.036)
baixo(T[33],T[34]-.1,(130.8,164.8,196,164.8),.16,184);cama(T[34],T[38]-.1,(130.8,164.8,196,261.6,329.6),.045)
baixo(T[40],T[41]-.1,(98,123.5,147,123.5),.13,168);cama(T[41],T[44],(130.8,164.8,196,261.6),.04);cama(T[45],T[48]-.05,(98,116.5,146.8),.032)
for k in range(4):cama(T[48+k]-.02,T[49+k],((110,130.8,164.8),(98,130.8,164.8),(87.3,110,130.8),(82.4,98,123.5))[k],.042)
cama(T[52],T[54],(73.4,87.3,110,146.8),.045);cama(E[55]+.6,D,(61.7,73.4,92.5,130.8),.045)
mistura()
