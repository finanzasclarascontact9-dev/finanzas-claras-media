// Animación genérica: se incrusta en index.html por build.py (usa S, D, TOT, N, MOUTH)
const tl=gsap.timeline({paused:true});
const q=(s,r=document)=>Array.from(r.querySelectorAll(s));
tl.from('#hdr',{y:-60,opacity:0,duration:.5,ease:'power3.out'},0).from('#hline',{scaleX:0,duration:.6,ease:'power3.out'},.2);
tl.to('#ldot',{opacity:.2,duration:.5,repeat:Math.floor(TOT),yoyo:true,ease:'none'},0);
const tkw=document.getElementById('tk').scrollWidth/3;
tl.fromTo('#prog',{scaleX:0},{scaleX:1,duration:TOT,ease:'none'},0);
tl.to('#rays',{rotation:360*TOT/40,duration:TOT,ease:'none'},0);
tl.fromTo('#tk',{x:0},{x:-Math.min(tkw*2,TOT*90),duration:TOT,ease:'none'},0);
const end=i=>i+1<N?S[i+1]:TOT;
for(let i=0;i<N;i++){
  const sc=document.getElementById('s'+i),s=S[i],d=D[i],HO=sc.dataset.hero=='1'?.9:0,big=sc.dataset.big=='1';
  tl.fromTo(sc,{opacity:0,y:40,scale:1},{opacity:1,y:0,duration:.35,ease:'power2.out'},Math.max(0,s-.15));
  if(i>0){tl.to('#bg'+i,{opacity:1,duration:.4},s-.2);
    if(big){tl.fromTo('#whip',{x:0},{x:HZ?4200:3400,duration:.45,ease:'power2.inOut',immediateRender:false},s-.35);tl.fromTo('#flash',{opacity:.55},{opacity:0,duration:.35,immediateRender:false},s-.05);}
    else tl.fromTo('#flash',{opacity:.3},{opacity:0,duration:.25,immediateRender:false},s-.1);
    if(i<N-1)tl.fromTo('#monej',{y:0,scaleY:1},{y:-70,scaleY:1.06,duration:.16,yoyo:true,repeat:1,ease:'power2.out',immediateRender:false},s);}
  q('.hero',sc).forEach(h=>{
    tl.fromTo(h,{opacity:0,scale:.1,rotation:-25},{opacity:1,scale:1,rotation:0,duration:.45,ease:'back.out(2.4)',immediateRender:false},s-.05);
    tl.to(h,{scale:1.06,duration:.22,yoyo:true,repeat:1,ease:'sine.inOut'},s+.4);
    tl.to(h,{opacity:0,scale:.3,x:360,y:-300,rotation:20,duration:.35,ease:'power3.in'},s+HO-.05);});
  q('.glow',sc).forEach(g=>{tl.fromTo(g,{opacity:0,scale:.4},{opacity:1,scale:1.15,duration:.4,immediateRender:false},s-.05);tl.to(g,{opacity:0,duration:.3},s+HO-.05)});
  q('.chapimg',sc).forEach(k=>{tl.fromTo(k,{opacity:0,scale:.1,rotation:-30},{opacity:1,scale:1,rotation:0,duration:.5,ease:'back.out(2.5)',immediateRender:false},s);
    tl.to(k,{y:-20,rotation:6,duration:1.2,yoyo:true,repeat:Math.max(0,Math.floor((d-.5)/1.2)),ease:'sine.inOut'},s+.5)});
  q('.chapk',sc).forEach(k=>tl.from(k,{y:-30,opacity:0,duration:.4},s+.15));
  q('.chapt',sc).forEach(k=>tl.from(k,{scale:.3,opacity:0,duration:.5,ease:'back.out(2)'},s+.25));
  q('.chaps',sc).forEach(k=>tl.from(k,{y:30,opacity:0,duration:.4},s+.6));
  q('.stk',sc).forEach(k=>{const t=s+HO+Math.max(1.2,d*.45);tl.fromTo(k,{opacity:0,scale:0,rotation:-40},{opacity:1,scale:1,rotation:8,duration:.45,ease:'back.out(3)',immediateRender:false},t);
    tl.to(k,{rotation:-8,y:-12,duration:.9,yoyo:true,repeat:Math.max(0,Math.floor((d-HO-d*.45)/.9)),ease:'sine.inOut'},t+.45)});
  q('.ghost',sc).forEach(g=>{tl.fromTo(g,{opacity:0,scale:.8},{opacity:.16,scale:1,duration:.6,immediateRender:false},s+HO);
    tl.fromTo(g,{rotation:-6,y:0},{rotation:6,y:-30,duration:Math.max(1,d-HO),ease:'sine.inOut',immediateRender:false},s+HO)});
  q('.part',sc).forEach((p,j)=>{tl.fromTo(p,{x:0,y:0,opacity:1,scale:.3,rotation:0},{x:+p.dataset.x,y:+p.dataset.y,scale:1,rotation:+p.dataset.r,duration:.9,ease:'power3.out',immediateRender:false},s+.02+(j%3)*.04);
    tl.to(p,{opacity:0,duration:.3},s+.75+(j%3)*.04)});
  q('.rain',sc).forEach(r=>{const t0=s+.1+(+r.dataset.d);tl.fromTo(r,{y:0,opacity:1,rotation:0},{y:1900,rotation:+r.dataset.r,duration:2.2,ease:'power1.in',immediateRender:false},t0)});
  if(i<N-1)tl.to(sc,{opacity:0,y:-30,duration:.25,ease:'power2.in'},end(i)-.2);
  tl.fromTo('#cap'+i,{opacity:0,y:20},{opacity:1,y:0,duration:.3},s);
  if(i<N-1)tl.to('#cap'+i,{opacity:0,duration:.2},end(i)-.15);
  q('.badge',sc).forEach(b=>tl.from(b,{scale:0,rotation:-40,duration:.5,ease:'back.out(2.2)'},s));
  q('.ttl',sc).forEach(b=>tl.from(b,{x:60,opacity:0,duration:.45,ease:'power3.out'},s+.08));
  q('.namecard .n',sc).forEach(b=>tl.from(b,{scale:0,duration:.6,ease:'back.out(2)'},s+(i==0?.7:0)));
  q('.namecard .s',sc).forEach(b=>tl.from(b,{y:40,opacity:0,duration:.4},s+(i==0?1.1:.4)));
  q('.cnt',sc).forEach(c=>{const o={v:+c.dataset.from},to=+c.dataset.to,dec=+c.dataset.dec,cm=c.dataset.comma=='1',sg=c.dataset.sign=='1';
    const fmt=v=>{let t=Math.abs(v).toLocaleString('en-US',{minimumFractionDigits:dec,maximumFractionDigits:dec,useGrouping:cm});return (v<0?'−':(sg&&v>0?'+':''))+t};
    c.textContent=fmt(o.v);tl.to(o,{v:to,duration:1.6,ease:'power2.out',onUpdate:()=>c.textContent=fmt(o.v)},s+HO+.4);
    tl.to(sc,{scale:1.05,duration:.12,yoyo:true,repeat:1,ease:'power2.out'},s+HO+2.0);
    tl.fromTo(c,{color:'#fff'},{color:ACC[i],duration:.15,yoyo:true,repeat:1,immediateRender:false},s+HO+2.0)});
  const rv=q('.rv',sc);rv.forEach((r,j)=>tl.from(r,{scale:0,opacity:0,duration:.5,ease:'back.out(2)'},s+HO+1.6+j*Math.max(.5,(d-2.4-HO)/Math.max(1,rv.length))));
  q('.vbar',sc).forEach((b,j)=>tl.from(b,{scaleY:0,transformOrigin:b.dataset.neg=='1'?'50% 0%':'50% 100%',duration:.4,ease:'back.out(1.6)'},s+HO+.3+j*.16));
  const hb=q('.hbv',sc),hn=q('.hbn',sc);hb.forEach((b,j)=>{const at=s+HO+.5+j*Math.max(.8,(d-1.5-HO)/hb.length);
    tl.fromTo(b,{width:0},{width:+b.dataset.w,duration:.8,ease:'power3.out'},at);
    tl.fromTo(hn[j],{left:0,opacity:0},{left:+b.dataset.w+20,opacity:1,duration:.8,ease:'power3.out'},at)});
  q('.coin',sc).forEach((c,j)=>{const dx=c.dataset.dir=='out'?560:-560;
    tl.fromTo(c,{x:0,y:0,opacity:0},{x:dx,y:(j%3-1)*50,opacity:1,duration:1.1,ease:'power1.inOut'},s+HO+d*.4+j*.35);
    tl.to(c,{opacity:0,duration:.2},s+HO+d*.4+1.1+j*.35)});
}
// MONE: grande en intro -> esquina -> grande en cierre
tl.from('#mone',{y:-1200,rotation:-8,duration:.9,ease:'bounce.out'},0);
if(!HZ)tl.to('#mone',{x:-370,y:395,scale:.5,duration:.6,ease:'power3.inOut'},S[1]-.5);
tl.fromTo('#bub',{opacity:0,scale:.8},{opacity:1,scale:1,duration:.35,ease:'back.out(2)'},S[1]-.2);
tl.to('#bub',{opacity:0,duration:.3},S[N-1]-.6);
if(!HZ)tl.to('#mone',{x:0,y:0,scale:1,duration:.7,ease:'power3.inOut'},S[N-1]-.6);
tl.to('#mone',{rotation:4,duration:1.6,yoyo:true,repeat:Math.ceil(TOT/1.6),ease:'sine.inOut'},1);
tl.to({},{duration:0},TOT);
const pose=t=>t>=S[N-1]-.6?'celebrando':(t<S[1]-.5?'firma':'contento');
const imgs=q('#mone img');
window.renderAt=function(t){tl.seek(t,false);const k=Math.min(MOUTH.length-1,Math.floor(t*FPS));
  imgs.forEach(im=>im.style.opacity=0);document.getElementById('m_'+pose(t)+'_'+MOUTH[k]).style.opacity=1;};
window.TOTAL=TOT;
