const T=require('./lib.js');const {N,Y,R,L,D,M,base,glasses,cheeks,legs}=T;
const arm=(d,hx,hy)=>`<path d="${d}" stroke="${N}" stroke-width="8" fill="none" stroke-linecap="round"/><circle cx="${hx}" cy="${hy}" r="12" fill="#fff" stroke="${N}" stroke-width="5"/>`;
const pupils=`<circle cx="121" cy="129" r="9" fill="${N}"/><circle cx="179" cy="129" r="9" fill="${N}"/><circle cx="125" cy="125" r="3" fill="#fff"/><circle cx="183" cy="125" r="3" fill="#fff"/>`;
const eye=(x)=>`<path d="M${x-14} 134 Q${x} 112 ${x+14} 134" stroke="${N}" stroke-width="8" fill="none" stroke-linecap="round"/>`;
const brows=`<path d="M100 86 Q118 76 136 86" stroke="${N}" stroke-width="6.5" fill="none" stroke-linecap="round"/><path d="M164 86 Q182 76 200 86" stroke="${N}" stroke-width="6.5" fill="none" stroke-linecap="round"/>`;
const mag=`<circle cx="270" cy="64" r="26" fill="#fff"/><circle cx="270" cy="64" r="26" fill="${L}" fill-opacity=".55" stroke="${N}" stroke-width="7"/><path d="M258 52 Q264 44 274 44" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round"/><path d="M270 90 L270 100" stroke="${N}" stroke-width="7" stroke-linecap="round"/>`;
const out=`<svg id="av" xmlns="http://www.w3.org/2000/svg" viewBox="0 10 300 300" width="640" height="640" style="position:absolute;left:220px;top:215px;opacity:0;z-index:6;overflow:visible;transform-origin:50% 100%">
<ellipse id="shadow" cx="150" cy="298" rx="78" ry="7" fill="#000" opacity=".35"/>
<g id="sq"><g id="legs">${legs}</g>
<g id="tilt">
<g id="armLrest">${arm('M54 150 Q24 160 30 190',30,200)}</g>
<g id="armLup" opacity="0">${arm('M54 152 Q18 146 28 114',28,104)}</g>
<g id="armR">${arm('M246 152 Q282 156 270 126',270,116)}<g id="mag">${mag}</g></g>
${base}${glasses}
<g id="pupils">${pupils}</g><g id="happy" opacity="0">${eye(118)}${eye(182)}</g>
<g id="brows">${brows}</g>${cheeks}
<g id="m0">${M.closed}</g><g id="m1" opacity="0">${M.half}</g><g id="m2" opacity="0">${M.open}</g><g id="m3" opacity="0">${M.o}</g><g id="m4" opacity="0">${M.wide}</g>
</g></g></svg>`;
require('fs').writeFileSync('layers.html',out);console.log(out.length);
