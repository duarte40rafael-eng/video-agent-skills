# alinha a narração ao texto e abre pausas. uso: python3 voz.py ep02 voz.mp3 whisper.json '{"28":0.3}' (pausa extra antes da legenda k) '{"28":42.5}' (começo conferido)  -> voz_ep02.js e voz_ep02.wav
import json,re,difflib,subprocess,sys,numpy as np
SR=16000;INI=.12;FIM=3.2;EP=sys.argv.pop(1);PAUSA={int(k):x for k,x in json.loads(sys.argv[3] if len(sys.argv)>3 else '{}').items()} # respiro antes e depois
v=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',sys.argv[1],'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True,check=True).stdout,np.float32)
tok=lambda s:re.findall(r'\w+',s.lower())
leg=[];ref=[];dono=[]
for k,l in enumerate(open(EP+'-legendas.txt').read().strip().split('\n')):
    a,_,b=l.partition(' = ');leg.append(a);w=tok(b or a);ref+=w;dono+=[k]*len(w)
assert ref==tok(open(EP+'-narracao.txt').read()),'legendas e narração diferentes'
hyp=[];tm=[]
for s in json.load(open(sys.argv[2]))['transcription']:
    for w in tok(s['text']):hyp.append(w);tm.append((s['offsets']['from']/1000,s['offsets']['to']/1000))
t=[None]*len(ref)
for op,a,b,c,d in difflib.SequenceMatcher(None,ref,hyp,False).get_opcodes():
    if op=='equal':
        for i in range(b-a):t[a+i]=tm[c+i]
    elif op=='replace':
        x,y=tm[c][0],tm[d-1][1];L=[len(r) for r in ref[a:b]];p=0
        for i in range(a,b):t[i]=(x+(y-x)*p/sum(L),x+(y-x)*(p+L[i-a])/sum(L));p+=L[i-a]
for i,x in enumerate(t):
    if x is None:t[i]=(t[i-1][1],t[i-1][1])
# silêncios medidos no som: corrigem o começo e o fim das falas
h=SR//100;e=np.sqrt((v[:len(v)//h*h].reshape(-1,h)**2).mean(1));q=e<max(.006,np.percentile(e,95)*.035);sil=[];i=0
while i<len(q):
    if q[i]:
        j=i
        while j<len(q) and q[j]:j+=1
        if j-i>=9:sil.append((i/100,j/100))
        i=j
    else:i+=1
S=[];
for k in range(len(leg)):
    ix=[i for i,d in enumerate(dono) if d==k];S.append([t[ix[0]][0],t[ix[-1]][1]])
# escolhe o começo de cada legenda entre os silêncios vizinhos, pesando a hora do whisper e o tamanho da frase
CH=[len(''.join(r for r,d in zip(ref,dono) if d==k)) for k in range(len(S))];rit=(len(v)/SR-sum(b-a for a,b in sil))/sum(CH)
fim=lambda x:min([s[0] for s in sil if s[0]>x+.05] or [len(v)/SR])
cand=[[(s[1],s[0],abs(s[1]-S[k][0])) for s in sil+[(-.01,0)] if abs(s[1]-S[k][0])<1.3]+[(S[k][0],None,.45)] for k in range(len(S))]
best=[[(q[2],-1) for q in cand[0]]]
for k in range(1,len(S)):
    L=[]
    for x,f,cu in cand[k]:
        o=[]
        for i,(y,_,_) in enumerate(cand[k-1]):
            d=(f if f is not None else x)-y
            fala=d-sum(max(0,min(s[1],y+d)-max(s[0],y)) for s in sil)
            o.append((best[-1][i][0]+cu+(1.2*abs(np.log(max(fala,.01)/(CH[k-1]*rit))) if d>.12 else 99),i))
        L.append(min(o))
    best.append(L)
i=min(range(len(best[-1])),key=lambda i:best[-1][i][0]);aj=0
for k in range(len(S)-1,-1,-1):
    x,f,_=cand[k][i];S[k][0]=max(0,x);aj+=f is not None
    if k:S[k-1][1]=f if f is not None else x-.04
    i=best[k][i][1]
S[-1][1]=max([s[0] for s in sil if s[1]>len(v)/SR-.6] or [len(v)/SR])
for k in range(1,len(S)):assert S[k][0]>S[k-1][0]+.15,(k,leg[k],S[k-1],S[k])
for k,x in json.loads(sys.argv[4] if len(sys.argv)>4 else '{}').items(): # começos conferidos no som (tempo do mp3): fixa no silêncio mais perto
    k=int(k);c=min(sil,key=lambda s:abs(s[1]-x));S[k][0]=c[1];S[k-1][1]=c[0]
# pausas extras, abertas no meio do silêncio que já existe antes da legenda k
HQ=48000;w=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',sys.argv[1],'-f','f32le','-ac','1','-ar',str(HQ),'-'],capture_output=True,check=True).stdout,np.float32)
for k in sorted(PAUSA,reverse=True):
    c=min(sil,key=lambda s:abs(s[1]-S[k][0]));assert abs(c[1]-S[k][0])<.06,(k,'sem silêncio antes');m=(c[0]+c[1])/2
    v=np.concatenate([v[:int(m*SR)],np.zeros(int(PAUSA[k]*SR),np.float32),v[int(m*SR):]]);w=np.concatenate([w[:int(m*HQ)],np.zeros(int(PAUSA[k]*HQ),np.float32),w[int(m*HQ):]])
    for j in range(k,len(S)):S[j]=[S[j][0]+PAUSA[k],S[j][1]+PAUSA[k]]
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(HQ),'-ac','1','-i','-',f'voz_{EP}.wav'],input=w.tobytes(),check=True)
S=[[round(a+INI,3),round(max(b,a+.2)+INI,3)] for a,b in S];D=round(len(v)/SR+INI+FIM,2);n=int(D*30)+2
x=np.pad(v,(int(INI*SR),int((FIM+1)*SR)));f=SR//30;b=np.sqrt([(x[max(0,int(i*SR/30)-f//2):int(i*SR/30)+f]**2).mean() for i in range(n)]);b=np.clip(b/np.percentile(b[b>.01],88),0,1);b[b<.1]=0
open(f'voz_{EP}.js','w').write('window.VOZ='+json.dumps(dict(D=D,t=S,boca=[round(float(z),2) for z in b],leg=leg),ensure_ascii=False))
print('duração',D,'| falas ajustadas no silêncio',aj,'de',len(S))
for k,l in enumerate(leg):print(k,*S[k],l,sep='\t')
