# efeitos + trilha + voz do episódio 1, tudo sintetizado menos a voz. uso: python3 som_ep01.py voz.mp3 mix.wav
import numpy as np,subprocess,sys,json
SR=48000;V=json.loads(open('voz_ep01.js').read().split('=',1)[1]);D=V['D'];T=[a for a,b in V['t']];E=[b for a,b in V['t']];N=int(SR*D)
fx=np.zeros(N+4*SR);mu=np.zeros(N+4*SR);g=np.random.default_rng(4);pi2=2*np.pi
def add(t,x,v=1,o=None):
    o=fx if o is None else o;i=max(0,int(t*SR));x=x[:len(o)-i];o[i:i+len(x)]+=x*v
A=lambda d:np.arange(int(d*SR))/SR
def bp(x,a,b):F=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/SR);F*=1/(1+(a/np.maximum(f,1))**4)/(1+(f/b)**4);return np.fft.irfft(F,len(x))
ru=lambda d,a,b:bp(g.normal(size=int(d*SR)),a,b)
def bat(f,d=.25,q=22):t=A(d);return np.sin(pi2*f*t*(1+.6*np.exp(-t*40)))*np.exp(-t*q)+ru(d,200,1800)*np.exp(-t*60)*.6
def nota(f,d,q=5):t=A(d);return sum(np.sin(pi2*f*k*t)/k**1.6 for k in(1,2,3))*np.exp(-t*q)*np.minimum(1,t*200)*np.minimum(1,(d-t)*30)
def caixinha(f,d=1.4):t=A(d);return(np.sin(pi2*f*t)+.4*np.sin(pi2*f*2*t)*np.exp(-t*4)+.18*np.sin(pi2*f*5.4*t)*np.exp(-t*14))*np.exp(-t*3)*np.minimum(1,t*400)*np.minimum(1,(d-t)*20)
def desliza(a,b,d):t=A(d);return np.sin(pi2*np.cumsum(a+(b-a)*t/d)/SR)*np.hanning(len(t))
def assobio(ns,d=.2):
    f=np.repeat(ns,int(d*SR)).astype(float);k=int(.05*SR);f=np.convolve(np.pad(f,k,'edge'),np.ones(k)/k,'same')[k:-k];t=np.arange(len(f))/SR;env=np.minimum(1,np.minimum(t*18,(t[-1]-t)*18));return(np.sin(pi2*np.cumsum(f*(1+.008*np.sin(pi2*6*t)))/SR)+bp(g.normal(size=len(f)),1500,4000)*.12)*env
sopro=lambda d,a=300,b=2500:ru(d,a,b)*np.hanning(int(d*SR));folha=lambda d=.09:ru(d,1500,7000)*np.hanning(int(d*SR))
def rangido(d=.6):t=A(d);return np.sign(np.sin(pi2*np.cumsum(190+110*t+25*np.sin(pi2*13*t))/SR))*np.hanning(len(t))
def vento(d,v=.2):t=A(d);return ru(d,200,900)*(.6+.4*np.sin(pi2*.5*t))*np.minimum(1,t*2)*np.minimum(1,(d-t)*2)*v
def quebra():t=A(.6);return ru(.6,2500,9000)*np.exp(-t*9)+sum(np.sin(pi2*f*t)*np.exp(-t*(12+i*3)) for i,f in enumerate((2100,3170,4430)))*.3
def miau(d=.6):t=A(d);f=520+260*np.sin(np.pi*t/d);p=pi2*np.cumsum(f)/SR;return(np.sin(p)+.5*np.sin(2*p)+.35*np.sin(3*p))*np.hanning(len(t))
def pop(t,v=.3):add(t,desliza(300,900,.09),v)
def passo(t,v=.6):add(t,bat(110,.2,26),v)
def carimbo(t,v=1):add(t,bat(70,.5,9),v);add(t,folha(.05),v*.7)
def tada(t,ns=(392,494,587,784),v=.17):
    for i,f in enumerate(ns):add(t+i*.055,nota(f,.55,6),v)
def tique(a,b,v=.25,p=.5):
    for i,t in enumerate(np.arange(a,b,p)):add(t,nota(2400 if i%2 else 1900,.05,90)+ru(.05,2000,8000)*.2,v)
