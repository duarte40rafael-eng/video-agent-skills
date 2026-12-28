# mistura final: voz + efeitos sintetizados + trilha da biblioteca do short-editing. uso: python3 som.py
import numpy as np,subprocess,os,json
H=os.path.dirname(os.path.abspath(__file__));SK=os.path.abspath(H+'/../../../../.claude/skills/short-editing/assets')
J=json.load(open(H+'/tempos.json'));Z=json.load(open(H+'/tempos_voz.json'));D=Z['D'];MO,MN=np.array(Z['mapa']).T;M=lambda t:np.interp(t,MO,MN);INV=lambda t:np.interp(t,MN,MO)  # tempo da cena <-> tempo da voz
F={f['id']:f for f in J['falas']};SR=48000;N=int(D*SR);B=np.zeros(N);rng=np.random.default_rng(5)
for f in Z['falas']:F[f['id']]['w']=[[w,float(INV(k))] for w,k in f['w']]  # palavras da voz atual, no tempo das cenas
def load(f):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)
def add(s,t,g=1,cru=0):
    i=int((t if cru else M(t))*SR);n=min(len(s),N-i)
    if n>0 and i>=0:B[i:i+n]+=s[:n]*g
tt=lambda d:np.arange(int(d*SR))/SR
def lp(s,fc):n=len(s)*2;f=np.fft.rfftfreq(n,1/SR);return np.fft.irfft(np.fft.rfft(s,n)/(1+(f/fc)**4),n)[:len(s)]
hp=lambda s,fc:s-lp(s,fc)
def eco(s,g=.5,d=1.6):
    n=int(d*SR);ir=lp(rng.normal(size=n),2600)*np.exp(-np.arange(n)/SR*4.2);ir/=np.sqrt(np.sum(ir**2));m=len(s)+n
    w=np.fft.irfft(np.fft.rfft(s,m)*np.fft.rfft(ir,m),m);w[:len(s)]+=s/g if g else 0;return w*g
def passo(p=1):t=tt(.16);return np.sin(2*np.pi*(118*p*t+6*(1-np.exp(-t*40))))*np.exp(-t*34)+lp(rng.normal(size=len(t)),1500*p)*np.exp(-t*75)*.9
def toc():t=tt(.35);return np.sin(2*np.pi*190*t)*np.exp(-t*24)+np.sin(2*np.pi*430*t)*np.exp(-t*45)*.5+lp(rng.normal(size=len(t)),2000)*np.exp(-t*90)
def sopro(d=.4,a=700,b=5000):t=tt(d);return hp(lp(rng.normal(size=len(t)),b),a)*np.sin(np.pi*t/d)**2
def boom(f=40,d=2.2):t=tt(d);return np.sin(2*np.pi*(f*t+5*(1-np.exp(-t*9))))*np.exp(-t*2.3)
def cor():
    t=tt(.55);h=lambda a:np.where(t>=a,np.sin(2*np.pi*54*(t-a))*np.exp(-np.clip(t-a,0,9)*20),0);return h(0)+.7*h(.2)
def range_(d=.7):t=tt(d);f=210+120*np.sin(2*np.pi*1.1*t)+35*np.sin(2*np.pi*8*t);return lp(np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*(rng.random(len(t))*.5+.5),1400)*np.sin(np.pi*t/d)
def sino(fs,d=2.5,k=2):t=tt(d);return sum(np.sin(2*np.pi*f*t)*a for f,a in fs)*np.exp(-t*k)*np.minimum(1,t/.004)
def clique():t=tt(.09);return np.sin(2*np.pi*900*t)*np.exp(-t*120)+hp(rng.normal(size=len(t)),1500)*np.exp(-t*160)
def zum(d):t=tt(d);return lp(np.sign(np.sin(2*np.pi*100*t)),2500)*(rng.random(len(t))*.3+.7)*(np.sin(2*np.pi*11*t)>-.2)
def drone(d,fs=(55,58.3,82.4)):t=tt(d);return sum(np.sin(2*np.pi*f*t+np.sin(2*np.pi*.13*t+i)*2) for i,f in enumerate(fs))*np.minimum(1,np.minimum(t/1.2,(d-t)/.8))
sfx=lambda n:load(f'{SK}/sfx/{n}.mp3')
def sobe(n):return 9.62+(-.75+np.sqrt(.5625+n/20))/.5*2.38
desce=lambda n:12.75+n/19*2.6
# escada: um passo e uma nota por degrau; a Lia pisa logo depois, até sumir
add(boom(),.05,.28);add(sopro(.3),2.0,.05)
for n in range(1,21):
    add(eco(passo(),.35,.8),sobe(n),.3);add(passo(1.5),sobe(n)+.045,.16);add(sino([(392*2**(n/24),1)],.3,14),sobe(n),.055)
add(sino([(784,1),(1175,.6)],1.2,4),sobe(20)+.02,.08)
for n in range(1,20):
    add(eco(passo(),.35,.8),desce(n),.3);add(sino([(784*2**(-n/24),1)],.3,14),desce(n),.055)
    if desce(n)<13.95:add(passo(1.5),desce(n)+.045,.16)
