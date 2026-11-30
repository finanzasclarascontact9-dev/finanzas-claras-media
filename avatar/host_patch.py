import json,wave,math,random,numpy as np
LAY='/tmp/claude-0/-home-claude/ea4aa8bf-d09f-56d1-9ca4-9acc87001887/scratchpad/avatar/layers.html'
lines=json.load(open('lines.json'));GAP=0.35;LEAD=0.2
durs=[]
for i in range(len(lines)):
    w=wave.open(f'assets/l{i}.wav');durs.append(w.getnframes()/w.getframerate())
starts=[];t=LEAD
for d in durs: starts.append(t);t+=d+GAP
total=round(t+1.5,2);n=len(lines)
ends=[starts[i]+durs[i] for i in range(n)]
# envelope
w=wave.open('assets/voice.wav');sr=w.getframerate();x=np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).astype(float)
if w.getnchannels()>1:x=x.reshape(-1,w.getnchannels()).mean(1)
x/=32768;WIN=0.06;K=int(total/WIN)
env=[float(np.sqrt(np.mean(x[int(k*WIN*sr):int((k+1)*WIN*sr)]**2))) if int((k+1)*WIN*sr)<=len(x) else 0. for k in range(K)]
mx=max(env) or 1;env=[e/mx for e in env]
sm=[0]*K
for k in range(K):
    a=env[max(0,k-1):k+2];sm[k]=sum(a)/len(a)
# windows
INTRO=(0.0,starts[1]-0.5)          # avatar on screen
OUT=(starts[n-1]-0.1,total)
def active(t):
    return INTRO[0]<=t<INTRO[1] or OUT[0]<=t<OUT[1]
js=[]
A=js.append
# entrance/exit intro
A('tl.set("#av",{opacity:1},0);')
A('tl.fromTo("#av",{y:-1100,rotation:-6},{y:0,rotation:0,duration:0.85,ease:"bounce.out"},0);')
te=INTRO[1]
A(f'tl.to("#av",{{scaleY:0.9,scaleX:1.05,duration:0.14,ease:"power1.out"}},{te-0.14:.2f});')
A(f'tl.to("#av",{{x:1250,y:-250,rotation:28,scaleY:1,scaleX:1,duration:0.5,ease:"power2.in"}},{te:.2f});')
A(f'tl.set("#av",{{opacity:0}},{te+0.52:.2f});')
# outro entrance
to=OUT[0]
A(f'tl.set("#av",{{opacity:1,x:0,y:0,rotation:0,scale:0}},{to:.2f});')
A(f'tl.to("#av",{{scale:1,duration:0.8,ease:"elastic.out(1,0.55)"}},{to:.2f});')
# outro state switches
A(f'tl.set("#armLrest",{{opacity:0}},{to:.2f});tl.set("#armLup",{{opacity:1}},{to:.2f});tl.set("#mag",{{opacity:0}},{to:.2f});tl.set("#happy",{{opacity:1}},{to:.2f});tl.set("#pupils",{{opacity:0}},{to:.2f});')
# svg origins
A('tl.set("#sq",{svgOrigin:"150 292"},0);tl.set("#tilt",{svgOrigin:"150 150"},0);tl.set("#armR",{svgOrigin:"246 152"},0);tl.set("#armLup",{svgOrigin:"54 152"},0);tl.set("#armLrest",{svgOrigin:"54 150"},0);tl.set("#pupils",{svgOrigin:"150 129"},0);tl.set("#brows",{svgOrigin:"150 82"},0);')
# speech-driven body motion + mouth
prev=-1;tog=0
for k in range(K):
    tt=k*WIN
    if not active(tt):continue
    e=sm[k]
    A(f'tl.to("#sq",{{y:{-e*18:.1f},scaleY:{1+e*0.04:.3f},scaleX:{1-e*0.025:.3f},duration:{WIN},ease:"none"}},{tt:.3f});')
    rot=3.2*math.sin(2*math.pi*tt/2.3)+2.2*math.sin(2*math.pi*tt/0.9+1)*e
    A(f'tl.to("#tilt",{{rotation:{rot:.2f},x:{2.5*math.sin(2*math.pi*tt/3.1):.1f},duration:{WIN},ease:"none"}},{tt:.3f});')
    m=0 if env[k]<0.07 else (1 if env[k]<0.26 else 2)
    if m==2:
        tog+=1
        if tog%5==0:m=3
    if OUT[0]<=tt and m==2:m=4
    if m!=prev:
        for q in range(5):A(f'tl.set("#m{q}",{{opacity:{1 if q==m else 0}}},{tt:.3f});')
        prev=m
