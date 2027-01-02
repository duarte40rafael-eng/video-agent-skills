import torch,sys,json,time,soundfile as sf
from qwen_tts import Qwen3TTSModel
torch.set_num_threads(4)
j=json.load(open(sys.argv[1]));t=time.time()
m=Qwen3TTSModel.from_pretrained(j.get('modelo','vd'),device_map='cpu',dtype=torch.bfloat16);print('carregou',round(time.time()-t),flush=True)
for i in j['itens']:
    t=time.time();torch.manual_seed(i.get('seed',1))
    w,sr=m.generate_voice_design(text=i['text'],language='Portuguese',instruct=i['instruct'],max_new_tokens=i.get('max',700))
    sf.write(i['out'],w[0],sr);print(i['out'],round(len(w[0])/sr,1),'s em',round(time.time()-t),flush=True)
