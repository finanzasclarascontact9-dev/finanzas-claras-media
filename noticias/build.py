# Arma voz completa, tiempos, lip-sync e index.html a partir de episode.json.
# Uso: python3 build.py episode.json workdir     (después de tts.py)
import json,sys,os,wave,subprocess,shutil,html as H
import numpy as np
EP=json.load(open(sys.argv[1]));W=sys.argv[2];HERE=os.path.dirname(os.path.abspath(__file__))
A=W+'/assets';LINES=EP['lines'];N=len(LINES);GAP=0.35;LEAD=0.3;FPS=30
# ---- voz y tiempos
d=[]
for i in range(N):
    w=wave.open(f'{A}/l{i}.wav');d.append(w.getnframes()/w.getframerate())
ins=[];f=''
for i in range(N):ins+=['-i',f'{A}/l{i}.wav'];f+=f'[{i}:a]apad=pad_dur={GAP}[a{i}];'
f+=f"anullsrc=r=24000:cl=mono,atrim=0:{LEAD}[lead];[lead]"+''.join(f'[a{i}]' for i in range(N))+f'concat=n={N+1}:v=0:a=1[o]'
subprocess.run(['ffmpeg','-v','error','-y',*ins,'-filter_complex',f,'-map','[o]','-ar','44100','-ac','1',f'{A}/voice.wav'],check=True)
S=[];t=LEAD
for x in d:S.append(round(t,3));t+=x+GAP
TOT=round(t+1.6,2);D=[round(x,3) for x in d]
json.dump({'starts':S,'durs':D,'total':TOT},open(W+'/timing.json','w'))
# ---- lip-sync
w=wave.open(f'{A}/voice.wav');sr=w.getframerate();x=np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).astype(float)/32768
nf=int(TOT*FPS);env=[]
for k in range(nf):
    s=x[int(k/FPS*sr):int((k+1)/FPS*sr)];env.append(float(np.sqrt(np.mean(s**2))) if len(s) else 0)
mx=np.percentile([e for e in env if e>0],95);env=[min(1,e/mx) for e in env]
MOUTH=[0 if e<0.08 else 1 if e<0.33 else (3 if k%7==0 else 2) for k,e in enumerate(env)]
# ---- recursos
for p in ['firma','contento','celebrando']:
    for k in range(4):shutil.copy(f'{HERE}/../avatar/pack/talk/{p}_{k}.png',A)
gs=os.path.join(HERE,'node_modules/gsap/dist/gsap.min.js')
shutil.copy(gs if os.path.exists(gs) else os.path.join(W,'node_modules/gsap/dist/gsap.min.js'),A)

e=H.escape
# ---- imágenes: iconos 3D Fluent Emoji (Microsoft, licencia MIT) vía @iconify-json/fluent-emoji
ICJ=next(x for x in [os.path.join(HERE,'node_modules/@iconify-json/fluent-emoji/icons.json'),os.path.join(W,'node_modules/@iconify-json/fluent-emoji/icons.json')] if os.path.exists(x))
ICONS=json.load(open(ICJ));AL=ICONS.get('aliases',{})
def icon(name,size,cls='',style=''):
    n=name
    while n in AL and n not in ICONS['icons']:n=AL[n]['parent']
    if n not in ICONS['icons']:
        import difflib;raise SystemExit(f'Icono desconocido "{name}". Parecidos: {difflib.get_close_matches(name,list(ICONS["icons"]),6,.5)}')
    ic=ICONS['icons'][n];w=ic.get('width',ICONS.get('width',32));h=ic.get('height',ICONS.get('height',32))
    return f'<svg class="{cls}" style="{style}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{size}" height="{size}">{ic["body"]}</svg>'
import random
RNG=random.Random(11)
def imgs(sc):return sc.get('img') or []
# tema de color por bloque de noticia (cambia el fondo en cada noticia)
THEMES={0:('#1a2d5e','#081024','#FFD54A'),1:('#123a7a','#06102a','#4FC3FF'),2:('#0e5a4e','#04161a','#3DDC97'),3:('#4a2378','#120724','#C08BFF'),'tip':('#6a4a08','#1a1003','#FFD54A')}
TH=[];cur=0
for l in LINES:
    sc=l['scene']
    if sc.get('badge'):cur=sc['badge']
    t=sc.get('theme') or ('tip' if sc.get('title','').upper().startswith('TIP') else (0 if sc['type'] in ('intro','outro') else cur))
    TH.append(t if t in THEMES else 0)
