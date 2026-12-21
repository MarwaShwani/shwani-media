// node cover.js out.png  ← غلاف الريل بلون صف 145–147 (أزرق رمادي)
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+__dirname+'/film.html?g');await p.evaluate(()=>Promise.all([document.fonts.load('700 40px Al','شواني'),document.fonts.load('700 40px Al','abc')]));
await p.evaluate(()=>{const cream='#F2E9D8';render(40.4);const s=document.querySelector('#s');for(const i of['#vig','#grain'])document.querySelector(i).remove();document.body.style.background='#59718a';
const d=s.querySelector('defs').outerHTML,body=[...s.children].filter(e=>e.tagName!='defs').map(e=>e.outerHTML).join('');
let logo=LOGO.replaceAll(C.char,cream);
s.innerHTML=d+`<g transform="translate(540 1030) scale(.86) translate(-540 -1030)"><ellipse cx="540" cy="1080" rx="520" ry="360" fill="${cream}" opacity=".16"/><g style="clip-path:polygon(0 620px,1080px 620px,1080px 1920px,0 1920px)">${body}</g></g><g transform="translate(205 1445) scale(.31) translate(-540 -900)">${logo}</g>`;
const t=document.querySelector('#tx');t.style.cssText='top:310px;left:72px;right:72px;color:'+cream;t.innerHTML=`<div dir=rtl style="font-size:104px;line-height:1.4">الترند<br>على طريقة شْواني</div>`;
document.body.insertAdjacentHTML('beforeend',`<div dir=ltr style="position:absolute;right:72px;top:1422px;font-size:30px;color:${cream}">@shwanicompany</div>`)});
await p.screenshot({path:process.argv[2]});await b.close()})()
