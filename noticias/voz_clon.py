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
import unicodedata
NUM=set('cero uno una dos tres cuatro cinco seis siete ocho nueve diez once doce trece catorce quince dieciséis veinte veintiséis treinta cuarenta cincuenta sesenta setenta ochenta noventa cien ciento cientos mil millones millón punto por y'.split())
def norm(t):return [w for w in re.sub(r'[^a-zñ ]',' ',unicodedata.normalize('NFKD',t.lower()).encode('ascii','ignore').decode()).split()]
try:
    from faster_whisper import WhisperModel;ASR=WhisperModel('small',device='cpu',compute_type='int8')
except Exception as ex:ASR=None;print('sin verificación por transcripción:',ex)
def recall(wav,txt):
    if ASR is None:return 1.0
    seg,_=ASR.transcribe(wav,language='es');got=set(norm(' '.join(x.text for x in seg)))
    exp=[w for w in norm(txt) if w not in NUM and len(w)>2]
    return sum(w in got for w in exp)/max(1,len(exp))
MAXN=int(os.environ.get('VOZ_LOTE','4'));hechas=0
for i,l in enumerate(EP['lines']):
    if os.path.exists(f'{W}/assets/l{i}.wav'):continue   # reanudar: ya generada
    if hechas>=MAXN:print('LOTE_COMPLETO');sys.exit(3)     # se reinicia el proceso para liberar memoria
    hechas+=1
    txt=l['say'];words=len(txt.split());exp=words/2.6;best=None
    for k in range(3):
        torch.manual_seed(1234+k);t=time.time()
        w=m.generate(txt,language_id='es',audio_prompt_path=REF,exaggeration=float(EP.get('voice_exaggeration',0.5)),cfg_weight=float(EP.get('voice_cfg',0.5)),temperature=0.7)
        d=w.shape[-1]/m.sr
        ta.save(f'{W}/assets/_try.wav',w,m.sr);rc=recall(f'{W}/assets/_try.wav',txt)
        ok=0.55*exp<=d<=1.9*exp+1 and rc>=0.75;best=(w,d) if best is None or ok else best
        print(i,k,round(d,2),'s (esperado ~',round(exp,1),') palabras ok',round(rc,2),round(time.time()-t),'s',flush=True)
        if ok:best=(w,d);break
    w=best[0]
    # recorta silencio al final y deja 0.1 s
    ta.save(f'{W}/assets/l{i}.wav',w,m.sr)
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'{W}/assets/l{i}.wav','-af','silenceremove=start_periods=1:start_threshold=-50dB,areverse,silenceremove=start_periods=1:start_threshold=-50dB,areverse',f'{W}/assets/l{i}_t.wav'],check=True)
    os.replace(f'{W}/assets/l{i}_t.wav',f'{W}/assets/l{i}.wav')
