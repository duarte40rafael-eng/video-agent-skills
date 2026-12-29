# efeitos e trilha do episódio 1. uso: python3 som_ep01.py voz.mp3 mix.wav
from som_base import *
# 1. abertura
add(.35,sopro(.6,500,4000),.45)
for t in np.linspace(1.0,T[1]+.85,20):add(t,folha(),.38)
carimbo(T[1]+.98,1)
f=lambda x:T[2]+(x-4.1)/(5.75-4.1)*(T[3]-T[2])
for x in(4.35,4.72,5.09):add(f(x),bat(165,.3,20),.9)
add(f(5.35),rangido(.5),.06)
for x in(110,116.5,164.8):add(T[3],nota(x,.9,3),.2)
for i in(0,1):add(T[4]-.05+i*.26,desliza(260,560,.16),.25);passo(T[4]+.2+i*.26)
tada(T[5]);tada(T[6]+.1,(523,659,784),.13)
# 2. Duda assobiando, gaveta, caderninho, regras
MEL=[1175,1319,1175,988,880,988,1175,988];add(T[7]+.15,assobio(MEL[:5],.2),.07);add(T[8]+.1,assobio(MEL*2,.24)[:int((T[11]-T[8]-.4)*SR)],.05);tique(T[8],T[13],.1)
for i in range(6):add(T[11]+.35+i*.12,nota(1500+g.integers(400),.05,60),.18)
add(T[12]-.45,nota(900,.12,30),.4);add(T[12]+.05,bat(140,.3,18),.7);add(T[12]-.05,rangido(.45),.04);add(T[12]+.3,desliza(300,1200,.7),.08);tada(T[12]+.5,(440,554,659,880),.1)
add(T[14]-.05,sopro(.35),.3);add(T[14],nota(147,1.2,2.5),.35)
for t in np.linspace(T[15],T[16]-.1,14):add(t,folha(),.38)
for k in(17,18):add(T[k],folha(.25),.35);add(T[k]+.35,bat(120,.2,25),.5)
add(T[19],folha(.3),.35)
for x in(73.4,77.8,110):add(T[19],nota(x,2.6,1),.22)
# 3. Saci chega e cobra
for x in(.18,.5,.82):add(T[21]+x,bat(165,.3,20),1)
add(T[22]-.35,rangido(.5),.06);h=(E[22]+.4-T[22]+.05)/3
for i in range(3):add(T[22]-.05+i*h,desliza(260,560,.16),.25);passo(T[22]-.05+(i+1)*h)
tique(T[25],T[27],.35,.25);sino(T[26]+.4,.2);add(T[27],vento(T[30]-T[27],1),.28)
for x in(65.4,69.3,98):add(T[28],nota(x,2.4,1.1),.24)
add(T[31]+.1,nota(880,.35,9),.16);add(T[32],nota(523,.3,9),.13);add(T[32]+.4,nota(784,.5,6),.13)
add(T[33]+.1,nota(659,.4,7),.13);add(T[34]-.05,bat(60,.5,8),.8)
for x in(98,103.8):add(T[34]-.05,nota(x,1,2.4),.3)
pop(T[35]+.35);pop(T[35]+.45)
# 4. um tênis só
add(T[37],sopro(.75,400,3000),.5)
for i in range(7):add(T[37]+i*.1,bat(150,.08,50),.35)
for i in range(4):add(T[37]+.8+i*.17,sopro(.2,600,4000),.4)
pop(T[38]);add(T[39],bat(90,.4,12),.8);tada(T[39],(587,784),.15);add(T[40]+.35,desliza(500,250,.35),.2)
for t in np.linspace(T[41],T[42]+.3,34):add(t,bat(130+g.integers(120),.1,45),.22)
tada(T[42]+.05,(523,659,784,1047),.13);add(T[43]+.1,desliza(440,330,.6),.12)
# 5. fúria
add(T[44]+.2,bat(55,.8,5),1);L=T[49]-T[44]-.2;q=A(L);cal=np.where(q<T[48]-T[44]-.25,1,.12);add(T[44]+.2,ru(L,150,1100)*cal*np.minimum(1,q*3)*np.minimum(1,(L-q)*3),.5)
add(T[45],sopro(.6,500,3500),.7);add(T[46]-.12,quebra(),.35);add(T[46],sopro(.6,200,1500),.8);add(T[47]-.1,bat(100,.3,14),.8);add(T[47]+.05,sopro(.7,400,2500),.6);add(T[47]+.25,miau(),.12);tada(T[48],(659,784,988),.12);t=A(.9);add(T[48]+.3,ru(.9,60,300)*(.5+.5*np.sign(np.sin(pi2*24*t)))*np.hanning(len(t)),.35)
tique(T[49],T[50],.5,.25);sino(T[49],.1);add(T[50],vento(T[54]-T[50],1),.42)
for t in np.arange(T[50],T[51]-.1,.11):add(t,bat(210,.07,60),.2)
add(T[52]-.3,desliza(300,700,.5),.12);add(T[53],desliza(300,1300,max(.3,T[54]-T[53])),.12);add(T[54],bat(80,.5,9),1);tada(T[54]+.4,(523,659,784,1047,1319),.16)
# 6. silêncio, coração
add(T[55]-.03,bat(50,.5,8),.7);x=T[56]
for i,(o,s) in enumerate(((-.42,quebra()),(-.3,bat(90,.3,12)),(-.2,bat(140,.2,20)))):add(x+o,s,.3 if i==0 else .6)
add(T[59],rangido(.4),.02);tada(T[60],(392,494,587,784,988),.12);pop(T[61]);pop(T[61]+.12);add(T[62],sopro(.35,1000,5000),.3)
for a,b in((63,64),(64,65),(65,66)):
    for t in np.arange(T[a],E[a],.13):add(t,ru(.1,3000,8000)*np.hanning(int(.1*SR)),.12)
