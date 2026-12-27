# narração + trilha: python3 voz.py (precisa do Kokoro em $KOKORO_DIR e de assets/mix.wav, feito por som.py)
import json,os,subprocess,numpy as np
H=os.path.dirname(os.path.abspath(__file__));P=H+'/..';K=os.environ.get('KOKORO_DIR',os.path.expanduser('~/.video-creation-skills/kokoro'))
E=os.path.abspath(H+'/../../../../.claude/video-creation-skills/engine/scripts/tts_kokoro.py');J=H+'/narracao.json';V=P+'/assets/voz';SR=48000
S=json.load(open(J))['scenes']
def tts(sc):
    json.dump({'scenes':sc},open(V+'/s.json','w'));subprocess.run([K+'/.tts-venv/bin/python',E,'--raw','--script',V+'/s.json','--out',V],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
def dur(i):return json.load(open(V+'/durations.json'))[i]-.3
for s in S:s['speed']=.9 if s.get('who')=='coisa' else 1.0
tts(S)
again=[]
for s in S:
    k=1.12 if s.get('who')=='coisa' else 1.0   # a coisa fica mais lenta por causa do tom grave
    if dur(s['id'])*k>s['max']:s['speed']*=dur(s['id'])*k/s['max']*1.03;again.append(s)
if again:tts(again)
FX={None:'highpass=f=70,acompressor=threshold=-20dB:ratio=3:attack=5:release=80','mae':'highpass=f=160,lowpass=f=2600,aecho=0.8:0.5:35|60:0.25|0.15,acompressor=threshold=-20dB:ratio=3',
 'coisa':'asetrate=20160,aresample=48000,atempo=1.063,highpass=f=60,aecho=0.8:0.6:28|70:0.3|0.2,acompressor=threshold=-20dB:ratio=3'}
def rd(f,af='anull',ch=1):
    r=subprocess.run(['ffmpeg','-v','error','-i',f,'-af',af+',aresample=48000','-ac',str(ch),'-f','f32le','-'],capture_output=True,check=True).stdout;return np.frombuffer(r,np.float32).astype(float)
bed=rd(P+'/assets/mix.wav');N=len(bed);vo=np.zeros(N)
for s in S:
    a=rd(f"{V}/{s['id']}.wav",FX[s.get('who')]);act=a[np.abs(a)>.02];a*=.16/np.sqrt((act**2).mean())
    if s.get('who')=='mae':a*=.92
    i=int((s['at']-.1)*SR);n=min(len(a),N-i);vo[i:i+n]+=a[:n];end=s['at']+len(a)/SR-.1
    nx=next((q['at'] for q in S if q['at']>s['at']),75.5);print(s['id'],f"{s['at']:.2f}-{end:.2f} limite {s['at']+s['max']:.2f} vel {s['speed']:.2f}",'SOBREPOE' if end>nx+.15 else '')
env=(np.convolve(np.abs(vo),np.ones(9600)/9600,'same')>.004).astype(float);env=np.convolve(env,np.ones(7200)/7200,'same')
m=np.tanh((bed*(1-.62*env)*.8+vo*1.25))
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar','48000','-ac','1','-i','-','-af','loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000','-ac','2',P+'/assets/mix-voz.wav'],input=m.astype(np.float32).tobytes(),check=True)
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar','48000','-ac','1','-i','-','-ar','16000',P+'/assets/so-voz.wav'],input=(vo*.9).astype(np.float32).tobytes(),check=True)
