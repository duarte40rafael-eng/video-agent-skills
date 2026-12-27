# troca o timbre: python troca.py alvo.wav entrada.wav saida.wav [entrada saida ...]
import sys,torch,librosa,soundfile as sf,numpy as np
sys.path.insert(0,'oficial')
from chatterbox.src.chatterbox.vc import ChatterboxVC
from chatterbox.src.chatterbox.models.s3gen import S3Gen
from chatterbox.src.chatterbox.models.voice_encoder import VoiceEncoder
torch.set_num_threads(4);g=S3Gen();g.load_state_dict(torch.load('m/s3gen_v3.pt',weights_only=True),strict=False);g.eval()
v=ChatterboxVC(g,'cpu');ve=VoiceEncoder();ve.load_state_dict(torch.load('m/ve.pt',map_location='cpu',weights_only=True));ve.eval()
emb=lambda f:(lambda e:e/np.linalg.norm(e))(ve.embeds_from_wavs([librosa.load(f,sr=16000)[0]],sample_rate=16000).mean(0))
a=sys.argv[1:];v.set_target_voice(a[0]);A=emb(a[0]);O=emb('refs/f2.wav')
for i,o in zip(a[1::2],a[2::2]):
    w=v.generate(i);sf.write(o,w[0].numpy(),v.sr);e=emb(o);print('PRONTO',o,'parecida com o narrador %.2f, com a mulher da amostra %.2f'%(e@A,e@O),flush=True)
