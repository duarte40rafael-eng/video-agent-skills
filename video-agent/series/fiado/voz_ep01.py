# alinha a narração ao texto. uso: python3 voz_ep01.py voz.mp3 whisper.json   -> voz_ep01.js (tempos, boca, legendas)
import json,re,difflib,subprocess,sys,numpy as np
SR=16000;INI=.12;FIM=2.9 # respiro antes e depois
v=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',sys.argv[1],'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True,check=True).stdout,np.float32)
tok=lambda s:re.findall(r'\w+',s.lower())
leg=[];ref=[];dono=[]
for k,l in enumerate(open('ep01-legendas.txt').read().strip().split('\n')):
    a,_,b=l.partition(' = ');leg.append(a);w=tok(b or a);ref+=w;dono+=[k]*len(w)
assert ref==tok(open('ep01-narracao.txt').read()),'legendas e narração diferentes'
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
aj=0
for k in range(len(S)):
    c=[s for s in sil if s[0]-.25<=S[k][0]<=s[1]+.25]
    if c:s=min(c,key=lambda s:abs(s[1]-S[k][0]));S[k][0]=s[1];aj+=1;(k and S[k-1].__setitem__(1,s[0]))
for k in range(1,len(S)):assert S[k][0]>S[k-1][0]+.15,(k,leg[k],S[k-1],S[k])
for k,x in {36:51.1}.items():S[k-1][1]=x-.04;S[k][0]=x # conferido no som: a fala emenda sem silêncio
S=[[round(a+INI,3),round(max(b,a+.2)+INI,3)] for a,b in S];D=round(len(v)/SR+INI+FIM,2);n=int(D*30)+2
x=np.pad(v,(int(INI*SR),int((FIM+1)*SR)));f=SR//30;b=np.sqrt([(x[max(0,int(i*SR/30)-f//2):int(i*SR/30)+f]**2).mean() for i in range(n)]);b=np.clip(b/np.percentile(b[b>.01],88),0,1);b[b<.1]=0
open('voz_ep01.js','w').write('window.VOZ='+json.dumps(dict(D=D,t=S,boca=[round(float(z),2) for z in b],leg=leg),ensure_ascii=False))
print('duração',D,'| falas ajustadas no silêncio',aj,'de',len(S))
for k,l in enumerate(leg):print(k,*S[k],l)
