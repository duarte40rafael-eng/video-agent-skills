# efeitos e trilha do episódio 4. uso: python3 som_ep04.py voz_ep04.wav mix.wav
from som_base import *
def grilos(a,b,v=.035):
    for t in np.arange(a,b-.3,.62):
        q=A(.24);add(t+g.random()*.1,np.sin(pi2*4300*q)*(np.sin(pi2*27*q)>0)*np.hanning(len(q)),v)
def noite(a,b,v=.1):add(a,vento(b-a,v),1);grilos(a,b)
def passos(a,b,p=.35,v=.3):
    for t in np.arange(a,b,p):passo(t,v)
def passaro(t,v=.07):
    for i in range(3):add(t+i*.13,desliza(2300+i*200,3100,.09),v)
def boing(t,v=.14):add(t,desliza(300,620,.16),v);add(t+.15,desliza(620,260,.25),v)
def choro(a,b,v=.05):
    for t in np.arange(a,b-.3,.55):
        q=A(.45);f=520+140*np.sin(np.pi*q/.45);p=pi2*np.cumsum(f*(1+.03*np.sin(pi2*9*q)))/SR;add(t,(np.sin(p)+.6*np.sin(2*p)+.4*np.sin(3*p))*np.hanning(len(q)),v)
def ronco(t,d=.9,v=.5):q=A(d);add(t,ru(d,60,700)*(.35+.65*(np.sin(pi2*27*q)>0))*np.hanning(len(q)),v)
# melodia própria de ninar (não é a cantiga): caixinha de música
NINA=(523,659,784,659,587,698,880,698,659,784,988,784,587,523,494,523)
def ninar(a,b,v=.1,p=.5,o=None):
    for i,t in enumerate(np.arange(a,b-.2,p)):add(t,caixinha(NINA[i%16]),v,o)
def tumtum(a,b,p=1.05,v=.5):
    for t in np.arange(a,b-.2,p):add(t,bat(50,.4,10),v);add(t+.2,bat(44,.4,11),v*.7)
# 1. abertura
noite(0,T[3],.09);ninar(.1,T[1],.11,.42);add(1.2,desliza(180,320,.8),.09);add(T[1]-.05,bat(55,.7,6),.9);add(T[1]+.1,rangido(.5),.02)
for i in range(16):add(T[2]+i*.06,ru(.05,2500,7000)*np.hanning(int(.05*SR)),.35)
pop(T[3],.2);tada(T[3],(523,784),.12);tada(T[4]+.05)
# 2. portão, sono
passaro(T[5]);add(T[5]+.5,nota(392,.4,7),.14);add(T[5]+.75,nota(370,.6,5),.14);passos(T[6],T[7]-.1,.33,.28);add(T[6],rangido(.5),.03)
pop(T[7]+.25,.25);boing(T[7]+.6,.09);add(T[8]+.6,nota(1800,.05,90),.4);grilos(T[8],T[9])
for t in(T[8]+.8,):add(t,sopro(.7,200,1200),.2)
# 3. três da manhã
for i in range(3):add(T[9]+i*.33,nota(1047,.1,18),.16)
add(T[10]-.1,vento(T[11]-T[10],.12),1);add(T[10],nota(98,1.4,2),.2);add(T[10]+1.13,nota(2000,.05,90),.45);add(T[10]+1.16,bat(48,.8,5),1)
for x in(116.5,123.5,164.8):add(T[10]+1.16,nota(x,1.2,2.4),.16)
tada(T[11]+.25,(392,494,587),.13);boing(T[11]+.7)
add(T[12]+.15,desliza(500,1000,.2),.12);add(T[12]+.4,bat(80,.3,12),.5);tique(T[13],T[14]-.1,.2,.33);add(T[13]+.6,caixinha(784),.09)
add(T[14]+.35,sopro(.45,500,4000),.5);tumtum(T[15]-.1,T[16],.7,.5)
add(T[16]+.15,sopro(E[16]-T[16],200,1600),.6)
add(T[17]+.3,nota(523,.25,10),.12);pop(T[18],.25);add(T[18]+.55,ru(.35,900,5000)*np.hanning(int(.35*SR)),.25);pop(T[18]+.65,.2);add(T[18]+.6,desliza(420,220,.5),.09)
# 4. me chamam
add(T[19]+.1,nota(659,.35,9),.1);add(T[20]-.03,bat(60,.5,8),.9)
noite(T[21],T[23],.05)
for i in range(18):add(T[21]+i*.11,caixinha(NINA[(i*5)%16]*(1 if i%2 else 1.5),1),.045+.003*i)
ninar(T[23],T[24]-.1,.09,.32);noite(T[24],T[25],.05);passos(T[24],T[25],.35,.35);choro(T[25],T[26]-.1,.07)
for i in range(8):add(T[25]+i*.21,ru(.07,3000,9000)*np.hanning(int(.07*SR)),.3)
for i in range(5):add(T[26]+i*.09,desliza(700-i*30,560,.07),.09)
add(T[27]-.02,ru(.12,600,5000)*np.linspace(1,0,int(.12*SR)),.4);add(T[27]+.3,nota(65.4,2.2,1.2),.3);add(T[27]+.3,nota(69.3,2.2,1.2),.25);add(T[28]+.1,nota(330,.3,9),.1);add(T[28]+.5,desliza(300,170,.35),.09)
# 5. sete anos
for i in range(7):add(T[29]+.1+i*.2,nota((392,440,494,523,587,659,784)[i],.3,10),.13)
add(T[30]+.15,ru(.45,1500,6000)*np.hanning(int(.45*SR)),.3);carimbo(T[30]+.6,.5)
boing(T[31]+.1,.1);add(T[31]+.75,nota(988,.15,20),.2);add(T[31]+.95,desliza(500,1200,.4),.13)
add(E[33]-.5,nota(440,.5,6),.05)
for k in(34,35,36):
    for t in np.arange(T[k]+.05,E[k],.13):add(t,ru(.1,3000,8000)*np.hanning(int(.1*SR)),.09)
