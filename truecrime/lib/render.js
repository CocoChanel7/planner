const {chromium}=require('playwright'),fs=require('fs'),{spawn}=require('child_process'),http=require('http'),path=require('path');
(async()=>{const [,,mode,a,b]=process.argv,TL=JSON.parse(fs.readFileSync('timeline.json'));
const br=await chromium.launch({args:['--allow-file-access-from-files','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']}),p=await br.newPage();p.on('pageerror',e=>{console.error(e);process.exit(1)});await p.goto('file://'+__dirname+'/index.html');
await p.evaluate(async tl=>{TL=tl;await document.fonts.load('50px Anton');await document.fonts.load('50px Elite')},TL);
const fr=(T,q=.93)=>p.evaluate(([T,q])=>{render(T);return cv.toDataURL('image/jpeg',q).split(',')[1]},[T,q]).then(s=>Buffer.from(s,'base64'));
if(mode=='test'){for(const s of TL.scenes){const fs2=(a?+a:.65);fs.writeFileSync(`t_${String(TL.scenes.indexOf(s)).padStart(2,'0')}.jpg`,await fr(s.t0+(s.t1-s.t0)*fs2))}}
else{const N=Math.round(TL.dur*24),i0=Math.floor(N*a/b),i1=Math.floor(N*(+a+1)/b);const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate','24','-c:v','mjpeg','-i','-','-c:v','libx264','-preset','veryfast','-threads','1','-crf','20','-maxrate','9M','-bufsize','16M','-pix_fmt','yuv420p',`part${a}.mp4`],{stdio:['pipe','inherit','inherit']});
for(let i=i0;i<i1;i++){if(!ff.stdin.write(await fr(i/24)))await new Promise(r=>ff.stdin.once('drain',r))}ff.stdin.end();await new Promise(r=>ff.on('close',r))}
await br.close()})()
