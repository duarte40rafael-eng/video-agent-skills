# efeitos e trilha do episódio 3. uso: python3 som_ep03.py voz_ep03.wav mix.wav
from som_base import *
def fogo(a,b,v=.2):
    L=b-a;q=A(L);x=ru(L,90,900)*(.6+.4*ru(L,.5,9)/.05*0+.3*np.sin(pi2*3.1*q));i=0
    for _ in range(int(L*16)):
        k=int(g.random()*max(1,len(x)-900));x[k:k+400]+=ru(400/SR,1500,7000)[:400]*np.linspace(1,0,400)*(.6+g.random())
    add(a,x*np.minimum(1,q*5)*np.minimum(1,(L-q)*4),v)
def acende(t,v=.6,d=.9):q=A(d);add(t,ru(d,150,3500)*np.minimum(1,q*9)*np.exp(-q*3.2),v);add(t,desliza(110,330,d*.7),v*.35)
def grilos(a,b,v=.035):
    for t in np.arange(a,b-.3,.62):
        q=A(.24);add(t+g.random()*.1,np.sin(pi2*4300*q)*(np.sin(pi2*27*q)>0)*np.hanning(len(q)),v)
def passos(a,b,p=.35,v=.3):
    for t in np.arange(a,b,p):passo(t,v)
def lama(t,v=.3):add(t,ru(.12,150,1400)*np.hanning(int(.12*SR)),v*1.6);add(t+.02,desliza(260,140,.1),v*.6)
def passaro(t,v=.07):
    for i in range(3):add(t+i*.13,desliza(2300+i*200,3100,.09),v)
def noite(a,b,v=.1):add(a,vento(b-a,v),1);grilos(a,b)
# 1. mata, padaria, Saci
noite(0,T[2],.14);fogo(0,T[2],.16);acende(.02,.5);add(.05,bat(60,.6,7),.8);pop(.3,.2);pop(1.1,.2);add(T[1],desliza(420,300,.5),.08)
noite(T[2],T[4],.08);passos(T[2],T[3]+.3,.3);add(T[3]+.35,desliza(500,900,.25),.16);add(T[3]+.45,nota(247,.5,6),.15)
tada(T[4],(523,784),.13);tada(T[5]+.05)
# 2. a mão, a franja
for x in(73.4,77.8,110):add(T[6],nota(x,1.6,1.6),.2)
passaro(T[7]);passaro(T[7]+1);tada(T[7]+.9,(784,988,1319),.09);add(T[8]+.35,sopro(.4,900,4000),.2);pop(T[8]+.4,.2)
add(T[9]+.1,assobio([784,880,988,880,784,659,784],.22),.05);add(T[10]+.7,bat(160,.2,20),.5);pop(T[10]+.85)
# 3. pegadas
noite(T[11],T[15],.07)
for i in range(7):lama(T[11]+.1+i*.4,.32)
add(T[12]+.2,rangido(.45),.03);add(T[13]+.3,nota(196,.6,5),.14)
for x in(65.4,69.3,98):add(T[14]-.1,nota(x,1.8,1.4),.24)
add(T[14]-.1,bat(48,.8,5),1);fogo(T[14],T[15],.22);acende(T[15]-.03,.8);add(T[15],bat(60,.5,8),.8);tada(T[15]+.3,(392,494,587),.12);fogo(T[15],T[17],.12)
add(T[16]+.15,desliza(300,620,.22),.18);add(T[16]+.4,desliza(620,300,.22),.18);pop(T[16]+.2,.2)
fogo(T[17],T[19],.09);add(T[17]+.25,nota(147,.6,5),.18);tique(T[18],T[19]-.1,.2,.33);add(T[18]+.9,caixinha(784),.09)
add(T[19]+.4,nota(659,.35,9),.12);add(T[20]+.1,desliza(420,220,.6),.09);add(T[22]+.1,folha(.25),.45)
# 4. voltas na padaria
noite(T[23],T[25],.05);d=(T[25]-T[23])/3
for i in range(3):add(T[23]-.05+i*d,sopro(.35,500,3500),.3);add(T[23]+i*d,nota((523,587,659)[i],.35,8),.16);passos(T[23]+i*d+.1,T[23]+(i+1)*d-.1,.17,.25)
add(T[26]+.1,nota(988,.5,6),.08);add(E[26]-.1,bat(70,.5,8),.7)
# 5. explode
acende(T[27]+.3,1.2,1.7);fogo(T[27]+.3,T[30],.4);add(T[27]+.55,bat(45,1,4),1);add(T[27]+.3,desliza(90,520,.9),.25)
add(T[28]-.03,bat(60,.4,10),1);add(T[29]-.03,bat(52,.7,7),1.2);acende(T[29],.7)
add(T[30],nota(110,.8,4),.12);tada(T[31],(659,784,988),.13)
for i in range(6):add(T[31]+i*.09,desliza(700-i*30,560,.07),.09)
acende(T[32]+.35,.5,.5);fogo(T[32]+.4,T[33],.2);add(T[32]+1,desliza(500,1100,.35),.2)
# 6. mapa
add(T[33]+.35,nota(1319,.2,16),.15);add(T[33]+.47,nota(1760,.3,12),.13)
for i in range(4):passaro(T[35]+.05+i*.33,.06)
add(T[36]-.05,ru(T[37]-T[36]+.1,250,1400)*np.hanning(int((T[37]-T[36]+.1)*SR)),.35)
for i in range(6):add(T[37]+.1+i*.28,nota(880 if i%2 else 1047,.1,30),.13)
tada(T[38]-.1,(784,1047),.17);add(T[38]+.55,nota(196,.4,7),.2);add(T[38]+.7,nota(185,.6,5),.2)
add(T[39]+.6,desliza(400,800,.4),.1);tada(E[39]-.2,(784,988,1319),.12)
for i in range(3):lama(T[40]+.2+i*.25,.35)
for k in(40,41):
    for t in np.arange(T[k]+.15,E[k]-.2,.13):add(t,ru(.1,3000,8000)*np.hanning(int(.1*SR)),.1)