for i in(0,1):add(T[67]+.1+i*(T[68]-T[67]),desliza(1300,700,.12),.14)
# 7. pago
for i in range(2):sino(T[69]+i*.75,.34)
add(T[70]+.2,ru(T[72]-T[70]-.2,100,500)*np.linspace(0,1,int((T[72]-T[70]-.2)*SR))**2,.4);carimbo(T[72],1.5);add(T[73],sopro(.25),.25);add(T[73]+.45,nota(988,.15,20),.2);add(T[73]+.53,nota(1319,.6,6),.2)
# 8. última página
add(T[74],vento(T[75]-T[74]+.3,1),.45)
for t in np.arange(T[74]+.1,T[75]-.1,.1):add(t,folha(.12),.45)
add(T[75],bat(55,.8,5),.9)
for t in np.arange(T[77]-.5,E[77],.12):add(t,ru(.1,3000,8000)*np.hanning(int(.1*SR)),.13)
for t in np.arange(T[78],E[78]+.3,.12):add(t,ru(.1,3000,8000)*np.hanning(int(.1*SR)),.13)
add(T[79]+.3,ru(.25,2500,7000)*np.hanning(int(.25*SR)),.2)
for x in(98,103.8,138.6):add(T[79]+.9,nota(x,2.6,1),.2)
add(T[82],desliza(500,300,.3),.12)
for i in range(3):add(T[83]+.65+i*.45,sopro(.38,900,3500),.22)
add(T[84]+.2,desliza(700,180,.8),.1);add(T[85],nota(330,.4,8),.12)
for i,x in enumerate((1175,988)):add(T[86]+.1+i*.3,caixinha(x),.16)
# 9. água e canto
L=D-T[87];q=A(L);add(T[87]+.2,(ru(L,300,1400)*(.55+.45*np.sin(pi2*.31*q)))*np.minimum(1,q)*np.minimum(1,(L-q)*1.5),.22)
for i in range(16):t0=T[87]+.4+g.random()*(T[89]-T[87]);f0=500+g.integers(700);add(t0,desliza(f0,f0*1.9,.07),.1)
c=canto([587,698,880,784,698,587,659,587],.62,.09);add(T[89]+.15,c,1)
carimbo(E[90]+.4,.9)
# trilha
baixo(0,T[1]+.9);baixo(T[5],T[8]);baixo(T[8],T[13],(73.4,82.4,87.3,82.4),.1,132,False);cama(T[13],T[21],(73.4,110,130.8),.045)
baixo(T[22],T[25],v=.16);cama(T[25],T[30],(65.4,98,103.8),.05);baixo(T[31],T[34]);baixo(T[35],T[44],(98,110,123.5,110),.16,190);baixo(T[44]+.3,T[48],(73.4,73.4,87.3,77.8),.22,230);baixo(T[48],T[49],(98,123.5,147,123.5),.12,150);baixo(T[49],T[54],(73.4,77.8,73.4,82.4),.2,240,False)
A1,A2=T[56],T[69];cama(A1,T[60],(146.8,174.6,220),.04);cama(T[60],A2,(130.8,164.8,196,246.9),.038)
for i,t in enumerate(np.arange(A1+.3,A2-.6,.62)):add(t,caixinha((587,698,880,698,523,659,784,659)[i%8]*(1 if i%16<8 else 1)),.075,mu)
cama(T[74],T[80],(65.4,69.3,98,123.5),.05);baixo(T[80],T[83]-.2,(73.4,69.3,65.4,69.3),.12,140,False);cama(T[83],T[89],(73.4,87.3,103.8),.045);cama(T[89],D,(73.4,110,146.8,174.6),.045)
mistura()