# look around + brows emphasis
for i in range(n):
    if i in (0,n-1):
        s=starts[i]
        A(f'tl.to("#brows",{{y:-9,duration:0.14,ease:"power2.out"}},{s+0.05:.2f});tl.to("#brows",{{y:0,duration:0.3,ease:"power2.inOut"}},{s+0.55:.2f});')
        A(f'tl.to("#brows",{{y:-6,duration:0.12}},{s+1.6:.2f});tl.to("#brows",{{y:0,duration:0.25}},{s+2.0:.2f});')
# pupils look
for tt in np.arange(0.9,INTRO[1]-0.3,1.1):
    A(f'tl.to("#pupils",{{x:{3*math.sin(tt*2.1):.1f},y:{1.5*math.cos(tt*1.7):.1f},duration:0.3,ease:"power2.inOut"}},{tt:.2f});')
# blinks
for tt in [1.7,3.9,6.0]:
    pass
bl=[1.5,3.6,5.6]+[]  # intro window ends ~4.7
for tt in [1.5,3.4]:
    A(f'tl.to("#pupils",{{scaleY:0.08,duration:0.06,yoyo:true,repeat:1}},{tt:.2f});')
# waves
A('tl.to("#armR",{rotation:-16,duration:0.32,ease:"sine.inOut",yoyo:true,repeat:5},0.8);')
A('tl.to("#armR",{rotation:-6,duration:0.7,ease:"sine.inOut",yoyo:true,repeat:3},2.9);')
A('tl.to("#armLrest",{rotation:5,duration:0.9,ease:"sine.inOut",yoyo:true,repeat:4},0.8);')
reps=int((total-to-0.5)/0.3)
A(f'tl.fromTo("#armR",{{rotation:6}},{{rotation:-22,duration:0.3,ease:"sine.inOut",yoyo:true,repeat:{reps}}},{to+0.5:.2f});')
A(f'tl.fromTo("#armLup",{{rotation:-6}},{{rotation:22,duration:0.3,ease:"sine.inOut",yoyo:true,repeat:{reps}}},{to+0.65:.2f});')
# outro hop at the end of each phrase
A(f'tl.to("#av",{{y:-30,duration:0.18,ease:"power2.out",yoyo:true,repeat:1}},{to+1.2:.2f});')
# confetti
random.seed(7);cols=['#FFD54A','#FF5C5C','#C9D4F2','#ffffff']
conf='';
for j in range(36):
    cx=random.randint(80,1000);dl=to+0.15+random.random()*0.5
    conf+=f'<i class="cf" id="cf{j}" style="left:{cx}px;background:{cols[j%4]}"></i>'
    A(f'tl.set("#cf{j}",{{opacity:0}},0);tl.set("#cf{j}",{{opacity:1}},{dl:.2f});tl.fromTo("#cf{j}",{{y:-60,rotation:0}},{{y:{random.randint(900,1500)},rotation:{random.randint(-540,540)},duration:{1.6+random.random()*1.0:.2f},ease:"power1.in",immediateRender:false}},{dl:.2f});tl.set("#cf{j}",{{opacity:0}},{dl+2.7:.2f});')
css='''#s0 .sub{display:none}
.cf{position:absolute;top:150px;width:18px;height:10px;border-radius:2px;opacity:0;z-index:7}'''
h=open('index.html').read()
h=h.replace('</style>',css+'\n</style>',1)
h=h.replace('<div class="foot">',open(LAY).read()+conf+'<div class="foot">',1)
h=h.replace('window.__timelines["main"]=tl;','\n'.join(js)+'\nwindow.__timelines["main"]=tl;',1)
open('index.html','w').write(h);print('ok',total,starts)