pop(T[35]+.7,.2);add(T[35]+.7,caixinha(784),.1);add(T[35]+.9,caixinha(988),.1)
# 6. não canta mais; o Saci canta
for i,x in enumerate((440,392,311)):add(T[37]+1+i*.25,nota(x,.4,8),.12)
add(T[37]+.9,ru(.6,900,3500)*np.hanning(int(.6*SR)),.12)
for i in range(2):add(T[38]+.25+i*.45,ru(.35,1500,4500)*np.hanning(int(.35*SR)),.25)
for i,x in enumerate((262,277,247,294)):q=A(.5);p=pi2*np.cumsum(x*2*(1+.05*np.sin(pi2*7*q)))/SR;add(T[39]+.25+i*.3,(np.sign(np.sin(p))*.4+np.sin(p*1.06))*np.hanning(len(q)),.12)
add(T[40]-.05,quebra(),.35);add(T[40]+.3,bat(60,.4,9),.6);add(T[41],rangido(.35),.05);add(T[41]+.35,desliza(400,1300,.45),.16);add(T[41]+.83,bat(120,.3,14),.9)
# 7. bilhete e lembrança
add(T[42]-.05,folha(.3),.5);add(T[42]+1.35,folha(.6),.7);add(T[43]-.3,sopro(.35,1000,5000),.25)
for k in(43,44):
    for t in np.arange(T[k],E[k],.13):add(t,ru(.1,3000,8000)*np.hanning(int(.1*SR)),.09)
add(T[45]+.3,caixinha(1047),.13);add(T[45]+.42,caixinha(1319),.13)
ninar(T[46]-.1,T[48]-.1,.1,.4)
for t in np.arange(T[46],T[47],1.05):add(t,rangido(.5),.018)
pop(T[47],.2);add(T[48]+.7,ru(.5,1500,6000)*np.hanning(int(.5*SR)),.3);add(T[48]+1.2,nota(196,.5,6),.13)
# 8. cuidar
for i,x in enumerate((523,659,784,1047,1319)):add(T[52]+.8+i*.16,caixinha(x,1.8),.12)
add(T[53]+.75,nota(880,.6,6),.05);add(T[54]-.2,sopro(.4,200,1200),.12)
add(T[55]-.15,sopro(.6,500,3000),.3);add(T[55],vento(T[58]-T[55],.07),1);tumtum(T[55]+.2,T[58],1.05,.5)
for t in np.arange(T[56],T[58]-.5,1.65):add(t,sopro(.75,700,3000),.13)
for i in range(4):add(T[57]+i*.52,caixinha((784,880,988,1175)[i],1),.11)
add(T[59]+.5,sopro(.8,150,900),.3);add(T[61]+1.6,nota(110,1.6,1.8),.2);add(T[61]+1.6,nota(116.5,1.6,1.8),.16);boing(T[62]+.8,.09)
# 9. pago, ronco
L=T[64]-T[63];add(T[63],ru(L,100,500)*np.linspace(0,1,int(L*SR))**2,.35);carimbo(T[64]-.02,1.5);add(T[65],sopro(.25),.25);add(T[65]+.3,nota(988,.15,20),.2);add(T[65]+.38,nota(1319,.6,6),.2)
for i in range(3):
    t=T[66]+i*1.848
    if t<T[68]-.5:ronco(t,.95,.6);add(t+.1,bat(40,.8,4),.7)
