// node shoot3.js frames <dir> t0 t1 ... | range <w> <W> <dir> | cover <out.png>   ← الريل الثالث «عربي لو كوردي؟» (يستعمل مشاهد film.html للنسختين)
const {chromium}=require('playwright'),{segs,total}=require('./segs-m.json');
const at=t=>{let a=0;for(const s of segs){if(t<a+s[2]||s==segs.at(-1))return[s[0],s[1]+t-a,t-a];a+=s[2]}};
(async()=>{const b=await chromium.launch({args:['--allow-file-access-from-files']}),P={};
const css='position:absolute;left:0;right:0;top:1418px;display:flex;justify-content:center;font-size:36px;line-height:64px';
for(const v of['l','kl']){const p=P[v]=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log('ERR',e.message));await p.goto('file://'+__dirname+'/film.html?'+v);
await p.evaluate(()=>Promise.all([document.fonts.load('700 40px Al','شواني'),document.fonts.load('700 40px Al','ێۆڕڵە'),document.fonts.load('700 40px Al','abc')]));
if(await p.evaluate(()=>[...document.fonts].filter(f=>f.status=='loaded').length)<2){console.log('Alexandria missing');process.exit(1)}
await p.evaluate(([v,css])=>{const pill=(s,on)=>`<span style="width:190px;text-align:center;border-radius:32px;${on?'background:#E07A47;color:#202126':'color:#F2E9D8;opacity:.6'}">${s}</span>`;
document.body.insertAdjacentHTML('beforeend',`<div id=pl dir=rtl style="${css};font-family:Al;font-weight:700"><div style="display:flex;padding:6px;border-radius:40px;background:#202126">${pill('عربي',v=='l')}${pill('کوردی',v=='kl')}</div></div><div id=fin dir=rtl style="position:absolute;left:60px;right:60px;top:730px;text-align:center;font-family:Al;font-weight:700;color:#F2E9D8;display:none"></div>`)},[v,css]);}
// بطاقة القفلة: سؤال التعليقات بالعربي والكوردي فوق الشعار
const END=u=>{const e=x=>{x=Math.max(0,Math.min(1,x));return 1-(1-x)**3},f=document.querySelector('#fin');document.querySelector('#pl').style.display='none';document.querySelector('#tx').innerHTML='';f.style.display='block';
document.querySelector('#s').innerHTML=defs(1)+g('translate(0 -420)',LOGO,`opacity="${e(u*3)}"`);
const row=(s,d,st)=>`<div style="opacity:${e((u-d)*4)};transform:translateY(${(1-e((u-d)*4))*30}px);${st}">${s}</div>`;
f.innerHTML=row('عربي لو کوردی؟',.25,'font-size:112px;line-height:1.5;color:#FFD466')+row('اكتب بالتعليقات: يا نسخة عجبتك؟',.6,'font-size:50px;line-height:1.6;margin-top:36px')+row('کام وەشانت بەدڵ بوو؟ لە کۆمێنت بینووسە',.9,'font-size:44px;line-height:1.7;margin-top:14px')+row('<span dir=ltr>@shwanicompany</span>',1.2,'font-size:40px;margin-top:50px')};
const shot=async(t,o)=>{const[v,s,u]=at(t),p=P[v=='l'?'l':'kl'];if(v=='end')await p.evaluate(`(${END})(${u})`);else await p.evaluate(s=>{document.querySelector('#fin').style.display='none';document.querySelector('#pl').style.display='flex';render(s)},s);await p.screenshot(o)};
const[m,...a]=process.argv.slice(2);
if(m=='frames')for(const t of a.slice(1))await shot(+t,{path:`${a[0]}/m${t}.png`});
else if(m=='range'){const N=Math.floor(total*30);for(let i=+a[0];i<N;i+=+a[1])await shot(i/30,{path:`${a[2]}/${String(i).padStart(5,'0')}.jpg`,type:'jpeg',quality:94})}
else{const p=P.kl;await p.evaluate(()=>{render(43.55);const cream='#F2E9D8';for(const i of['#vig','#grain','#pl'])document.querySelector(i)?.remove();document.body.style.background='#59718a';const s=document.querySelector('#s'),d=s.querySelector('defs').outerHTML;
const say=(x,y,w,f,c0,c1,rot)=>g(`translate(${x} ${y}) rotate(${rot})`,p(`M${-w/2+28} -62H${w/2-28}Q${w/2} -62 ${w/2} -34V34Q${w/2} 62 ${w/2-28} 62H26L0 98L-26 62H${-w/2+28}Q${-w/2} 62 ${-w/2} 34V-34Q${-w/2} -62 ${-w/2+28} -62Z`,f)+txt(0,20,c0,60,c1));
s.innerHTML=d+`<ellipse cx="540" cy="1075" rx="450" ry="320" fill="${cream}" opacity=".16"/>`+g('translate(540 1200) scale(.86) translate(-540 -1270)',bench(540,1270,840)+owner({t:.4,x:340,y:1270,s:1.02,m:.7,L:[-120,-130],R:[96,-150]})+staff({t:.4,x:740,y:1270,s:1.02,m:.7,L:[-96,-150],R:[120,-130]})+mic(540,1382,330))+say(255,715,230,'#D4A72C','عربي','#202126',-5)+say(825,715,250,'#E07A47','کوردی','#202126',5)+g('translate(205 1445) scale(.31) translate(-540 -900)',LOGO.replaceAll(C.char,cream));
const t=document.querySelector('#tx');t.style.cssText='top:310px;left:72px;right:72px;color:'+cream;t.innerHTML='<div dir=rtl style="font-size:104px;line-height:1.4">راب واحد<br>بلغتين</div>';
document.body.insertAdjacentHTML('beforeend',`<div dir=ltr style="position:absolute;right:72px;top:1422px;font-size:30px;font-family:Al;font-weight:700;color:${cream}">@shwanicompany</div>`)});await p.screenshot({path:a[0]})}
await b.close()})()
