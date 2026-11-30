const fs=require('fs'),{chromium}=require('playwright'),T=require('./lib.js');
const {poses,svg,M,base,glasses,pup,brow,cheeks,N,Y,R,L}=T;
fs.mkdirSync('pack/svg',{recursive:true});fs.mkdirSync('pack/png',{recursive:true});
const names=Object.keys(poses);
for(const n of names)fs.writeFileSync(`pack/svg/${n}.svg`,svg(poses[n]()));
// mouth frames (rostro solo + cuerpo contento) para lip-sync
const talk={cerrada:M.closed,media:M.half,abierta:M.open,o:M.o};
for(const k in talk){const p=`${T.legs}${arm()}`;}
function arm(){return ''}
for(const k in talk){const inner=poses.contento().replace(M.open,talk[k]);fs.writeFileSync(`pack/svg/boca_${k}.svg`,svg(inner));}
// perfil
const face=`<defs><radialGradient id="g" cx="50%" cy="35%" r="75%"><stop offset="0" stop-color="#13224a"/><stop offset="1" stop-color="#081024"/></radialGradient></defs><rect x="0" y="0" width="300" height="300" fill="url(#g)"/>${base}${glasses}${pup()}${brow('M100 86 Q118 76 136 86','M164 86 Q182 76 200 86')}${M.open}${cheeks}${T.star(34,40,10,Y)}${T.star(268,60,8,R)}`;
fs.writeFileSync('pack/perfil.svg',`<svg xmlns="http://www.w3.org/2000/svg" viewBox="20 10 260 260" width="1080" height="1080">${face}</svg>`);
// portada 1640x624
const cover=`<svg xmlns="http://www.w3.org/2000/svg" width="1640" height="624" viewBox="0 0 1640 624"><defs><radialGradient id="bg" cx="25%" cy="40%" r="90%"><stop offset="0" stop-color="#13224a"/><stop offset="1" stop-color="#081024"/></radialGradient></defs><rect width="1640" height="624" fill="url(#bg)"/>
<g transform="translate(120,40) scale(1.62)">${poses.firma()}</g>
<text x="720" y="290" font-family="Arial Black,Arial" font-weight="900" font-size="104" fill="${Y}" letter-spacing="6">FINANZAS</text>
<text x="720" y="395" font-family="Arial Black,Arial" font-weight="900" font-size="104" fill="#fff" letter-spacing="6">CLARAS</text>
<rect x="724" y="425" width="150" height="8" rx="4" fill="${R}"/>
<text x="724" y="486" font-family="Arial,sans-serif" font-weight="700" font-size="38" fill="${L}">Tu dinero, explicado sin complicarte.</text></svg>`;
fs.writeFileSync('pack/portada.svg',cover);
// hoja de expresiones
const labels={firma:'Pose firma (con lupa)',contento:'Contenta',sorprendido:'Sorprendida',preocupado:'Preocupada',pensando:'Pensando',explicando:'Explicando',celebrando:'Celebrando'};
const cards=names.map(n=>`<div class="c"><svg viewBox="0 0 300 330">${poses[n]()}</svg><div class="n">${labels[n]}</div></div>`).join('');
const html=`<!doctype html><meta charset="utf-8"><style>body{margin:0;background:#081024;font-family:Arial,sans-serif;color:#fff;padding:36px 40px;width:1500px;box-sizing:border-box}
h1{margin:0 0 4px;font-size:30px;color:#FFD54A;letter-spacing:1px}p{margin:0 0 22px;color:#C9D4F2;font-size:15px}
.g{display:grid;grid-template-columns:repeat(4,1fr);gap:20px}.c{background:#eef2fb;border-radius:20px;padding:12px;text-align:center;color:#081024}
.c svg{width:100%;height:auto;display:block}.n{font-weight:900;font-size:18px;margin-top:2px}
.b{background:#eef2fb;border-radius:20px;color:#081024;padding:16px;text-align:center;font-weight:900;font-size:16px}.b div{display:flex;justify-content:center;gap:6px}</style>
<h1>MONEDA LUPA · HOJA DE EXPRESIONES</h1><p>Siete poses listas para usar en videos, portadas y publicaciones.</p><div class="g">${cards}
<div class="c" style="display:flex;flex-direction:column;justify-content:center"><div style="display:flex;gap:6px;justify-content:center;flex-wrap:wrap">${['cerrada','media','abierta','o'].map(k=>`<svg viewBox="0 0 300 330" style="width:46%">${poses.contento().replace(M.open,talk[k])}</svg>`).join('')}</div><div class="n">Bocas para hablar</div></div></div>`;
fs.writeFileSync('hoja.html',html);
(async()=>{const b=await chromium.launch();
let p=await b.newPage({viewport:{width:1500,height:600},deviceScaleFactor:2});
await p.goto('file://'+process.cwd()+'/hoja.html');await p.screenshot({path:'hoja_expresiones.png',fullPage:true});
for(const [f,w,h] of [['perfil',1080,1080],['portada',1640,624]]){p=await b.newPage({viewport:{width:w,height:h}});await p.goto('file://'+process.cwd()+`/pack/${f}.svg`);await p.screenshot({path:`${f==='perfil'?'foto_perfil':'portada_facebook'}.png`});}
for(const n of [...names,'boca_cerrada','boca_media','boca_abierta','boca_o']){p=await b.newPage({viewport:{width:600,height:660}});await p.goto('file://'+process.cwd()+`/pack/svg/${n}.svg`);await p.screenshot({path:`pack/png/${n}.png`,omitBackground:true});}
await b.close();})();
