const fs=require('fs'),{chromium}=require('playwright'),T=require('./lib.js');
const {poses,svg,M}=T;fs.mkdirSync('pack/talk',{recursive:true});
const cfg={firma:M.open,contento:M.open,celebrando:M.wide,sorprendido:M.o,preocupado:M.worry,explicando:M.half,pensando:M.smirk};
const mouths=['closed','half','open','o'];
(async()=>{const b=await chromium.launch();
for(const p in cfg)for(let i=0;i<4;i++){
 const inner=poses[p]().replace(cfg[p],M[mouths[i]]);
 const s=svg(inner);fs.writeFileSync(`pack/talk/${p}_${i}.svg`,s);
 const pg=await b.newPage({viewport:{width:600,height:660},deviceScaleFactor:1});
 await pg.setContent(`<body style="margin:0;background:transparent">${s}</body>`);
 await pg.screenshot({path:`pack/talk/${p}_${i}.png`,omitBackground:true});await pg.close();}
await b.close();})();
