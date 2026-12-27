import numpy as np,subprocess,sys,os
SR=48000;D=75.5;N=int(SR*D);B=np.zeros(N);rng=np.random.default_rng(7);H=os.path.dirname(os.path.abspath(__file__))
SK=os.path.abspath(H+'/../../../../.claude/skills/short-editing/assets')
def load(f,ss=0):
    r=subprocess.run(['ffmpeg','-v','error','-ss',str(ss),'-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout
    return np.frombuffer(r,np.float32).astype(float)
def add(s,t,g=1):
    i=int(t*SR);n=min(len(s),N-i)
    if n>0:B[i:i+n]+=s[:n]*g
def tt(d):return np.arange(int(d*SR))/SR
def lp(s,fc):
    F=np.fft.rfft(s,len(s)*2);f=np.fft.rfftfreq(len(s)*2,1/SR);return np.fft.irfft(F/(1+(f/fc)**4),len(s)*2)[:len(s)]
def hp(s,fc):return s-lp(s,fc)
def knock(g=1):
    t=tt(.4);b=np.sin(2*np.pi*(95*t+20*np.exp(-t*30)/30*-1))*np.exp(-t*17);w=np.sin(2*np.pi*310*t)*np.exp(-t*42)*.5;n=lp(rng.normal(size=len(t)),1400)*np.exp(-t*70)*1.3
    s=b+w+n;o=np.zeros(int(1.4*SR));o[:len(s)]=s
    for d,a in((.045,.3),(.09,.2),(.16,.12),(.26,.07)):k=int(d*SR);o[k:k+len(s)]+=lp(s,900)*a
    return o*g
def vib(d=.6):
    t=tt(d);return np.sin(2*np.pi*165*t)*(.55+.45*np.sign(np.sin(2*np.pi*24*t)))*np.minimum(1,np.minimum(t/.02,(d-t)/.05))
def ding(a=1175,b=1568):
    o=np.zeros(int(.9*SR))
    for f,d in((a,0),(b,.11)):
        t=tt(.75);s=(np.sin(2*np.pi*f*t)+.3*np.sin(2*np.pi*f*2.01*t))*np.exp(-t*7)*np.minimum(1,t/.004);k=int(d*SR);o[k:k+len(s)]+=s
    return o
def tap():
    t=tt(.05);return hp(rng.normal(size=len(t)),1800)*np.exp(-t*140)+.5*np.sin(2*np.pi*620*t)*np.exp(-t*110)
def swoosh(d=.28):
    t=tt(d);n=rng.normal(size=len(t));return (hp(lp(n,5000),700))*np.sin(np.pi*t/d)**2
def heart():
    t=tt(.5);f=lambda t0:np.where(t>=t0,np.sin(2*np.pi*52*(t-t0))*np.exp(-np.clip(t-t0,0,9)*20),0);return f(0)+.7*f(.2)
def creak(d=.6):
    t=tt(d);f=230+130*np.sin(2*np.pi*1.3*t)+40*np.sin(2*np.pi*9*t);p=np.cumsum(f)/SR;return lp(np.sign(np.sin(2*np.pi*p))*(rng.random(len(t))*.5+.5),1500)*np.sin(np.pi*t/d)
def boom():
    t=tt(1.8);return np.sin(2*np.pi*(38*t+14*(1-np.exp(-t*9))/9*3))*np.exp(-t*2.6)
# efeitos (mesmos tempos de historia.html)
HIT=lambda t,g=.5:add(boom(),t,g)
def typ(t0,n,dt):
    for i in range(n):add(tap(),t0+i*dt,.19)
def recv(t,g=.13):add(ding(784,784),t,g)
def sent(t):add(swoosh(),t-.08,.14);add(ding(880,1175),t,.05)
def glass():
    o=load(SK+'/sfx/glass-shatter.mp3');return o
def buzz(d=.65):
    v=vib(d);n=lp(rng.normal(size=len(v)),900)*(np.abs(v)>.3);return lp(v,700)+.35*n   # abafado, contra a madeira
def cat():
    t=tt(.55);f=620+260*np.sin(np.pi*t/.55);p=np.cumsum(f)/SR;return (np.sin(2*np.pi*p)+.45*np.sin(4*np.pi*p)+.2*np.sin(6*np.pi*p))*np.sin(np.pi*t/.55)**.7
def breath():
    t=tt(1.5);return lp(hp(rng.normal(size=len(t)),500),1600)*np.sin(np.pi*t/1.5)**2
add(vib(),.12,.22);add(ding(),.12,.16)
add(lp(vib(.5),500),7.3,.1)
typ(9.0,12,.095);sent(10.3);recv(11.8);recv(13.5,.16);add(vib(.4),13.5,.24);HIT(13.5);typ(15.1,6,.11);sent(15.9)
add(lp(vib(1.0),500),17.1,.12);recv(18.2);HIT(18.2,.3)
add(swoosh(.45),21.7,.2);add(glass(),22.72,.5);add(cat(),23.75,.13);add(swoosh(.4),26.0,.2)
recv(26.9);recv(29.2);add(vib(.4),31.7,.28);add(ding(622,466),31.7,.16);HIT(31.7,.6)
for k in np.arange(27,34,.95):add(heart(),k,.45)
for k in(34.9,35.7,36.5):add(knock(),k,.85)
for k in(39.0,39.25,44.05,44.3,44.55,45.6,45.85,46.1):add(knock(),k,.42)
add(load(SK+'/sfx/pop-back.mp3'),39.1,.3);add(load(SK+'/sfx/pop-back.mp3'),43.4,.3);HIT(43.4,.35)
for k in np.arange(47.1,53.4,.78):add(heart(),k,.62)
add(swoosh(.3),48.25,.12);typ(51.0,10,.12);sent(52.6)
for k in(53.75,55.0,56.2):add(buzz(),k,.3)
add(creak(.9),56.8,.09);t=tt(1.3);add(sum(np.sin(2*np.pi*f*t) for f in(1244,1318,1397))*np.exp(-t*3)*np.minimum(1,t/.01),56.95,.035)
for k in(58.5,58.75,59.0,59.9,60.15):add(knock(),k,.4)
add(swoosh(.9),60.9,.16);r=load(SK+'/sfx/riser.mp3');add(r,62.5-len(r)/SR,.35);add(load(SK+'/sfx/impact-boom.mp3'),62.48,.6);HIT(62.5)
add(sum(np.sin(2*np.pi*f*t) for f in(1244,1318,1397))*np.exp(-t*3)*np.minimum(1,t/.01),62.5,.055)
for k in np.arange(65.4,67.4,.42):add(heart(),k,.6)
for i in range(5):add(knock()[:int(.12*SR)],65.45+i*.13,.16)
add(tap(),66.0,.4);add(creak(.4),66.6,.2);add(knock(),67.0,.3);add(swoosh(.5),67.2,.24)
t2=tt(2.0);add(sum(np.sin(2*np.pi*f*t2) for f in(261.6,329.6,392,523.2))*np.exp(-t2*1.3)*np.minimum(1,t2/.08),67.7,.05)
add(creak(1.1),69.65,.1);HIT(70.6,.45)
add(vib(),72.7,.26);add(ding(),72.7,.17);add(breath(),73.4,.3);add(load(SK+'/sfx/impact-boom.mp3'),73.98,.55)
add(sum(np.sin(2*np.pi*f*t) for f in(1174,1244,1318))*np.exp(-t*2.4)*np.minimum(1,t/.01),74.0,.06)
b1=load(SK+'/music/enquete.mp3',4)[:N];b2=load(SK+'/music/thriller.mp3',8)[:N];T=np.arange(N)/SR
b1=np.pad(b1,(0,N-len(b1)));b2=np.pad(b2,(0,N-len(b2)))
g1=np.interp(T,[0,.3,21.5,22.6,22.8,25.9,26.3,33,34.6],[.35,.5,.5,.5,.15,.5,.5,.5,0])
b2=np.roll(b2,int(36*SR))
g2=np.interp(T,[36,37.5,46.8,50.5,53.3,53.6,58,58.3,61,62.35,62.55,65.4,67.3,67.7,69.6,70.6,72,72.6,74,75.3],[0,.4,.46,.42,.5,.08,.12,.4,.55,.05,.55,.6,.65,.14,.14,.4,.1,.1,.4,.2])
mix=B+b1*g1*.9+b2*g2*.9;mix=np.tanh(mix*.9)
mix[-int(.05*SR):]*=np.linspace(1,0,int(.05*SR))
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af','loudnorm=I=-14:TP=-1.5:LRA=11,volume=1.9dB,alimiter=limit=0.8:level=0:attack=3:release=60,aresample=48000','-ac','2',H+'/../assets/mix.wav'],input=mix.astype(np.float32).tobytes(),check=True)