add(T[67]+1.05,ru(.25,400,4000)*np.hanning(int(.25*SR)),.5);pop(T[67]+1.1,.25)
# 10. manhã e sonho
for x in(.1,.9,1.8):passaro(T[68]+x,.05)
add(T[68]+1.4,nota(2093,.2,18),.08);add(T[69]-.1,sopro(1.2,500,3500),.3)
for i in range(7):add(T[69]+i*.17,caixinha((523,659,784,988,1047,1319,1568)[i],1.4),.07)
add(T[70]+.1,nota(220,.6,5),.13);t=A(1);add(T[71]-.05,np.sin(pi2*np.cumsum(400*np.exp(-t*3.2))/SR)*np.exp(-t*2),.25);add(T[71]+.55,bat(45,.9,4),.8)
add(T[72]+.4,nota(98,1.6,1.6),.16)
# 11. o Cobrador
add(T[73],vento(T[77]-T[73],.16),1)
for k in(73,74,75):add(T[k],bat(46,1,4),1)
for x in(65.4,69.3,92.5):add(T[73]+.2,nota(x,3.2,.8),.16)
for i in range(4):add(T[73]+.3+i*.3,bat(150,.15,28),.35)
add(T[75],ru(1.2,300,2400)*np.linspace(0,1,int(1.2*SR))**2,.22);carimbo(T[76]+.55,2);add(T[76]+.55,bat(38,1.2,3),1)
for x in(61.7,65.4,87.3,123.5):add(T[76]+.6,nota(x,2,1.4),.15)
add(T[77]+.12,ru(.1,600,5000)*np.linspace(1,0,int(.1*SR)),.35);tumtum(T[78],T[79]-.1,.9,.7)
add(T[79]-.1,sopro(1,500,3500),.25)
for i in range(5):add(T[79]+i*.17,caixinha((523,659,784,988,1047)[i]),.06)
for i in range(6):add(T[79]+1+i*.12,ru(.1,1500,7000)*np.exp(-A(.1)*40),.5+.08*i)
add(T[80]-.05,quebra(),.7);add(T[80]-.05,bat(40,1.3,3),1.2)
for x in(61.7,65.4,87.3,92.5):add(T[80],nota(x,3.5,.8),.17)
for i,x in enumerate((1175,988,880,740)):add(E[80]+.1+i*.24,caixinha(x),.12)
carimbo(E[80]+1.17,1)
# trilha
cama(0,T[1],(130.8,164.8,196),.04);cama(T[1]-.05,T[3],(73.4,98,146.8),.05);baixo(T[3],T[5]-.1,(98,110,123.5,110),.15,170)
cama(T[5],T[7],(110,130.8,164.8),.04);baixo(T[7],T[8]-.1,(98,123.5,110,123.5),.12,150);cama(T[8],T[11]-.05,(65.4,69.3,98),.045)
baixo(T[11],T[14],(82.4,98,110,98),.15,168);cama(T[14],T[16]+.2,(110,130.8,155.6),.036);baixo(T[17],T[20],(98,123.5,110,123.5),.12,146);baixo(T[20],T[24],(98,110,123.5,146.8),.15,180)
baixo(T[24],T[26]-.1,(73.4,87.3,98,87.3),.13,130);baixo(T[26],T[27]-.05,(98,123.5,147,123.5),.15,180);baixo(T[29],T[32]-.1,(98,110,123.5,110),.12,152)
cama(T[32]-.1,T[34],(110,130.8,164.8,196),.042);baixo(T[34],T[37]-.1,(98,123.5,110,123.5),.11,144);cama(T[37],T[39]-.1,(110,130.8,155.6),.034)
baixo(T[39],T[40]-.08,(130.8,138.6,123.5,146.8),.2,200);baixo(T[41],T[42]-.1,(98,110,123.5,110),.13,170)
cama(T[42],T[45],(130.8,164.8,196),.036);cama(T[45],T[49],(98,146.8,196,246.9),.042);cama(T[49]-.1,T[55]-.1,(130.8,164.8,196,261.6,329.6),.045);ninar(T[53]+.2,T[55]-.3,.055,.5,mu)
cama(T[55]-.1,T[58],(110,130.8,164.8,246.9),.042);cama(T[58]+.4,T[62],(98,116.5,146.8),.034);baixo(T[62],T[63]-.1,(98,123.5,110,123.5),.13,150)
baixo(T[65],T[68]-.1,(98,123.5,147,123.5),.13,168);baixo(T[68],T[69]-.1,(98,110,123.5,110),.11,140);cama(T[69]-.1,T[70]-.05,(130.8,196,246.9,329.6),.05)
cama(T[71]+.5,T[73],(73.4,77.8,110),.04);cama(T[73],T[79]-.1,(61.7,65.4,92.5),.05);cama(T[79]-.1,T[80]-.1,(130.8,185,246.9),.04);cama(T[80],D,(61.7,73.4,92.5,130.8),.05)
mistura()
