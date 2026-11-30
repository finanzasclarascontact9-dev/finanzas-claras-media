import json,subprocess,wave
lines=json.load(open(__import__('sys').argv[1]))
GAP=0.35
durs=[]
for i in range(len(lines)):
    w=wave.open(f'assets/l{i}.wav'); durs.append(w.getnframes()/w.getframerate())
# build concatenated audio with gaps
inputs=[];flt=[]
for i in range(len(lines)):
    inputs+=['-i',f'assets/l{i}.wav']
parts=''.join(f'[{i}:a]apad=pad_dur={GAP}[a{i}];' for i in range(len(lines)))
cat=''.join(f'[a{i}]' for i in range(len(lines)))+f'concat=n={len(lines)}:v=0:a=1[out]'
subprocess.run(['ffmpeg','-y',*inputs,'-filter_complex',parts+cat,'-map','[out]','-ar','44100','assets/voice.wav'],check=True,capture_output=True)
LEAD=0.2
starts=[];t=LEAD
for d in durs:
    starts.append(t); t+=d+GAP
total=round(t+1.5,2)
scenes=[];anim=[]
for i,l in enumerate(lines):
    s=starts[i]; e=(starts[i+1] if i+1<len(lines) else total); dur=round(e-s,2)
    extra=''
    if l['kind'] in('step','split'):
        extra=f'<div class="num" id="n{i}">{l["n"]}</div>'
    if l['kind']=='split':
        extra+=f'<div class="bar" id="bar{i}"><div class="seg a" id="sa{i}"></div><div class="seg b" id="sb{i}"></div></div><div class="legend" id="lg{i}"><span class="ya">AHORRO</span><span class="rb">GUSTOS</span></div>'
    if l['kind']=='hook':
        extra=f'<div class="drain" id="dr{i}"><i></i><i></i><i></i><i></i><i></i></div>'
    scenes.append(f'''<div class="scene clip{" split" if l["kind"]=="split" else ""}{" host" if l["kind"] in ("hook","cta") else ""}" id="s{i}" data-start="{s-0.05 if i else 0:.2f}" data-duration="{dur+0.05 if i else dur+s:.2f}" data-track-index="{i%2}">
  {extra}
  <div class="big" id="b{i}">{l["big"]}</div>
  <div class="sub" id="u{i}">{l["sub"]}</div>
  <div class="cap" id="c{i}">{l["say"]}</div>
</div>''')
    anim.append(f'''tl.fromTo("#s{i}",{{opacity:0}},{{opacity:1,duration:0.2}},{s:.2f});
tl.fromTo("#b{i}",{{y:60,opacity:0,scale:0.92}},{{y:0,opacity:1,scale:1,duration:0.45,ease:"back.out(1.6)"}},{s+0.05:.2f});
tl.fromTo("#u{i}",{{y:30,opacity:0}},{{y:0,opacity:1,duration:0.35,ease:"power2.out"}},{s+0.35:.2f});
tl.fromTo("#c{i}",{{opacity:0}},{{opacity:1,duration:0.3}},{s+0.2:.2f});
if(document.getElementById("n{i}"))tl.fromTo("#n{i}",{{scale:0,rotation:-30}},{{scale:1,rotation:0,duration:0.5,ease:"back.out(2)"}},{s:.2f});
if(document.getElementById("sa{i}")){{tl.fromTo("#sa{i}",{{width:"0%"}},{{width:"60%",duration:0.8,ease:"power3.out"}},{s+0.6:.2f});tl.fromTo("#sb{i}",{{width:"0%"}},{{width:"40%",duration:0.8,ease:"power3.out"}},{s+0.9:.2f});tl.fromTo("#lg{i}",{{opacity:0}},{{opacity:1,duration:0.4}},{s+1.2:.2f});}}
tl.to("#b{i}",{{scale:1.05,duration:{dur},ease:"none"}},{s+0.5:.2f});
if(document.getElementById("dr{i}"))tl.fromTo("#dr{i} i",{{y:-80,opacity:0}},{{y:0,opacity:1,duration:0.5,stagger:0.12,ease:"bounce.out"}},{s+0.3:.2f});''')
html=f'''<!doctype html>
<html lang="es" data-resolution="portrait"><head><meta charset="UTF-8"/>
<meta name="viewport" content="width=1080, height=1920"/>
<script src="./lib/gsap.min.js"></script>
<style>
:root{{--navy:#081024;--yel:#FFD54A;--red:#FF5C5C;--ink:#fff}}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px;overflow:hidden;background:var(--navy)}}
#root{{position:relative;width:1080px;height:1920px;background:radial-gradient(circle at 50% 30%,#13224a 0%,#081024 65%);font-family:"Arial Black",Arial,sans-serif;color:var(--ink)}}
.brand{{position:absolute;top:110px;left:0;right:0;text-align:center;font-size:40px;letter-spacing:8px;color:var(--yel);z-index:5}}
.foot{{position:absolute;top:160px;left:60px;right:60px;text-align:center;font-family:Arial,sans-serif;font-size:28px;color:#9fb0d8;z-index:5}}
.scene{{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;padding:0 70px;text-align:center}}
.big{{font-size:96px;line-height:1.08;font-weight:900}}
.y{{color:var(--yel)}}
.sub{{margin-top:50px;font-family:Arial,sans-serif;font-size:50px;color:#c9d4f2;font-weight:700}}
.cap{{position:absolute;left:70px;right:70px;bottom:400px;font-family:Arial,sans-serif;font-size:46px;line-height:1.3;font-weight:700;color:#fff;background:rgba(0,0,0,.45);border-radius:24px;padding:26px 30px}}
.split{{justify-content:flex-start;padding-top:330px}}
.host{{justify-content:flex-start;padding-top:860px}}
.num{{width:230px;height:230px;border-radius:50%;background:var(--yel);color:var(--navy);font-size:150px;line-height:230px;font-weight:900;margin-bottom:70px}}
.bar{{display:flex;width:820px;height:70px;border-radius:35px;overflow:hidden;margin-top:60px;background:#1b2b57}}
.seg{{height:100%}}.seg.a{{background:var(--yel)}}.seg.b{{background:var(--red)}}
.legend{{display:flex;justify-content:space-between;width:820px;margin-top:18px;font-family:Arial,sans-serif;font-size:36px;font-weight:700}}
.ya{{color:var(--yel)}}.rb{{color:var(--red)}}
.drain{{display:flex;gap:26px;margin-bottom:70px}}
.drain i{{display:block;width:90px;height:90px;border-radius:50%;background:var(--yel);box-shadow:inset -10px -10px 0 rgba(0,0,0,.18)}}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{total}" data-width="1080" data-height="1920">
<div class="brand">FINANZAS CLARAS</div>
{chr(10).join(scenes)}
<div class="foot">Contenido educativo, no constituye asesoría financiera</div>
<audio id="vo" src="./assets/voice.wav" data-start="0" data-duration="{total}" data-track-index="9" data-volume="1"></audio>
</div>
<script>
const tl=gsap.timeline({{paused:true}});
{chr(10).join(anim)}
window.__timelines["main"]=tl;tl.seek(0);
</script></body></html>'''
open('index.html','w').write(html)
print('total',total,starts)
