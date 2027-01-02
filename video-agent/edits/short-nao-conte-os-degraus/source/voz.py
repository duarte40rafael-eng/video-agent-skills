# narração: gera as falas (Kokoro), monta a faixa com as pausas e grava tempos.json (falas e palavras)
# uso: python3 voz.py   (precisa do Kokoro em ~/.video-creation-skills/kokoro e do whisper-cli do short-editing)
import json,os,re,subprocess,difflib,tempfile
import numpy as np
H=os.path.dirname(os.path.abspath(__file__));R=os.path.abspath(H+'/../../../..');SR=48000
K=os.path.expanduser('~/.video-creation-skills/kokoro');A=H+'/../assets';os.makedirs(A,exist_ok=True)
S=json.load(open(H+'/narracao.json'))['scenes'];W=tempfile.mkdtemp()
# silêncio ANTES de cada fala (s)
PRE=dict(zip('01 02 03 04 05 06 07 08 09 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24'.split(),
 [.12,.3,.35,1.5,1.7,1.15,.2,.45,.45,.6,1.25,.45,.4,.75,.35,1.1,.55,.6,.6,2.3,1.15,.45,1.5,.75]));FIM=2.6
for v in('pm_alex','pf_dora'):
    json.dump({'scenes':[{'id':s['id'],'text':s.get('falar',s['text']),'speed':s.get('vel',.96)} for s in S if s.get('voice','pm_alex')==v]},open(f'{W}/{v}.json','w'))
    subprocess.run([K+'/.tts-venv/bin/python',R+'/.claude/video-creation-skills/engine/scripts/tts_kokoro.py','--raw','--script',f'{W}/{v}.json','--out',W+'/raw','--voice',v,'--speed','0.96'],env={**os.environ,'KOKORO_DIR':K},check=True,capture_output=True)
def tom(k,extra=''): return f'asetrate={int(24000*k)},aresample={SR},atempo={1/k:.5f}'+extra
FX={'n':tom(1.06,',highpass=f=70,equalizer=f=3200:t=q:w=1.2:g=2.5,acompressor=threshold=-20dB:ratio=3:attack=6:release=90'),
 '08':tom(.92,',highpass=f=90,acompressor=threshold=-20dB:ratio=3'),
 '15':tom(1.17,',highpass=f=160,acompressor=threshold=-20dB:ratio=3,aecho=0.8:0.5:110|230:0.28|0.16')}
def ler(f,fx):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-af',fx,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)
    a=np.where(np.abs(x)>.012)[0];x=x[max(0,a[0]-int(.04*SR)):a[-1]+int(.12*SR)]
    r=np.sqrt(np.mean(x[np.abs(x)>.02]**2));return x*.13/r
t=0;L=[];P=[]
for s in S:
    x=ler(f"{W}/raw/{s['id']}.wav",FX.get(s['id'],FX['n']));t=62.32 if s['id']=='23' else t+PRE[s['id']];L.append({'id':s['id'],'a':round(t,3),'b':round(t+len(x)/SR,3),'text':s['text']});P.append((t,x));t+=len(x)/SR
D=round(t+FIM,2);M=np.zeros(int(D*SR)+SR)
for a,x in P:i=int(a*SR);M[i:i+len(x)]+=x
M=M[:int(D*SR)]
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-',A+'/voz.wav'],input=M.astype(np.float32).tobytes(),check=True)
subprocess.run(['ffmpeg','-v','error','-y','-i',A+'/voz.wav','-ar','16000',W+'/v.wav'],check=True)
subprocess.run([R+'/.claude/skills/short-editing/.runtime/whisper/whisper-cli','-m',os.path.expanduser('~/.cache/whisper-cpp/ggml-large-v3-turbo-q5_0.bin'),'-l','pt','-ml','1','-sow','-oj','-of',W+'/o','-f',W+'/v.wav'],check=True,capture_output=True)
O=[(x['text'].strip(),x['offsets']['from']/1000) for x in json.load(open(W+'/o.json'))['transcription'] if x['text'].strip()]
print('OUVIDO:',' '.join(w for w,_ in O))
n=lambda s:re.sub(r'\W','',s.lower())
ws=[(l,w) for l in L for w in l['text'].split()]
m={}
for b in difflib.SequenceMatcher(None,[n(w) for _,w in ws],[n(w) for w,_ in O]).get_matching_blocks():
    for i in range(b.size):m[b.a+i]=O[b.b+i][1]
i=0
for l in L:
    w=l['text'].split();c=np.cumsum([0]+[len(x)+1.5 for x in w]);est=l['a']+(l['b']-l['a']-.1)*c[:-1]/c[-1];ts=[]
    for k in range(len(w)):
        q=m.get(i+k);v=q if q is not None and abs(q-est[k])<.45 else est[k];ts.append(round(max(l['a'],v,ts[-1]+.06 if ts else 0),3))
    l['w']=[[a,b] for a,b in zip(w,ts)];i+=len(w)
json.dump({'D':D,'falas':L},open(H+'/tempos.json','w'),ensure_ascii=False,indent=0)
open(H+'/tempos.js','w').write('window.TEMPOS='+json.dumps({'D':D,'falas':L},ensure_ascii=False))
print('duração',D);[print(l['id'],l['a'],l['b'],l['text']) for l in L]