add(T[41]+.4,desliza(300,900,.5),.14);tada(E[41]-.35,(659,784,1047),.13)
# 7. seguindo a lama
noite(T[42],T[47],.07);passos(T[42],T[46],.35,.35);[add(T[k]-.03,bat(130,.25,16),.6) for k in(43,44,45)]
add(T[44],ru(.6,250,1200)*np.hanning(int(.6*SR)),.4)
for x in(0,.35):add(T[45]+x-.1,ru(.5,120,1600)*np.hanning(int(.5*SR)),.7)
lama(T[46]+.05,.4);lama(T[46]+.45,.3);add(T[46]+.9,nota(110,1.2,2.4),.2)
add(T[47]-.1,vento(T[53]-T[47]+.6,.2),1);t=A(T[50]-T[47]);add(T[47],np.sin(pi2*120*t)*np.minimum(1,t*2)*np.minimum(1,(t[-1]-t)*2),.035)
for x in(98,116.5,146.8):add(T[47],nota(x,2.6,1.2),.12)
for i,x in enumerate((587,698,880,1047)):add(T[50]+i*.22,caixinha(x,1.8),.1)
add(T[50]+1.2,sopro(.9,400,2500),.3)
# 8. o fogo apaga
fogo(T[51]-.1,T[51]+1.2,.2);q=A(1.3);add(T[51]+.6,ru(1.3,2500,9000)*np.exp(-q*2.6)*np.minimum(1,q*8),.32);add(T[51]+.5,desliza(330,90,1),.2)
add(T[53]-.3,vento(T[56]-T[53]+.3,.13),1);add(T[55]+.75,nota(440,.4,8),.07)
# 9. bilhete
add(T[56]-.05,folha(.3),.5);add(T[56]+1,folha(.6),.7);add(T[57],sopro(.35,1000,5000),.25)
for k in(58,59,60):
    for t in np.arange(T[k],E[k],.13):add(t,ru(.1,3000,8000)*np.hanning(int(.1*SR)),.1)
pop(T[59]+.75,.22)
# 10. a árvore
add(T[61],ru(2.6,300,2600)*np.hanning(int(2.6*SR)),.28);d=(T[63]-T[62])/3
for i in range(3):add(T[62]+i*d,folha(.08),.9);add(T[62]+i*d,bat(500,.06,50),.4)
for i in range(5):add(T[63]+.6+i*.3,caixinha((784,988,1175,988,1319)[i],1.2),.06)
add(T[64]+.75,bat(55,.5,8),.6);add(T[65]-.3,bat(55,.5,8),.6)
acende(T[65]-.05,.6,1.5);fogo(T[65],T[67],.2);tada(T[66],(523,659,784,1047),.1);passaro(T[66]+.3);passaro(T[66]+.8)
# 11. pago, quintal, carteiro
L=T[68]-T[67];add(T[67],ru(L,100,500)*np.linspace(0,1,int(L*SR))**2,.35);carimbo(T[68]-.02,1.5);add(T[69],sopro(.25),.25);add(T[69]+.3,nota(988,.15,20),.2);add(T[69]+.38,nota(1319,.6,6),.2)
for x in(.1,.7,1.2):passaro(T[70]+x,.05)
d=(T[72]-T[71])/2
for i in range(2):
    s=T[71]-.05+i*d;passos(s,s+.32*d,.12,.3);acende(s+.31*d,.7,.5);add(s+.34*d,bat(70,.4,10),.9);add(s+.4*d,desliza(1300,500,.35),.13);passos(s+.45*d,s+.98*d,.08,.3)
    for j in range(4):add(s+.4*d+j*.07,folha(.1),.4)