COL={'red':'var(--red)','green':'var(--green)','yel':'var(--yel)','white':'#fff','panel':'var(--panel)'}
def pill(p,size=44):
    c=p.get('color','red');fg='var(--navy)' if c in('green','yel') else '#fff'
    return f'<span class="pill rv" style="background:{COL[c]};color:{fg};font-size:{size}px">{e(p["text"])}</span>'
def head(sc):
    b=sc.get('badge');o=''
    if b:o+=f'<div class="badge">{e(str(b))}</div>'
    o+=f'<div class="ttl" style="left:{205 if b else 60}px">{e(sc["title"])}<small>{e(sc.get("subtitle",""))}</small></div>'
    return o
def cnt(c):
    return (f'<span class="cnt" data-from="{c["from"]}" data-to="{c["to"]}" data-dec="{c.get("decimals",2)}" '
            f'data-comma="{1 if c.get("comma") else 0}" data-sign="{1 if c.get("sign") else 0}">{c["from"]}</span>')
HZ=EP.get('format')=='horizontal'
def scene(i,sc):
    T=sc['type'];o=''
    if T=='chapter':
        im=imgs(sc) or ['open-book']
        import math
        for k in range(12):
            a=k/12*6.283+RNG.uniform(-.2,.2);r=RNG.uniform(380,560)
            o+=f'<div class="part" style="top:250px" data-x="{math.cos(a)*r:.0f}" data-y="{math.sin(a)*r:.0f}" data-r="{RNG.randint(-260,260)}">{icon(im[k%len(im)],RNG.choice([90,110,130]))}</div>'
        o+=f'<div class="chapimg">{icon(im[0],300)}</div><div class="chapk">CAPÍTULO {e(str(sc.get("num","")))}</div><div class="chapt">{e(sc["title"])}</div><div class="chaps">{e(sc.get("text",""))}</div>'
        return o
    if T=='intro':
        im=imgs(sc) or ['dollar-banknote','coin','money-bag','chart-increasing','newspaper']
        rain=''.join(f'<div class="rain" data-d="{RNG.uniform(0,1.6):.2f}" data-r="{RNG.randint(-200,200)}" style="left:{RNG.randint(-40,980)}px">{icon(im[k%len(im)],RNG.choice([110,140,170]))}</div>' for k in range(16))
        return rain+f''+(f'<div class="namecard"><div class="n" style="font-size:112px;letter-spacing:3px">MONE<span style="color:#fff">ticias</span></div><div class="s">Las <span class="yel">{len([l for l in LINES if l["scene"].get("badge")])} noticias</span> de finanzas de hoy</div></div>' if EP.get('section','MONEticias')=='MONEticias' else f'<div class="namecard"><div class="n" style="font-size:{sc.get("size",100)}px;letter-spacing:2px">{e(sc.get("title","MONE"))}</div><div class="s">{e(sc.get("text",""))}</div></div>')
    if T=='outro':
        im=imgs(sc) or ['party-popper','money-bag','star-struck','coin']
        conf=''
        for k in range(14):
            import math
            a=-3.1416*RNG.uniform(.05,.95);r=RNG.uniform(350,620)
            conf+=f'<div class="part" style="top:{300 if HZ else 840}px" data-x="{math.cos(a)*r:.0f}" data-y="{math.sin(a)*r:.0f}" data-r="{RNG.randint(-300,300)}">{icon(im[k%len(im)],RNG.choice([100,130,160]))}</div>'
        return conf+f'<div class="namecard"><div class="n" style="font-size:96px">{e(sc.get("title","SÍGUEME"))}</div><div class="s">{e(sc.get("text","MONEticias: noticias de finanzas cada mañana en 1 minuto"))}</div></div>'
    o+=head(sc)
    im=imgs(sc)
    if im:
        o=f'<div class="ghost">{icon(im[0],560)}</div>'+o
    if T=='stat':
        c=sc['counter'];col=COL.get(c.get('color','white'))
        o+=(f'<div class="card" style="left:90px;right:90px;top:190px;height:330px;text-align:center">'
            f'<div style="font-size:36px;color:var(--light);font-weight:600;margin-top:30px">{e(c.get("label",""))}</div>'
            f'<div class="big" style="font-size:{c.get("size",160)}px;line-height:1.08;color:{col}">{e(c.get("prefix",""))}{cnt(c)}{e(c.get("suffix",""))}</div></div>')
        o+='<div class="row" style="top:560px">'+''.join(pill(p) for p in sc.get('pills',[]))+'</div>'
        if sc.get('chips'):o+='<div class="row" style="top:665px">'+''.join(pill({'text':t,'color':'panel'},36) for t in sc['chips'])+'</div>'
        if sc.get('note'):o+=f'<div class="note rv" style="top:640px">{e(sc["note"])}</div>'
    elif T=='compare':
        a,b=sc['a'],sc['b']
        for side,v,brd in (('left',a,'rgba(201,212,242,.15)'),('right',b,'var(--red)')):
            o+=(f'<div class="card rv" style="{side}:90px;width:420px;top:220px;height:300px;text-align:center;border-color:{brd}">'
                f'<div style="font-size:38px;color:var(--light);margin-top:40px;font-weight:600">{e(v["label"])}</div><div class="big" style="font-size:{92 if len(v["value"])<=6 else max(50,int(92*6/len(v["value"])))}px">{e(v["value"])}</div></div>')
        if sc.get('pill'):o+='<div class="row" style="top:570px">'+pill(sc['pill'],46)+'</div>'
        if sc.get('note'):o+=f'<div class="note rv" style="top:680px">{e(sc["note"])}</div>'
    elif T=='flow':
        L,R=sc['left'],sc['right']
        lv=f'<span class="yel" style="font-size:64px">{cnt(L["counter"])}{e(L["counter"].get("suffix",""))}</span>' if L.get('counter') else ''
        o+=(f'<div class="box" style="left:70px;top:250px;background:var(--panel);border:4px solid var(--yel)">{e(L["title"])}<small>{e(L.get("sub",""))}</small>{lv}</div>'
            f'<div class="box" style="right:70px;top:250px;background:#0f1a3a;border:4px solid var(--light)">{e(R["title"])}<small>{e(R.get("sub",""))}</small></div>')
        dirn=sc.get('direction','out')
        o+=''.join(f'<div class="coin" data-dir="{dirn}" style="left:{230 if dirn=="out" else 790}px;top:330px;opacity:0"></div>' for _ in range(7))
        if sc.get('note'):o+=f'<div class="rv" style="position:absolute;left:70px;top:520px;width:380px;text-align:center;font-size:30px;color:var(--light)">{e(sc["note"])}</div>'
        if sc.get('pill'):o+='<div class="row" style="top:640px">'+pill(sc['pill'],42)+'</div>'
    elif T=='bars':
        vals=sc['values'];labs=sc['labels'];m=max(abs(v) for v in vals) or 1;k=180/m
        o+='<div class="axis"></div><div class="bars">'
        for v,l in zip(vals,labs):
            h=abs(v)*k;pos=f'bottom:190px' if v>=0 else f'top:190px'
            o+=(f'<div class="bc"><i class="vbar" data-neg="{1 if v<0 else 0}" style="{pos};height:{h:.0f}px;background:{"var(--green)" if v>=0 else "var(--red)"}"></i>'
                f'<em style="bottom:{150 if v>=0 else 190-h-50:.0f}px">{e(l)}</em></div>')
        o+='</div>'
        if sc.get('pill'):o+='<div class="row" style="top:630px">'+pill(sc['pill'],40)+'</div>'
    elif T=='hbars':
        it=sc['items'];m=max(abs(v['value']) for v in it) or 1;k=600/m
        for j,v in enumerate(it):
            c='green' if v['value']>=0 else 'red';wd=abs(v['value'])*k
            o+=(f'<div class="hb" style="top:{200+j*170}px"><div class="lab">{e(v["label"])}</div>'
                f'<div class="val hbv" data-w="{wd:.0f}" style="left:0;background:{COL[c]}"></div><div class="num hbn" data-w="{wd:.0f}" style="color:{COL[c]}">{e(v["text"])}</div></div>')
    if sc.get('source'):o+=f'<div class="src">Fuente: {e(sc["source"])}</div>'
    if im:
        o+='<div class="glow"></div>'
        if sc.get('badge'):
            for k in range(12):
                a=k/12*6.283+RNG.uniform(-.2,.2);r=RNG.uniform(380,560)
                import math
                o+=f'<div class="part" data-x="{math.cos(a)*r:.0f}" data-y="{math.sin(a)*r:.0f}" data-r="{RNG.randint(-260,260)}">{icon(im[k%len(im)],RNG.choice([90,110,130]))}</div>'
        ex=''.join(icon(x,200,'sub',f'margin:0 -10px') for x in im[1:3])
        o+=f'<div class="stk">{icon(im[1] if len(im)>1 else im[0],150)}</div>'
        o+=f'<div class="hero">{icon(im[0],420)}<div class="subs">{ex}</div></div>'
    return o
