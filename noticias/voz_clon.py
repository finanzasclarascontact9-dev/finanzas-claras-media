# Voz clonada (Chatterbox Multilingual, licencia MIT, local y gratis).
# Uso: python voz_clon.py episodio.json workdir referencia.wav     -> escribe workdir/assets/l{i}.wav
# También: python voz_clon.py --ref entrada.(m4a|ogg|mp3|wav) salida_ref.wav   (prepara la muestra de referencia)
import sys,os,json,re,subprocess,time
def prep_ref(src,dst):
    # mono 24 kHz, sin silencios largos, volumen normalizado; se queda con ~12 s de habla continua
    tmp=dst+'.full.wav'
    subprocess.run(['ffmpeg','-v','error','-y','-i',src,'-ac','1','-ar','24000','-af',
      'highpass=f=70,loudnorm=I=-18:TP=-2,silenceremove=start_periods=1:start_threshold=-42dB:stop_periods=-1:stop_duration=0.6:stop_threshold=-42dB,loudnorm=I=-18:TP=-2',tmp],check=True)
    import soundfile as sf;a,sr=sf.read(tmp);n=len(a)/sr
    st=min(max(0,n/2-6),max(0,n-12));subprocess.run(['ffmpeg','-v','error','-y','-ss',str(st),'-t','12','-i',tmp,dst],check=True)
    os.remove(tmp);print('referencia',dst,round(min(12,n),1),'s de',round(n,1),'s')
if sys.argv[1]=='--ref':prep_ref(sys.argv[2],sys.argv[3]);sys.exit()
import torch,torchaudio as ta
from chatterbox.mtl_tts import ChatterboxMultilingualTTS
EP=json.load(open(sys.argv[1]));W=sys.argv[2];REF=sys.argv[3];os.makedirs(W+'/assets',exist_ok=True)
torch.set_num_threads(os.cpu_count() or 2)
m=ChatterboxMultilingualTTS.from_pretrained(device='cpu')
for i,l in enumerate(EP['lines']):
    txt=l['say'];words=len(txt.split());exp=words/2.6;best=None
    for k in range(3):
        torch.manual_seed(1234+k);t=time.time()
        w=m.generate(txt,language_id='es',audio_prompt_path=REF,exaggeration=float(EP.get('voice_exaggeration',0.5)),cfg_weight=float(EP.get('voice_cfg',0.5)),temperature=0.7)
        d=w.shape[-1]/m.sr
        ok=0.55*exp<=d<=1.9*exp+1;best=(w,d) if best is None or ok else best
        print(i,k,round(d,2),'s (esperado ~',round(exp,1),')',round(time.time()-t),'s',flush=True)
        if ok:best=(w,d);break
    w=best[0]
    # recorta silencio al final y deja 0.1 s
    ta.save(f'{W}/assets/l{i}.wav',w,m.sr)
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'{W}/assets/l{i}.wav','-af','silenceremove=start_periods=1:start_threshold=-50dB,areverse,silenceremove=start_periods=1:start_threshold=-50dB,areverse',f'{W}/assets/l{i}_t.wav'],check=True)
    os.replace(f'{W}/assets/l{i}_t.wav',f'{W}/assets/l{i}.wav')
