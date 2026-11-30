const fs=require('fs'),{chromium}=require('playwright'),T=require('./lib.js');
const {poses,Y,R,L,N,star}=T;
// zona segura central 1235x338 -> x 406..1641, y 407..745
const coin=(x,y,s,o)=>`<g transform="translate(${x},${y}) scale(${s})" opacity="${o}"><circle r="50" fill="${Y}"/><circle r="40" fill="none" stroke="#E0A800" stroke-width="5" stroke-dasharray="3 3"/><text y="14" text-anchor="middle" font-family="Arial Black" font-size="44" fill="#E0A800">$</text></g>`;
const deco=[[120,160,1.6,.16],[300,880,1.1,.12],[1850,200,1.4,.14],[1700,930,1.8,.12],[80,620,.9,.1],[1960,640,1.0,.12],[820,90,.8,.1],[1250,1060,.9,.1]].map(a=>coin(...a)).join('');
const svg=`<svg xmlns="http://www.w3.org/2000/svg" width="2048" height="1152" viewBox="0 0 2048 1152"><defs><radialGradient id="bg" cx="30%" cy="45%" r="85%"><stop offset="0" stop-color="#1b2b57"/><stop offset="1" stop-color="#081024"/></radialGradient></defs>
<rect width="2048" height="1152" fill="url(#bg)"/>${deco}
<g opacity=".5">${star(250,330,18,Y)}${star(1800,480,16,R)}${star(1600,160,14,L)}${star(420,980,16,L)}${star(1900,860,18,Y)}</g>
<g transform="translate(440,418) scale(1.0)">${poses.firma()}</g>
<text x="800" y="580" font-family="Arial Black,Arial" font-weight="900" font-size="132" fill="${Y}" letter-spacing="5">FINANZAS</text>
<text x="800" y="702" font-family="Arial Black,Arial" font-weight="900" font-size="132" fill="#fff" letter-spacing="5">CLARAS</text>
<rect x="804" y="728" width="170" height="9" rx="4" fill="${R}"/>
</svg>`;
fs.writeFileSync('banner.svg',svg);
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:2048,height:1152}});
await p.setContent(`<body style="margin:0">${svg}</body>`);await p.screenshot({path:'banner_youtube.png'});
// version con zona segura marcada (solo para revisar)
await p.setContent(`<body style="margin:0;position:relative">${svg}<div style="position:absolute;left:406px;top:407px;width:1235px;height:338px;border:4px dashed #0f0"></div></body>`);await p.screenshot({path:'banner_check.png'});
await b.close();})();
