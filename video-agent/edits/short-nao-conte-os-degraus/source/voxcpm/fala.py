# uso: python fala.py jobs.json  -> [{text,out,seed,ref,ref_text,cfg,passos}]
import sys,json,time,torch,random,numpy as np,soundfile as sf
torch.set_num_threads(4);from voxcpm import VoxCPM
t=time.time();m=VoxCPM.from_pretrained('m',load_denoiser=False,optimize=False);print('PRONTO',round(time.time()-t),next(m.tts_model.parameters()).dtype,flush=True)
for j in json.load(open(sys.argv[1])):
    t=time.time();s=j.get('seed',1);torch.manual_seed(s);random.seed(s);np.random.seed(s);k={}
    if j.get('ref'):k['reference_wav_path']=j['ref']
    if j.get('ref_text'):k.update(prompt_wav_path=j['ref'],prompt_text=j['ref_text'])
    w=m.generate(text=j['text'],cfg_value=j.get('cfg',2.0),inference_timesteps=j.get('passos',10),**k)
    sf.write(j['out'],w,m.tts_model.sample_rate);print('PRONTO',j['out'],round(len(w)/m.tts_model.sample_rate,1),'s em',round(time.time()-t),flush=True)