# 12. a escola e a padaria
passaro(T[72]+.2,.05);passos(T[72],T[73],.35,.22)
for i in range(4):add(T[73]+.05+i*.2,nota((523,587,659,784)[i],.25,12),.12)
passos(T[74],T[75],.35,.22);tada(T[74]+1,(523,659,784),.09)
for i,k in enumerate((75,76,77)):add(T[k]-.05,sopro(.35,500,3500),.25);add(T[k],nota((523,494,415)[i],.6,6),.17);passos(T[k]+.1,T[k]+(1.9,1.9,1.3)[i],(.35,.38,.5)[i],.28)
for x in(98,103.8):add(T[77]+1.2,nota(x,2,1.4),.17)
for i in range(4):add(T[78]+i*.09,desliza(700-i*30,560,.07),.08)
add(T[79]+.75,nota(147,1,2.5),.16);add(T[80],vento(D-T[80],.12),1)
add(T[82]-.3,bat(50,.7,6),.5);add(T[83]-.2,bat(50,.7,6),.5)
# 13. o portão
add(T[84]+.2,bat(50,.7,6),.6);add(T[85]-.75,bat(50,.7,6),.6);add(T[85]-.4,ru(1,200,1800)*np.linspace(0,1,SR)**2,.25);add(T[85]+.6,rangido(.7),.035)
for i,x in enumerate((1175,988,880,740)):add(T[85]+.5+i*.28,caixinha(x),.13)
for x in(73.4,77.8,110,155.6):add(T[85]+.35,nota(x,3,1),.2)
carimbo(E[85]+.82,1)
# trilha
cama(0,T[2],(73.4,98,146.8),.045);baixo(0,T[2],(73.4,87.3,98,87.3),.13,150);baixo(T[2],T[4]-.1,(98,110,123.5,110),.11,140);baixo(T[4],T[6]-.1,(98,110,123.5,110),.15,170)
cama(T[6],T[7],(73.4,77.8,110),.05);baixo(T[7],T[11]-.1,(98,123.5,110,123.5),.12,150);cama(T[11],T[15]-.05,(65.4,69.3,98),.05)
baixo(T[15],T[17],(82.4,98,110,98),.17,184);baixo(T[17],T[23],(82.4,98,123.5,98),.11,144);baixo(T[23],T[25],(98,110,123.5,146.8),.15,190);cama(T[25],T[27]+.2,(110,130.8,164.8),.035)
baixo(T[27]+.3,T[30]-.05,(65.4,69.3,65.4,73.4),.2,220,False);baixo(T[31],T[35]-.1,(98,123.5,110,123.5),.13,160);cama(T[35]-.05,T[37],(130.8,164.8,196,246.9),.045);baixo(T[37],T[39],(98,110,123.5,110),.12,150)
baixo(T[39],T[42],(87.3,110,130.8,110),.13,156);baixo(T[42],T[46]+.1,(73.4,87.3,98,110),.15,172)
cama(T[47]-.1,T[51]+.4,(98,116.5,146.8,174.6),.045);cama(T[52]-.2,T[56],(110,130.8,164.8),.028)
cama(T[56],T[61],(130.8,164.8,196),.038);cama(T[61],T[65],(98,146.8,196,246.9),.042);cama(T[65]-.1,T[67],(130.8,164.8,196,261.6,329.6),.055)
for i,t in enumerate(np.arange(T[57],T[66],.62)):add(t,caixinha((523,659,784,988,784,659,587,784)[i%8]),.065,mu)
baixo(T[69],T[75],(98,123.5,147,123.5),.13,168);baixo(T[75],T[77],(98,123.5,110,123.5),.11,144);cama(T[77],T[78],(73.4,77.8,110),.045);cama(T[79]+.7,T[84],(110,130.8,155.6),.036);cama(T[84],D,(73.4,87.3,110,138.6),.045)
mistura()
