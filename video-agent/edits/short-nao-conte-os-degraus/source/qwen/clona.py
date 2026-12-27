import torch,sys,json,time,soundfile as sf
from qwen_tts import Qwen3TTSModel
torch.set_num_threads(4);j=json.load(open(sys.argv[1]))
m=Qwen3TTSModel.from_pretrained('base',device_map='cpu',dtype=torch.bfloat16)
p=m.create_voice_clone_prompt(ref_audio=j['ref'],ref_text=j['ref_text'])
for i in j['itens']:
    t=time.time();torch.manual_seed(i['seed']);w,sr=m.generate_voice_clone(text=i['text'],language='Portuguese',voice_clone_prompt=p,max_new_tokens=i.get('max',150))
    sf.write(i['out'],w[0],sr);print(i['out'],round(len(w[0])/sr,1),round(time.time()-t),flush=True)
