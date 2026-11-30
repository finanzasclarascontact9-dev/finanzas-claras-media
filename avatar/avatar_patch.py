import json,wave,numpy as np,re,sys
lines=json.load(open('lines.json'));GAP=0.35;LEAD=0.2
durs=[]
for i in range(len(lines)):
    w=wave.open(f'assets/l{i}.wav');durs.append(w.getnframes()/w.getframerate())
starts=[];t=LEAD
for d in durs: starts.append(t);t+=d+GAP
total=round(t+0.6,2)
pose=lambda i:'firma' if lines[i]['kind']=='hook' else ('celebrando' if lines[i]['kind']=='cta' else 'contento')
# envelope
w=wave.open('assets/voice.wav');sr=w.getframerate();x=np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).astype(float)
if w.getnchannels()>1:x=x.reshape(-1,w.getnchannels()).mean(1)
x/=32768;win=0.075;n=int(total/win)
env=[np.sqrt(np.mean(x[int(k*win*sr):int((k+1)*win*sr)]**2)) if int((k+1)*win*sr)<=len(x) else 0 for k in range(n)]
mx=max(env) or 1;env=[e/mx for e in env]
seq=[];prev=-1;toggle=0
for k,e in enumerate(env):
    m=0 if e<0.08 else (1 if e<0.28 else 2)
    if m==2:
        toggle+=1
        if toggle%5==0:m=3
    if m!=prev:seq.append((round(k*win,3),m));prev=m
imgs=''.join(f'<div class="av" id="av_{p}">'+''.join(f'<img class="m{i}" src="./assets/{p}_{i}.png"/>' for i in range(4))+'</div>' for p in ('firma','contento','celebrando'))
css='''.av{position:absolute;top:205px;left:50%;width:391px;height:430px;margin-left:-195px;opacity:0;z-index:6}
.av img{position:absolute;inset:0;width:100%;height:100%;opacity:0}'''
js=[]
for p in ('firma','contento','celebrando'):js.append(f'tl.set("#av_{p}",{{opacity:0}},0);')
cur=None
for i in range(len(lines)):
    p=pose(i);s=0 if i==0 else starts[i]-0.02
    if p!=cur:
        for q in ('firma','contento','celebrando'):js.append(f'tl.set("#av_{q}",{{opacity:{1 if q==p else 0}}},{s:.2f});')
        if p in('firma','celebrando'):js.append(f'tl.fromTo("#av_{p}",{{y:80,scale:0.8}},{{y:0,scale:1,duration:0.5,ease:"back.out(2)"}},{max(s,0):.2f});')
        cur=p
for t_,m in seq:
    for k in range(4):js.append(f'tl.set(".m{k}",{{opacity:{1 if k==m else 0}}},{t_:.3f});')
h=open('index.html').read()
h=h.replace('</style>',css+'\n</style>',1)
h=h.replace('<div class="foot">',imgs+'<div class="foot">',1)
h=h.replace('window.__timelines["main"]=tl;','\n'.join(js)+'\nwindow.__timelines["main"]=tl;',1)
open('index.html','w').write(h);print('patched',len(seq),'mouth changes',total)
