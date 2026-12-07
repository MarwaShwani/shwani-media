// Renders the film layer by layer (bg, ali, zai, fx, ui) into frames/<layer>/NNNNN.png
// usage: node render.js <worker> <workers>
const {chromium}=require('playwright');const path=require('path');const fs=require('fs');
const FPS=30, LAYERS=['bg','ali','zai','fx','ui'];
(async()=>{const [w,n]=process.argv.slice(2).map(Number);
 const b=await chromium.launch();const pg=await b.newPage({viewport:{width:1080,height:1920}});
 await pg.goto('file://'+path.join(__dirname,'film.html'));await pg.evaluate('document.fonts.ready');
 const total=await pg.evaluate('TOTAL');const N=Math.ceil(total*FPS);
 for(const L of LAYERS)fs.mkdirSync(path.join(__dirname,'frames',L),{recursive:true});
 const per=Math.ceil(N/n);
 for(let f=w*per;f<Math.min(N,(w+1)*per);f++){
  await pg.evaluate(`render(${f/FPS})`);
  for(const L of LAYERS){
   await pg.evaluate(`document.body.className='only-${L}'`);
   const name=String(f).padStart(5,'0');
   if(L==='bg')await pg.screenshot({path:path.join(__dirname,'frames',L,name+'.jpg'),type:'jpeg',quality:94});
   else await pg.screenshot({path:path.join(__dirname,'frames',L,name+'.png'),omitBackground:true});
  }
  if(f%100===0)console.log(w,f,'/',N);
 }
 await b.close();})();
