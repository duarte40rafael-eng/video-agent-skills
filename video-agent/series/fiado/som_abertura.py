# efeitos da abertura, todos sintetizados. uso: python3 som_abertura.py saida.wav
import numpy as np,subprocess,sys
SR=48000;D=15.9;N=int(SR*D);
MAPA=[[0,0],[2.55,3.05],[3.6,4.1],[5.6,5.75],[6.5,6.6],[7.5,7.32],[8.55,8.4],[10.4,9.85],[11.7,10.35],[12.4,11.05],[12.85,11.6],[14.25,12.5],[15.9,14]] # igual ao de voz_abertura.py
J=lambda t:float(np.interp(t,[b for a,b in MAPA],[a for a,b in MAPA])) # cena -> vídeo
m=np.zeros(N+SR);g=np.random.default_rng(4)
def add(t,x,v=1):i=int(J(t)*SR);m[i:i+len(x)]+=x*v
T=lambda d:np.arange(int(d*SR))/SR
def bp(x,a,b):F=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/SR);F*=1/(1+(a/np.maximum(f,1))**4)/(1+(f/b)**4);return np.fft.irfft(F,len(x))
def bat(f,d=.25,q=22):t=T(d);return np.sin(2*np.pi*f*t*(1+.6*np.exp(-t*40)))*np.exp(-t*q)+bp(g.normal(size=len(t)),200,1800)*np.exp(-t*60)*.6
def nota(f,d,q=5):t=T(d);return sum(np.sin(2*np.pi*f*k*t)/k**1.6 for k in(1,2,3))*np.exp(-t*q)*np.minimum(1,t*200)
folha=lambda d=.09:bp(g.normal(size=int(d*SR)),1500,7000)*np.hanning(int(d*SR))
add(.4,bp(g.normal(size=int(.6*SR)),500,4000)*np.hanning(int(.6*SR)),.5)
for i,t in enumerate(np.linspace(1.2,2.95,22)):add(t,folha(),.42)
add(3.1,bat(75,.5,9),1.1);add(3.1,folha(.05),.8)
for t in(4.35,4.72,5.09):add(t,bat(165,.3,20),1)
t=T(.62);f=190+110*t+25*np.sin(2*np.pi*13*t);add(5.35,np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*np.hanning(len(t))*.07)
for f in(110,116.5,164.8):add(5.75,nota(f,.9,3),.2)
for t in(6.6,6.9):q=T(.16);add(t,np.sin(2*np.pi*np.cumsum(260+1900*q)/SR)*np.hanning(len(q)),.3)
for t in(6.9,7.2):add(t,bat(110,.2,26),.6)
for i,f in enumerate((392,494,587,784)):add(7.32+i*.055,nota(f,.55,6),.17)
v=bp(g.normal(size=int(5.6*SR)),200,900);q=T(5.6);add(8.4,v*(.6+.4*np.sin(2*np.pi*.5*q))*np.minimum(1,q)*np.minimum(1,(5.6-q)*2),.22)
add(9.95,nota(880,.35,9),.16);add(10.35,nota(523,.3,9),.15);add(10.75,nota(784,.5,6),.15)
add(11.75,nota(659,.4,7),.15)
for f in(98,103.8):add(12.6,nota(f,1.2,2.4),.33)
add(12.6,bat(60,.5,8),.8)
b=T(D);cont=sum(np.where((b*3.0%4).astype(int)==k,1,0)*np.sin(2*np.pi*f*b) for k,f in enumerate((73.4,87.3,110,87.3)))*np.exp(-((b*3)%1)*3.2)*np.minimum(1,((b*3)%1)*30);m[:N]+=cont*.17*((b<2.6)|(b>7.5))
m=np.tanh(m[:N]*1.1);m[-9600:]*=np.linspace(1,0,9600)
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af','loudnorm=I=-17:TP=-2','-ar','48000','-ac','2',sys.argv[1]],input=m.astype(np.float32).tobytes(),check=True)