add(zum(.6),13.75,.09);add(clique(),13.97,.5);add(boom(44,1.5),13.98,.4);add(clique(),14.2,.35)
add(eco(sino([(233,1),(247,.8)],1.6,2.4),.5),desce(19)+.03,.06)
for k in(17.25,17.5,17.75):add(eco(toc(),.35,.7),k,.62)
add(range_(.7),18.72,.09);add(clique(),18.72,.3);add(sopro(1.1,300,1400),20.4,.1);add(eco(sino([(1244,1),(1318,.8)],2.2,1.8),.6),20.7,.018)
# "a gente": rebobina e vazio
z=sfx('zhhh');add(z[::-1],26.75,.3);add(boom(38),28.15,.62);add(sfx('impact-boom'),28.12,.32)
for k in(28.55,29.15,29.7):add(cor(),k,.6)
for i in range(int((F['11']['w'][3][1]-.1-29.98)*9)):add(eco(passo(),.35,.6),29.98+i/9,.3)
for i in range(3):add(sino([(2093,1),(3330,.6),(5100,.3)],.5,11),F['11']['w'][5][1]-.03+i*.16,.05)
add(boom(46,1.6),F['11']['w'][8][1]+.25,.35);add(eco(sino([(622,1),(659,.8)],2,2),.6),F['11']['w'][8][1]+.2,.03)
add(drone(8.4),34.0,.05);add(boom(36),37.75,.45);add(cor(),38.25,.5)
add(sopro(.8,300,2600),39.7,.22);add(eco(sino([(880,1),(1318,.6)],2,2),.5),40.45,.03);add(sopro(.3,1500,7000),41.95,.12)
for i,(w,a) in enumerate(F['15']['w']):add(hp(rng.normal(size=int(.16*SR)),2500)*np.sin(np.linspace(0,np.pi,int(.16*SR))),a,.018)
# meia-noite
for k in(45.62,46.9):add(eco(sino([(196,1),(392,.5),(523,.35),(784,.2)],3.2,1.3),.5),k,.11)
add(drone(9.6,(49,51.9,73.4)),45.6,.07)
for k in(F['17']['a'],F['18']['a'],F['19']['a']):
    add(eco(passo(.8),.5),k-.05,.6);add(clique(),k+.62,.35);add(boom(42,1.3),k+.62,.2)
for n in range(15):add(eco(passo(.9),.45,.7),53.02+n*.13,.34)
r=sfx('riser');r=r[-int(2.2*SR):];add(r,M(54.98)-len(r)/SR,.45,1)
for k in(53.1,53.6,54.05,54.45,54.8):add(cor(),k,.7)
B[int(M(54.99)*SR):int(M(55.2)*SR)]*=.0;add(cor(),55.6,.3)
# a mão, a Lia
add(sopro(.25),56.1,.25);add(sfx('impact-boom'),56.22,.4);add(eco(sino([(523,1),(659,.8),(784,.7),(1046,.4)],3.4,1),.5),56.35,.06)
t=tt(6.4);env=np.minimum(1,np.minimum(t/1.3,(6.4-t)/1));pad=sum(np.sin(2*np.pi*f*t+.6*np.sin(2*np.pi*(.2+i*.07)*t)) for i,f in enumerate((130.8,196,261.6,329.6,392,493.9)))*env;add(lp(pad,1200)*np.interp(INV(M(56.6)+t),[58.2,58.4,60.2,60.5],[1,.3,.3,1.15]),56.6,.028)
for i,f in enumerate((659,784,988,1046,988,784,1046,1318)):add(eco(sino([(f,1),(f*2,.25)],1.4,3.2),.5),60.25+i*.24,.034)
# a letra era minha; as sombras
add(boom(40),62.24,.55);add(sopro(.4),63.95,.2)
for i in range(7):add(hp(rng.normal(size=int(.1*SR)),2200)*np.sin(np.linspace(0,np.pi,int(.1*SR))),64.08+i*.145,.05)
for i,k in enumerate((66.35,66.75,67.15,67.55,67.9)):add(boom(44-i*2,1.4),k,.3+.03*i);add(eco(sino([(311*2**(i/12),1),(329*2**(i/12),.8)],1.6,2.4),.6),k+.3,.028)
add(drone(4.8,(46.2,49,69.3)),65.2,.09);add(sfx('impact-boom'),68.3,.4)
for k in(68.6,69.25):add(cor(),k,.45)
# trilha
T=np.arange(N)/SR
def trilha(n,ini,a,b,pts,off=0):
    a,b=float(M(a)),float(M(b));pts=[(float(M(p)),g) for p,g in pts]
    m=load(f'{SK}/music/{n}.mp3')[int(off*SR):];m=np.resize(m,int((b-a)*SR));o=np.zeros(N);i=int(a*SR);k=min(len(m),N-i);o[i:i+k]=m[:k];return o*np.interp(T,*zip(*pts))
m=trilha('enquete',0,0,28.3,[(0,.55),(13.9,.55),(13.98,.1),(14.3,.45),(26.7,.45),(26.9,.05),(28.3,0)],4)+trilha('thriller',0,28.2,55,[(28.2,0),(29.9,.5),(34,.42),(41.8,.4),(45.3,.12),(48.6,.25),(53,.45),(54.95,.75),(54.99,0)],8)+trilha('sonar',0,62.2,70.17,[(62.2,0),(62.4,.5),(69.6,.45),(70.17,.35)],2)
V=load(H+'/../assets/voz.wav');V=np.pad(V,(0,max(0,N-len(V))))[:N]
V=V*np.interp(INV(np.arange(N)/SR),[58.3,58.4,60.2,60.35],[1,1.25,1.25,1]);e=np.sqrt(np.maximum(0,np.convolve(V**2,np.ones(4800)/4800,'same')));duck=1-.68*np.clip(e/.05,0,1);duck=np.convolve(duck,np.ones(7200)/7200,'same')
mix=V*1.9+(m*.55)*duck+B*.62*(.45+.55*duck);mix=np.tanh(mix*.95);mix[-480:]*=np.linspace(1,.0,480)
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af','loudnorm=I=-14:TP=-1.5:LRA=11,volume=0.6dB,alimiter=limit=0.82:level=0:attack=3:release=60,aresample=48000','-ac','2',H+'/../assets/mix.wav'],input=mix.astype(np.float32).tobytes(),check=True)
