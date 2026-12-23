// node shoot.js frames 0 1 ... | node shoot.js range <worker> <workers> <outdir>
const {chromium}=require('playwright'),fs=require('fs');(async()=>{const b=await chromium.launch({args:['--allow-file-access-from-files']}),p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto('file://'+__dirname+(/(2|t)$/.test(process.env.G||'')?'/film2.html':'/film.html')+(process.env.G?'?'+process.env.G:''));await p.evaluate(()=>Promise.all([document.fonts.load('700 40px Al','شواني'),document.fonts.load('700 40px Al','ێۆڕڵە'),document.fonts.load('700 40px Al','abc')]));
const ok=await p.evaluate(()=>[...document.fonts].filter(f=>f.status=='loaded').length);if(ok<2){console.log('Alexandria missing');process.exit(1)}
await p.evaluate(()=>window.ready);const [m,...a]=process.argv.slice(2);if(m=='frames'){for(const t of a.slice(1)){await p.evaluate(t=>render(t),+t);await p.screenshot({path:`${a[0]}/t${t}.png`})}}
else{const N=await p.evaluate(()=>Math.floor(D.total*30));for(let i=+a[0];i<N;i+=+a[1]){await p.evaluate(t=>render(t),i/30);await p.screenshot({path:`${a[2]}/${String(i).padStart(5,'0')}.jpg`,type:'jpeg',quality:94})}}
await b.close()})()
