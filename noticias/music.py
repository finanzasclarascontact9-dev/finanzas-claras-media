import numpy as np,soundfile as sf,sys
from scipy.signal import butter,lfilter
SR=44100;BPM=118;beat=60/BPM;bar=4*beat
DUR=float(sys.argv[1]) if len(sys.argv)>1 else 80
N=int(DUR*SR);L=np.zeros(N);R=np.zeros(N)
rng=np.random.default_rng(7)
def lp(x,f,o=2):b,a=butter(o,f/(SR/2));return lfilter(b,a,x)
def hp(x,f,o=2):b,a=butter(o,f/(SR/2),'high');return lfilter(b,a,x)
def saw(f,t):return 2*((f*t)%1)-1
def add(sig,start,gain=1,pan=0):
    i=int(start*SR);j=min(N,i+len(sig))
    if i>=N:return
    s=sig[:j-i]*gain;L[i:j]+=s*(1-pan)/1;R[i:j]+=s*(1+pan)/1
def env(n,a=0.005,d=0.2,s=0.0,rel=0.05,length=None):
    t=np.arange(n)/SR
    e=np.minimum(1,t/a)*np.where(t<a,1,np.exp(-(t-a)/d)*(1-s)+s)
    if length:e*=np.clip((length-t)/rel,0,1)
    return e
midi=lambda m:440*2**((m-69)/12)
prog=[[50,53,57],[46,50,53],[41,45,48,53],[48,52,55]]  # Dm Bb F C
bass=[38,34,41,36]
nb=int(DUR/bar)+1
for b in range(nb):
    t0=b*bar;ch=prog[b%4]
    # pad
    n=int(bar*SR);t=np.arange(n)/SR
    pad=sum(saw(midi(m+12),t)+saw(midi(m+12)*1.004,t) for m in ch)/len(ch)
    pad=lp(pad,1400)*env(n,a=0.3,d=10,s=1,rel=0.3,length=bar)
    add(pad,t0,0.10,pan=0)
    # pulsing bass eighths
    for k in range(8):
        n=int(beat/2*SR);t=np.arange(n)/SR
        s=lp(saw(midi(bass[b%4]),t)+0.5*np.sin(2*np.pi*midi(bass[b%4]-12)*t),600)*env(n,d=0.12)
        add(s,t0+k*beat/2,0.35)
    # ticking hats 16ths
    for k in range(16):
        n=int(0.04*SR);s=hp(rng.standard_normal(n),7000)*env(n,a=0.001,d=0.012)
        add(s,t0+k*beat/4,0.10 if k%2 else 0.16,pan=0.3)
    # kick on 1 and 3, clap on 2 4
    for k in range(4):
        n=int(0.35*SR);t=np.arange(n)/SR
        if k%2==0:
            f=55+90*np.exp(-t*30);s=np.sin(2*np.pi*np.cumsum(f)/SR)*env(n,d=0.18)
            add(s,t0+k*beat,0.55)
        else:
            s=lp(hp(rng.standard_normal(n),900),5000)*env(n,a=0.002,d=0.06)
            add(s,t0+k*beat,0.18,pan=-0.2)
    # orchestral hit + brass stab every 4 bars
    if b%4==0:
        n=int(1.2*SR);t=np.arange(n)/SR
        hit=sum(saw(midi(m),t)+saw(midi(m)*1.006,t)+saw(midi(m+12),t) for m in [50,57,62,65])/12
        hit=lp(hit,3000)*env(n,a=0.004,d=0.35)
        boom=np.sin(2*np.pi*np.cumsum(45+40*np.exp(-t*8))/SR)*env(n,d=0.6)
        add(hit,t0,0.45);add(boom,t0,0.5)
    if b%2==1:
        for k,off in enumerate([2.5,3.0,3.5]):
            n=int(0.22*SR);t=np.arange(n)/SR
            st=sum(saw(midi(m+12),t) for m in ch)/3
            add(lp(st,2500)*env(n,a=0.01,d=0.1),t0+off*beat,0.18,pan=0.1*(k-1))
mix=np.stack([L,R],1)
fade=int(2*SR);mix[-fade:]*=np.linspace(1,0,fade)[:,None];mix[:int(0.05*SR)]*=np.linspace(0,1,int(0.05*SR))[:,None]
mix/=np.max(np.abs(mix))*1.12
sf.write('assets/music.wav',mix,SR)
print('ok',DUR)
