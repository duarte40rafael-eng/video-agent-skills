# encaixa a voz do ElevenLabs na abertura. uso: python3 voz_abertura.py voz.mp3 efeitos.wav mix.wav
# escreve voz_abertura.js: mapa (tempo do vídeo -> tempo da cena), boca (abertura a 30 qps) e legendas
import numpy as np,subprocess,sys,json
SR=48000;D=15.9
MAPA=[[0,0],[2.55,3.05],[3.6,4.1],[5.6,5.75],[6.5,6.6],[7.5,7.32],[8.55,8.4],[10.4,9.85],[11.7,10.35],[12.4,11.05],[12.85,11.6],[14.25,12.5],[15.9,14]]
FALAS=[(0,3.3,.12),(3.5,5.05,3.7),(5.26,5.95,5.7),(6.14,6.9,6.6),(6.93,7.86,7.42),(7.98,9.84,8.7),(9.98,11.16,10.45),(11.26,12.2,11.7),(12.32,13.5,12.95),(13.52,14.68,14.35)] # início e fim no arquivo, início no vídeo
LEG=[[.12,1.42,'A vó da Duda *morreu*'],[1.42,3.55,'devendo *40 favores*'],[3.7,5.2,'E o primeiro|a ir *cobrar*...'],[5.72,6.5,'fui *EU.*'],[8.7,10.35,'Qualquer pessoa|ia *gritar*'],[10.45,11.6,'A Duda|perguntou:'],[11.7,12.82,'"Tem *JUROS?*"'],[12.98,14.2,'*Gostei* dela.'],[14.36,15.9,'Que *RAIVA.*']]
le=lambda f:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True,check=True).stdout,np.float32).copy()
v=le(sys.argv[1]);N=int(D*SR);voz=np.zeros(N,np.float32);r=int(.012*SR);rampa=np.linspace(0,1,r)
for a,b,t in FALAS:
    x=v[int(a*SR):int(b*SR)].copy();x[:r]*=rampa;x[-r:]*=rampa[::-1];i=int(t*SR);x=x[:N-i];voz[i:i+len(x)]+=x
q=SR//30;n=int(D*30);e=np.sqrt([(voz[max(0,i*q-q//2):i*q+q]**2).mean() for i in range(n)]);boca=np.clip(e/np.percentile(e[e>.01],88),0,1);boca[boca<.1]=0
open('voz_abertura.js','w').write('window.VOZ='+json.dumps(dict(D=D,mapa=MAPA,boca=[round(float(x),2) for x in boca],leg=LEG),ensure_ascii=False))
fx=le(sys.argv[2])[:N];fx=np.pad(fx,(0,N-len(fx)))
env=np.convolve((np.abs(voz)>.012).astype(np.float32)[::48],np.ones(160)/160,'same');duck=1-.62*np.clip(np.repeat(env,48)[:N]*1.6,0,1)
m=voz*1.0+fx*duck*.75
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af','loudnorm=I=-14:TP=-1.5:LRA=11','-ar','48000','-ac','2',sys.argv[3]],input=m.astype(np.float32).tobytes(),check=True)
