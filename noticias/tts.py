# Voz de MONE con Kokoro (gratis, local). Uso: python3 tts.py episode.json workdir
import json,sys,os,soundfile as sf
from kokoro_onnx import Kokoro
ep=json.load(open(sys.argv[1]));W=sys.argv[2];os.makedirs(W+'/assets',exist_ok=True)
M=os.environ.get('KOKORO_DIR',os.path.expanduser('~/kokoro'))
k=Kokoro(M+'/kokoro-v1.0.onnx',M+'/voices-v1.0.bin')
for i,l in enumerate(ep['lines']):
    a,sr=k.create(l['say'],voice='em_alex',speed=1.08,lang='es')
    sf.write(f'{W}/assets/l{i}.wav',a,sr);print(i,round(len(a)/sr,2))
