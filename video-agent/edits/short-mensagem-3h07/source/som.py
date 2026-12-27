import numpy as np,subprocess,sys,os
SR=48000;D=34.0;N=int(SR*D);B=np.zeros(N);rng=np.random.default_rng(7);H=os.path.dirname(os.path.abspath(__file__))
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
add(vib(),.12,.22);add(ding(),.12,.16)
for i in range(5):add(tap(),4.7+i*.24,.2)
add(swoosh(),6.0,.14);add(ding(880,1175),6.08,.06)
for k in(8.9,9.75,10.6):add(knock(),k,.8)
for i in range(12):add(tap(),12.8+i*.055,.17)
add(swoosh(),13.7,.14);add(ding(784,784),15.25,.12);add(vib(.4),16.5,.26);add(ding(622,466),16.5,.16);add(boom(),16.5,.55)
for k in np.arange(17.0,23,.95):add(heart(),k,.6)
for k in np.arange(23.2,26,.72):add(heart(),k,.35)
add(load(SK+'/sfx/riser.mp3'),26.2-2.55,.35);add(load(SK+'/sfx/impact-boom.mp3'),26.18,.6);add(boom(),26.2,.5)
t=tt(1.2);add(sum(np.sin(2*np.pi*f*t) for f in(1244,1318,1397))*np.exp(-t*3)*np.minimum(1,t/.01),26.2,.05)
add(tap(),28.05,.35);add(creak(.55),28.3,.16);add(creak(.4),29.12,.2)
for k in np.arange(28.1,31.6,.5):add(heart(),k,.55)
for i in range(17):add(tap(),30.0+i*.075,.2)
add(swoosh(),31.7,.16);add(vib(.35),32.75,.24);add(ding(),32.75,.15);add(boom(),32.75,.5)
# silêncio na trilha quando a batida para e antes da revelação
bed=load(SK+'/music/thriller.mp3',8)[:N];T=np.arange(N)/SR
g=np.interp(T,[0,.3,8.7,8.9,11,12.6,18.5,18.7,20.3,23,25.9,26.15,26.3,27.5,31.7,32.7,33.6,34],[.3,.42,.42,.2,.2,.42,.5,.07,.12,.36,.5,.04,.5,.5,.6,.35,.3,.12])
mix=B+bed*g*.9;mix=np.tanh(mix*.9)
mix[-int(.05*SR):]*=np.linspace(1,0,int(.05*SR))
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af','loudnorm=I=-14:TP=-1.5:LRA=11,volume=2.6dB,alimiter=limit=0.8:level=0:attack=3:release=60,aresample=48000','-ac','2',H+'/../assets/mix.wav'],input=mix.astype(np.float32).tobytes(),check=True)
