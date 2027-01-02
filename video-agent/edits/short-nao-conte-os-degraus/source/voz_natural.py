# narração (VoxCPM2, voxcpm/fala.py, tomadas em ~/.voxcpm/t) -> assets/voz.wav + tempos_voz.json/js. uso: CELIA=cel0 python3 voz_natural.py A1 B1 ...
# As cenas continuam escritas nos tempos de tempos.json; historia.html e som.py convertem para os tempos desta voz.
import itertools,json,os,re,subprocess,sys
import numpy as np
H=os.path.dirname(os.path.abspath(__file__));R=os.path.abspath(H+'/../../../..');Q=os.path.expanduser('~/.qwen-tts');SR=48000
OLD=json.load(open(H+'/tempos.json'));L0={f['id']:f for f in OLD['falas']};T=os.path.expanduser('~/.voxcpm/t')
for k,v in {'01':'No meu prédio tem uma regra: nunca conta os degraus da escada.','03':'É claro que a gente contou, né?','06':'Fui perguntar pra dona Célia, do primeiro andar.','08':'Vocês tavam em quantos?','11':'Corri pra casa. Na mesa, três pratos. E quatro cadeiras.','13':'E eu sou filho único.','16':'Voltei pra escada à meia-noite.','24':'Então quem mais eu esqueci?'}.items():L0[k]['text']=v  # texto falado
GR={'A':['01','02','03'],'B':['04','05'],'C':['06','07'],'D':['09','10'],'E':['11','12','13'],'F':['14'],'G':['16','17','18','19'],'H':['20','21'],'I':['23','24']}
n=lambda s:re.sub(r'\W','',s.lower())
def ler(f,fx='anull'):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-af',fx,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)
FX='highpass=f=70,acompressor=threshold=-20dB:ratio=2:attack=10:release=150'
def cortar(f,ids,fx=FX,lim=.3):
    # corta por frases: acha os silêncios e escolhe os que batem com o tamanho de cada frase (os tempos de palavra do Whisper erram perto de pausas)
    x=ler(f,fx);h=480;e=np.array([np.sqrt(np.mean(x[i:i+h]**2)) for i in range(0,len(x)-h,h)]);e=np.convolve(e,np.ones(5)/5,'same');e97=np.percentile(e,97)
    fr=[(i,p.split()) for i in ids for p in re.split(r'(?<=[.?!:])\s+',L0[i]['text'])];c=[sum(len(n(w)) for w in p) for _,p in fr]
    melhor=None
    for lim_e,mn in((.045,12),(.045,7),(.07,7),(.1,5),(.15,4),(.2,3)):  # fala emendada: afrouxa até achar pausas suficientes
        v=e>lim_e*e97;on=np.where(v)[0];z0,z1=on[0],on[-1]+1;sil=[];k=z0
        while k<z1:
            if v[k]:k+=1;continue
            q=k
            while not v[q]:q+=1
            if q-k>=mn:sil.append((k,q))
            k=q
        cum=np.concatenate([[0],np.cumsum(v)]);pass
        for cb in itertools.combinations(sil,len(fr)-1):
            a=[z0]+[q for _,q in cb];b=[p for p,_ in cb]+[z1];d=np.array([cum[q]-cum[p] for p,q in zip(a,b)]);r=d.sum()/sum(c)
            custo=sum(np.log((q+8)/(r*w+8))**2 for q,w in zip(d,c))-.15*sum(min(q-p,60)/60 for p,q in cb)
            if melhor is None or custo<melhor[0]:melhor=(custo,a,b,v)
        if melhor and melhor[0]<.02:break
    _,a,b,v=melhor;out={}
    for id in ids:
        par=[];t=0;W=[]
        for (i2,p),A,E,C in zip(fr,a,b,c):
            if i2!=id:continue
            if par:par.append(np.zeros(int((lim-.14)*SR)));t+=lim-.14
            i0=max(0,A*h-int(.05*SR));i1=min(len(x),E*h+int(.09*SR));s=x[i0:i1].copy();s[:480]*=np.linspace(0,1,480);s[-1920:]*=np.linspace(1,0,1920)
            u=np.cumsum(v[A:E]);k=0
            for w in p:W.append([w,t+.03+float(np.searchsorted(u,u[-1]*k/C+.01))/100]);k+=len(n(w))
            par.append(s);t+=len(s)/SR
        s=np.concatenate(par);out[id]=(s*.13/np.sqrt(np.mean(s[np.abs(s)>.03]**2)),W)
    print(f.split('/')[-1],'silêncios',len(sil),'frases',len(fr),'custo %.2f'%melhor[0]);return out
P={};CEL=os.environ.get('CELIA','cel1')
for g in sys.argv[1:]:P.update(cortar(f'{T}/{g}.wav',GR[g[0]]))
P.update(cortar(T+'/'+CEL+'.wav',['08']));P.update(cortar(T+'/lia2.wav',['15'],FX+',aecho=0.8:0.5:110|230:0.22|0.12'))
t=0;pb=0;L=[];M=[]
for f in OLD['falas']:
    s,w=P[f['id']];t+=f['a']-pb;pb=f['b'];a=t;b=t+len(s)/SR;ts=[]
    for q,k in w:ts.append(round(min(b-.1,max(a,a+k,ts[-1]+.06 if ts else 0)),3))
    L.append({'id':f['id'],'a':round(a,3),'b':round(b,3),'text':f['text'],'w':[[q[0],k] for q,k in zip(w,ts)]});M.append((a,s));t=b
    print(f['id'],'%.2f s (antes %.2f)'%(b-a,f['b']-f['a']),f['text'])
D=round(t+OLD['D']-pb,2);V=np.zeros(int(D*SR)+SR)
for a,s in M:i=int(a*SR);V[i:i+len(s)]+=s
mapa=[[0,0]]+[[f[k],g[k]] for f,g in zip(OLD['falas'],L) for k in('a','b')]+[[OLD['D'],D]]
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-',H+'/../assets/voz.wav'],input=V[:int(D*SR)].astype(np.float32).tobytes(),check=True)
e=np.array([np.sqrt(np.mean(V[int(i*SR/30):int(i*SR/30)+1600]**2)) for i in range(int(D*30)+2)]);boca=[round(float(q),2) for q in np.clip(np.convolve(e,[.25,.5,.25],'same')/.2,0,1)]  # abertura da boca por quadro
J={'boca':boca,'D':D,'falas':L,'mapa':mapa};json.dump(J,open(H+'/tempos_voz.json','w'),ensure_ascii=False,indent=0);open(H+'/tempos_voz.js','w').write('window.VOZ='+json.dumps(J,ensure_ascii=False));print('duração',D)