SC=''.join(f'<div class="scene" id="s{i}" data-hero="{1 if imgs(l["scene"]) and l["scene"]["type"] not in ("intro","outro") else 0}" data-big="{1 if l["scene"].get("badge") or l["scene"]["type"] in ("outro","chapter") else 0}" {"style=\"top:0;height:1400px\"" if l["scene"]["type"] in ("intro","outro") and not HZ else ""}>{scene(i,l["scene"])}</div>' for i,l in enumerate(LINES))
BG=''.join(f'<div class="bgl" id="bg{i}" style="background:radial-gradient(circle at 50% 30%,{THEMES[t][0]} 0%,{THEMES[t][1]} 68%);opacity:{1 if i==0 else 0}"></div>' for i,t in enumerate(TH))
ACC=json.dumps([THEMES[t][2] for t in TH])
CAPS=''.join(f'<span id="cap{i}">{e(l["cap"])}</span>' for i,l in enumerate(LINES))
IMGS=''.join(f'<img id="m_{p}_{k}" src="assets/{p}_{k}.png">' for p in ['firma','contento','celebrando'] for k in range(4))
TK=e(EP.get('ticker','FINANZAS CLARAS  •  EDUCACIÓN FINANCIERA EN 1 MINUTO'));TK=(TK+' &nbsp;•&nbsp; ')*3
CSS=open(os.path.join(HERE,'style.css')).read()+(open(os.path.join(HERE,'style_h.css')).read() if HZ else '')
html=f'''<!doctype html><html><head><meta charset="utf-8"><script src="assets/gsap.min.js"></script><style>{CSS}</style></head><body><div id="root">{BG}<div class="rays" id="rays"></div><div class="grid"></div><div class="prog" id="prog"></div>
<div class="hdr" id="hdr"><div class="live"><div class="dot" id="ldot"></div>{e(EP.get("section","MONEticias"))}</div><div class="brand">FINANZAS CLARAS</div><div class="date">{e(EP.get("date_label",""))}</div></div>
<div class="line" id="hline"></div>{SC}
<div id="mone"><div id="monej">{IMGS}</div></div><div class="bubble" id="bub">{CAPS}</div>
<div class="ticker"><div class="tlabel">{e(EP.get("ticker_label","HOY"))}</div><div id="tk">{TK}</div></div>
<div class="disc">Contenido educativo, no constituye asesoría financiera</div><div class="whip" id="whip"></div><div class="flash" id="flash"></div></div>
<script>const S={json.dumps(S)},D={json.dumps(D)},TOT={TOT},FPS=30,N={N};const MOUTH={json.dumps(MOUTH)},ACC={ACC},HZ={'true' if HZ else 'false'};
{open(os.path.join(HERE,'anim.js')).read()}</script></body></html>'''
open(W+'/index.html','w').write(html)
# ---- efectos de sonido (deben coincidir con anim.js)
EV=[['boom',0.05]]
for i,l in enumerate(LINES):
    sc=l['scene'];s0=S[i];hero=bool(imgs(sc)) and sc['type'] not in ('intro','outro');HO=.9 if hero else 0
    if i>0:EV.append(['whoosh' if (sc.get('badge') or sc['type'] in ('outro','chapter')) else 'swish',max(0,s0-.25)])
    if sc['type']=='chapter':EV+=[['boom',s0],['pop',s0+.1]]
    if hero:EV+=[['pop',s0],['pop',s0+HO+max(1.2,D[i]*.45)]]
    if sc['type']=='stat':EV.append(['ding',s0+HO+.4+1.6])
    if sc['type'] in('stat','compare','flow'):
        n=len(sc.get('pills',[]))+len(sc.get('chips',[]))+(1 if sc.get('pill') else 0)+(1 if sc.get('note') else 0)+(2 if sc['type']=='compare' else 0)
        for j in range(n):EV.append(['tick',s0+HO+1.6+j*max(.5,(D[i]-2.4-HO)/max(1,n))])
    if sc['type']=='outro':EV.append(['pop',s0+.2])
json.dump(EV,open(W+'/sfx.json','w'))
print('total',TOT,'starts',S)