def sino(t,v=.3):
    for f,k in((220,1),(277,.6),(440,.7),(659,.4),(1100,.2)):add(t,nota(f,2.6,1.6),v*k)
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
def canto(ns,d,v):
    f=np.repeat(ns,int(d*SR)).astype(float);k=int(.18*SR);f=np.convolve(np.pad(f,k,'edge'),np.ones(k)/k,'same')[k:-k];t=np.arange(len(f))/SR;p=pi2*np.cumsum(f*(1+.012*np.sin(pi2*5.2*t)))/SR
    x=(np.sin(p)+.35*np.sin(2*p)+.12*np.sin(3*p))*np.minimum(1,t*2)*np.minimum(1,(t[-1]-t)*1.4);y=np.zeros(len(x)+SR*2);
    for i,a in((0,1),(.11,.5),(.23,.35),(.41,.24),(.67,.15)):j=int(i*SR);y[j:j+len(x)]+=x*a
    return y*v
c=canto([587,698,880,784,698,587,659,587],.62,.09);add(T[89]+.15,c,1)
carimbo(E[90]+.4,.9)
# ——— trilha ———
def baixo(a,b,ns=(73.4,87.3,110,87.3),v=.17,bpm=180,plim=True):
    p=60/bpm;i=0
    for t in np.arange(a,b-.1,p):
        add(t,nota(ns[i%len(ns)],p*.95,6),v,mu)
        if plim and i%4==2:add(t,nota(ns[(i//4)%len(ns)]*4,.25,12)+nota(ns[(i//4)%len(ns)]*4.76,.25,12)*.7,v*.3,mu)
        if i%2:add(t,ru(.05,4000,9000)*np.hanning(int(.05*SR)),v*.5,mu)
        i+=1
def cama(a,b,ns,v=.05):
    L=b-a;q=A(L);x=sum(np.sin(pi2*f*q+np.sin(q*.7+i))+.4*np.sin(pi2*f*1.004*q) for i,f in enumerate(ns));add(a,x*np.minimum(1,q*1.2)*np.minimum(1,(L-q)*1.2),v,mu)
baixo(0,T[1]+.9);baixo(T[5],T[8]);baixo(T[8],T[13],(73.4,82.4,87.3,82.4),.1,132,False);cama(T[13],T[21],(73.4,110,130.8),.045)
baixo(T[22],T[25],v=.16);cama(T[25],T[30],(65.4,98,103.8),.05);baixo(T[31],T[34]);baixo(T[35],T[44],(98,110,123.5,110),.16,190);baixo(T[44]+.3,T[48],(73.4,73.4,87.3,77.8),.22,230);baixo(T[48],T[49],(98,123.5,147,123.5),.12,150);baixo(T[49],T[54],(73.4,77.8,73.4,82.4),.2,240,False)
A1,A2=T[56],T[69];cama(A1,T[60],(146.8,174.6,220),.04);cama(T[60],A2,(130.8,164.8,196,246.9),.038)
for i,t in enumerate(np.arange(A1+.3,A2-.6,.62)):add(t,caixinha((587,698,880,698,523,659,784,659)[i%8]*(1 if i%16<8 else 1)),.075,mu)
cama(T[74],T[80],(65.4,69.3,98,123.5),.05);baixo(T[80],T[83]-.2,(73.4,69.3,65.4,69.3),.12,140,False);cama(T[83],T[89],(73.4,87.3,103.8),.045);cama(T[89],D,(73.4,110,146.8,174.6),.045)
# ——— mistura: a voz manda, o resto abaixa quando ela fala ———
r=subprocess.run(['ffmpeg','-v','error','-i',sys.argv[1],'-af','loudnorm=I=-16:TP=-2:LRA=8','-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True,check=True).stdout
v=np.frombuffer(r,np.float32);voz=np.zeros(N);i=int(.12*SR);voz[i:i+len(v)]=v[:N-i]
e=np.convolve((np.abs(voz[::48])>.012).astype(float),np.ones(180)/180,'same');du=np.repeat(np.clip(e*1.6,0,1),48)[:N];du=np.pad(du,(0,N-len(du)))
m=voz+np.tanh(fx[:N]*1.05)*.42*(1-.5*du)+mu[:N]*.62*(1-.5*du);m[-SR//2:]*=np.linspace(1,0,SR//2)
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af','loudnorm=I=-14:TP=-1.5:LRA=11','-ar','48000','-ac','2',sys.argv[2]],input=m.astype(np.float32).tobytes(),check=True)
db=lambda x:round(20*np.log10(np.sqrt((x**2).mean())+1e-9),1);f=du>.6;print('voz',db(voz[f]),'| fundo sob a voz',db((m-voz)[f]),'dB')
