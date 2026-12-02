# Efectos de sonido sintetizados (gratis): whoosh, swish, pop, ding, tick, boom. Uso: python3 sfx.py workdir total
import json,sys,numpy as np,soundfile as sf
from scipy.signal import butter,lfilter
SR=44100;W=sys.argv[1];TOT=float(sys.argv[2]);N=int(TOT*SR);out=np.zeros(N)
rng=np.random.default_rng(3)
def bp(x,lo,hi):b,a=butter(2,[lo/(SR/2),hi/(SR/2)],'band');return lfilter(b,a,x)
def whoosh(dur=.45,g=.5):
    n=int(dur*SR);t=np.arange(n)/SR;x=rng.standard_normal(n)
    # barrido de filtro: suma de bandas con envolventes desplazadas
    y=np.zeros(n)
    for k,f in enumerate(np.geomspace(300,5000,8)):
        e=np.exp(-((t/dur-(k/8))**2)/.02);y+=bp(x,f*.7,min(f*1.4,20000))*e
    return g*y/np.abs(y).max()*np.sin(np.pi*t/dur)
def pop(g=.55):
    n=int(.12*SR);t=np.arange(n)/SR;f=900*np.exp(-t*25)+250
    return g*np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*30)
def ding(g=.35):
    n=int(.9*SR);t=np.arange(n)/SR
    y=sum(a*np.sin(2*np.pi*f*t)*np.exp(-t*d) for f,a,d in [(1318.5,1,5),(1975.5,.6,7),(2637,.3,9)])
    y2=np.zeros(n);k=int(.09*SR);y2[k:]=sum(a*np.sin(2*np.pi*f*t[:n-k])*np.exp(-t[:n-k]*d) for f,a,d in [(1760,1,5),(2637,.5,7)])
    return g*(y+y2)/2.5
def tick(g=.3):
    n=int(.06*SR);t=np.arange(n)/SR;return g*np.sin(2*np.pi*1500*t)*np.exp(-t*80)
def boom(g=.7):
    n=int(1.2*SR);t=np.arange(n)/SR;f=120*np.exp(-t*3)+40
    return g*(np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*3.5)+.3*bp(rng.standard_normal(n),80,800)*np.exp(-t*8))
FX={'whoosh':lambda:whoosh(),'swish':lambda:whoosh(.3,.28),'pop':pop,'ding':ding,'tick':tick,'boom':boom}
for name,t0 in json.load(open(W+'/sfx.json')):
    s=FX[name]();i=int(t0*SR);j=min(N,i+len(s))
    if 0<=i<N:out[i:j]+=s[:j-i]
out=np.clip(out,-1,1);sf.write(W+'/assets/sfx.wav',np.stack([out,out],1),SR);print('sfx ok')
