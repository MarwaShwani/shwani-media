// Quick stills: node preview.js out.png 1.0 5.0 ...
const {chromium}=require('playwright');const path=require('path');const {execFileSync}=require('child_process');
(async()=>{const [out,...ts]=process.argv.slice(2);
 const b=await chromium.launch();const pg=await b.newPage({viewport:{width:1080,height:1920}});
 await pg.goto('file://'+path.join(__dirname,'film.html'));await pg.evaluate('document.fonts.ready');
 console.log('total',await pg.evaluate('TOTAL'));const files=[];
 for(const t of ts){await pg.evaluate(`render(${t})`);const f=`/tmp/_pv_${t}.png`;await pg.screenshot({path:f});files.push(f)}
 await b.close();
 const args=[];files.forEach(f=>args.push('-i',f));
 execFileSync('ffmpeg',['-v','error','-y',...args,'-filter_complex',files.map((_,i)=>`[${i}]scale=360:640[s${i}]`).join(';')+';'+files.map((_,i)=>`[s${i}]`).join('')+`hstack=${files.length}`,out]);
})();
