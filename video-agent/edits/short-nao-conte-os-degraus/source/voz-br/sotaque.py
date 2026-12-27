# transcreve os SONS (não as palavras): mostra o sotaque. tʃ/dʒ em "gente/noite/tinha/dito" = Brasil
import sys,os,json,torch,librosa
from transformers import Wav2Vec2ForCTC
D=os.path.expanduser('~/.fonemas');v={i:p for p,i in json.load(open(D+'/vocab.json')).items()};torch.set_num_threads(4)
m=Wav2Vec2ForCTC.from_pretrained(D).eval()
for f in sys.argv[1:]:
    y,_=librosa.load(f,sr=16000);out='';y=(y-y.mean())/(y.std()+1e-7)
    with torch.no_grad():ids=m(torch.tensor(y)[None]).logits[0].argmax(-1).tolist()
    p=None
    for i in ids:
        if i!=p and i>3:out+=v[i]+' '
        p=i
    print(os.path.basename(f),'| africadas BR:',out.count('tʃ')+out.count('dʒ'),'| t/d+i sem africada:',sum(out.count(a+' '+b) for a in 'td' for b in('i','ɪ')),'\n  ',out,flush=True)
