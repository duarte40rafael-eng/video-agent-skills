# base do som dos episódios: instrumentos sintetizados, trilha e mistura. usada por som_epNN.py
import numpy as np,subprocess,sys,json,re
EP=re.search(r'ep\d+',sys.argv[0])[0]
SR=48000;V=json.loads(open(f'voz_{EP}.js').read().split('=',1)[1]);D=V['D'];T=[a for a,b in V['t']];E=[b for a,b in V['t']];N=int(SR*D)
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
def canto(ns,d,v):
    f=np.repeat(ns,int(d*SR)).astype(float);k=int(.18*SR);f=np.convolve(np.pad(f,k,'edge'),np.ones(k)/k,'same')[k:-k];t=np.arange(len(f))/SR;p=pi2*np.cumsum(f*(1+.012*np.sin(pi2*5.2*t)))/SR
    x=(np.sin(p)+.35*np.sin(2*p)+.12*np.sin(3*p))*np.minimum(1,t*2)*np.minimum(1,(t[-1]-t)*1.4);y=np.zeros(len(x)+SR*2);
    for i,a in((0,1),(.11,.5),(.23,.35),(.41,.24),(.67,.15)):j=int(i*SR);y[j:j+len(x)]+=x*a
    return y*v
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
def mistura():
    # ——— mistura: a voz manda, o resto abaixa quando ela fala ———
    r=subprocess.run(['ffmpeg','-v','error','-i',sys.argv[1],'-af','loudnorm=I=-16:TP=-2:LRA=8','-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True,check=True).stdout
    v=np.frombuffer(r,np.float32);voz=np.zeros(N);i=int(.12*SR);voz[i:i+len(v)]=v[:N-i]
    e=np.convolve((np.abs(voz[::48])>.012).astype(float),np.ones(180)/180,'same');du=np.repeat(np.clip(e*1.6,0,1),48)[:N];du=np.pad(du,(0,N-len(du)))
    m=voz+np.tanh(fx[:N]*1.05)*.42*(1-.5*du)+mu[:N]*.62*(1-.5*du);m[-SR//2:]*=np.linspace(1,0,SR//2)
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af','loudnorm=I=-14:TP=-1.5:LRA=11','-ar','48000','-ac','2',sys.argv[2]],input=m.astype(np.float32).tobytes(),check=True)
    db=lambda x:round(20*np.log10(np.sqrt((x**2).mean())+1e-9),1);f=du>.6;print('voz',db(voz[f]),'| fundo sob a voz',db((m-voz)[f]),'dB')
