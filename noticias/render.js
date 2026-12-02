// Uso: node render.js workdir [stills t1 t2 ...]
const {chromium}=require('playwright');const {spawn}=require('child_process');const fs=require('fs');
const W=process.argv[2];
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+fs.realpathSync(W)+'/index.html');await p.waitForTimeout(800);
const dim=await p.evaluate(()=>[document.body.offsetWidth,document.body.offsetHeight]);if(dim[0]!==1080||dim[1]!==1920){await p.setViewportSize({width:dim[0],height:dim[1]});await p.waitForTimeout(300);}
if(process.argv[3]==='stills'){for(const t of process.argv.slice(4).map(Number)){await p.evaluate(t=>renderAt(t),t);await p.screenshot({path:`${W}/still_${t}.jpg`,type:'jpeg',quality:85})}}
else{const tot=await p.evaluate(()=>TOTAL);const n=Math.ceil(tot*30);
 const ff=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p',W+'/video_tmp.mp4'],{stdio:['pipe','inherit','inherit']});
 for(let k=0;k<n;k++){await p.evaluate(t=>renderAt(t),k/30);const buf=await p.screenshot({type:'jpeg',quality:92});if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));if(k%600==0)console.log(k,'/',n)}
 ff.stdin.end();await new Promise(r=>ff.on('close',c=>{if(c===0)fs.renameSync(W+'/video_tmp.mp4',W+'/video.mp4');else process.exitCode=1;r()}));}
await b.close()})();
