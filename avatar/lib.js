const N='#081024',Y='#FFD54A',D='#E0A800',R='#FF5C5C',L='#C9D4F2';
const base=`<circle cx="150" cy="140" r="102" fill="${Y}" stroke="${N}" stroke-width="7"/>
<circle cx="150" cy="140" r="93" fill="none" stroke="${D}" stroke-width="9" stroke-dasharray="5 5"/>
<circle cx="150" cy="140" r="76" fill="none" stroke="${D}" stroke-width="4"/>`;
const legs=`<path d="M122 240 L118 284 M178 240 L182 284" stroke="${N}" stroke-width="8" stroke-linecap="round"/>
<path d="M92 292 Q92 276 116 278 Q136 280 134 292 Z" fill="#fff" stroke="${N}" stroke-width="5" stroke-linejoin="round"/>
<path d="M208 292 Q208 276 184 278 Q164 280 166 292 Z" fill="#fff" stroke="${N}" stroke-width="5" stroke-linejoin="round"/>`;
const arm=(d,hx,hy,extra='')=>`<path d="${d}" stroke="${N}" stroke-width="8" fill="none" stroke-linecap="round"/><circle cx="${hx}" cy="${hy}" r="12" fill="#fff" stroke="${N}" stroke-width="5"/>${extra}`;
const glasses=`<circle cx="118" cy="125" r="29" fill="#fff" fill-opacity=".45" stroke="${N}" stroke-width="7"/><circle cx="182" cy="125" r="29" fill="#fff" fill-opacity=".45" stroke="${N}" stroke-width="7"/><path d="M147 122 H153" stroke="${N}" stroke-width="7"/>`;
const pup=(dx=0,dy=0,r=9)=>`<circle cx="${121+dx}" cy="${129+dy}" r="${r}" fill="${N}"/><circle cx="${179+dx}" cy="${129+dy}" r="${r}" fill="${N}"/><circle cx="${125+dx}" cy="${125+dy}" r="3" fill="#fff"/><circle cx="${183+dx}" cy="${125+dy}" r="3" fill="#fff"/>`;
const brow=(l,r)=>`<path d="${l}" stroke="${N}" stroke-width="6.5" fill="none" stroke-linecap="round"/><path d="${r}" stroke="${N}" stroke-width="6.5" fill="none" stroke-linecap="round"/>`;
const cheeks=`<circle cx="92" cy="168" r="11" fill="${R}" opacity=".55"/><circle cx="208" cy="168" r="11" fill="${R}" opacity=".55"/>`;
const M={
 open:`<path d="M112 168 Q150 214 188 168 Z" fill="${N}"/><path d="M130 190 Q150 205 170 190 Q150 180 130 190Z" fill="${R}"/>`,
 half:`<ellipse cx="150" cy="184" rx="26" ry="11" fill="${N}"/><path d="M136 188 Q150 195 164 188 Q150 183 136 188Z" fill="${R}"/>`,
 closed:`<path d="M116 178 Q150 196 184 178" stroke="${N}" stroke-width="7" fill="none" stroke-linecap="round"/>`,
 o:`<ellipse cx="150" cy="190" rx="15" ry="20" fill="${N}"/><ellipse cx="150" cy="200" rx="9" ry="8" fill="${R}"/>`,
 wide:`<path d="M104 164 Q150 232 196 164 Z" fill="${N}"/><path d="M126 196 Q150 218 174 196 Q150 184 126 196Z" fill="${R}"/>`,
 worry:`<path d="M120 194 Q135 178 150 194 Q165 178 180 194" stroke="${N}" stroke-width="7" fill="none" stroke-linecap="round"/>`,
 smirk:`<path d="M124 186 Q150 180 178 170" stroke="${N}" stroke-width="7" fill="none" stroke-linecap="round"/>`
};
const star=(x,y,s,c)=>`<path d="M${x} ${y-s} Q${x} ${y} ${x+s} ${y} Q${x} ${y} ${x} ${y+s} Q${x} ${y} ${x-s} ${y} Q${x} ${y} ${x} ${y-s}Z" fill="${c}"/>`;
const mag=`<circle cx="262" cy="76" r="26" fill="#fff"/><circle cx="262" cy="76" r="26" fill="${L}" fill-opacity=".55" stroke="${N}" stroke-width="7"/><path d="M250 64 Q256 56 266 56" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round"/><path d="M262 102 L262 108" stroke="${N}" stroke-width="7" stroke-linecap="round"/>`;
const rest=(side)=> side==='L'?arm('M54 150 Q24 160 30 190',30,200):arm('M246 150 Q276 160 270 190',270,200);
const poses={
 firma:()=>`${legs}${arm('M246 150 Q268 152 262 124',262,114,'')}${mag}${rest('L')}${base}${glasses}${pup(0,0)}${brow('M100 86 Q118 76 136 86','M164 86 Q182 76 200 86')}${M.open}${cheeks}${star(40,60,9,R)}${star(250,24,10,N)}`,
 contento:()=>`${legs}${rest('L')}${rest('R')}${base}${glasses}${pup(0,0)}${brow('M100 86 Q118 76 136 86','M164 86 Q182 76 200 86')}${M.open}${cheeks}${star(40,60,9,R)}${star(262,50,10,N)}`,
 sorprendido:()=>`${legs}${arm('M54 150 Q22 130 34 100',34,90)}${arm('M246 150 Q278 130 266 100',266,90)}${base}${glasses}${pup(0,0,6)}${brow('M98 76 Q118 62 138 76','M162 76 Q182 62 202 76')}${M.o}${cheeks}<text x="150" y="30" text-anchor="middle" font-size="40" font-weight="900" font-family="Arial Black,Arial" fill="${R}">!</text>${star(40,50,10,N)}${star(262,50,10,N)}`,
 preocupado:()=>`${legs}${rest('L')}${rest('R')}${base}${glasses}${pup(0,-3,7)}${brow('M98 92 L138 78','M162 78 L202 92')}${M.worry}<path d="M236 56 Q226 80 236 90 Q248 80 236 56Z" fill="${L}" stroke="${N}" stroke-width="4" stroke-linejoin="round"/>`,
 pensando:()=>`${legs}${rest('L')}${arm('M246 170 Q262 224 202 228',196,226)}${base}${glasses}${pup(5,-5,9)}${brow('M100 92 Q118 90 136 94','M164 78 Q182 66 200 80')}${M.smirk}${cheeks}<text x="258" y="52" text-anchor="middle" font-size="46" font-weight="900" font-family="Arial Black,Arial" fill="${N}">?</text>${star(40,56,9,R)}`,
 explicando:()=>`${legs}${arm('M54 150 Q22 128 26 92',26,82,`<path d="M26 72 L26 52" stroke="${N}" stroke-width="7" stroke-linecap="round"/>`)}${rest('R')}${base}${glasses}${pup(-4,-2,9)}${brow('M100 86 Q118 76 136 86','M164 86 Q182 76 200 86')}${M.half}${cheeks}${star(262,50,10,R)}`,
 celebrando:()=>{const eye=(x)=>`<path d="M${x-14} 134 Q${x} 112 ${x+14} 134" stroke="${N}" stroke-width="8" fill="none" stroke-linecap="round"/>`;
  const conf=[[40,40,R],[80,18,Y],[220,14,N],[262,60,R],[20,120,N],[280,150,Y],[60,250,Y],[250,240,R]].map(([x,y,c],i)=>`<rect x="${x}" y="${y}" width="12" height="6" rx="2" fill="${c}" transform="rotate(${i*37} ${x} ${y})"/>`).join('');
  return `${legs}${arm('M54 150 Q14 124 28 82',28,72)}${arm('M246 150 Q286 124 272 82',272,72)}${base}${glasses}${eye(118)}${eye(182)}${brow('M100 90 Q118 80 136 90','M164 90 Q182 80 200 90')}${M.wide}${cheeks}${conf}${star(48,20,11,N)}${star(252,22,11,R)}`;}
};
const svg=(inner,vb='0 0 300 330')=>`<svg xmlns="http://www.w3.org/2000/svg" viewBox="${vb}" width="600" height="${vb==='0 0 300 330'?660:600}">${inner}</svg>`;
module.exports={N,Y,R,L,D,base,glasses,pup,brow,M,cheeks,star,poses,svg,mag,legs};
