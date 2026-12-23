// نسخة صور جيميناي: 13 رسمة ثابتة (gemini/s0..s12) نحرّكها هنا فقط: كاميرا، رأس ويدان على الإيقاع، شفاه، إضاءة
const GW=1024,gl=$('#gl').getContext('webgl',{preserveDrawingBuffer:true,premultipliedAlpha:true}),NP=8;
const FS=`precision highp float;varying vec2 v;uniform sampler2D A,B;uniform float mx,t,al;uniform vec4 cam;uniform vec4 P[${NP}];uniform vec4 Q[${NP}];uniform vec4 L[3];
float h(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5);}float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+1.),f.x),f.y);}
void main(){vec2 s=v*1024.;vec2 q=s-512.;float cr=cos(cam.w),sr=sin(cam.w);q=mat2(cr,-sr,sr,cr)*q;vec2 p=q/cam.z+cam.xy;vec2 d=vec2(0.);
for(int i=0;i<${NP};i++){vec2 e=(p-P[i].xy)/P[i].zw;float w=exp(-pow(dot(e,e),1.6)*.9);vec2 o=p-P[i].xy;float c=cos(Q[i].z),z=sin(Q[i].z);d+=w*(Q[i].xy+(mat2(c,z,-z,c)*o-o)+o*Q[i].w);}
p-=d;vec2 u=clamp(p/1024.,.002,.998);vec3 k=mix(texture2D(A,u).rgb,texture2D(B,u).rgb,mx);
for(int i=0;i<3;i++){float g=exp(-dot(p-L[i].xy,p-L[i].xy)/(L[i].z*L[i].z));k+=vec3(1.,.72,.34)*g*L[i].w;}
vec2 b=abs(s-512.)-vec2(330.);float e=length(max(b,0.))-150.+(n(s*.022)-.5)*46.+(n(s*.07)-.5)*16.;float a=(1.-smoothstep(-9.,9.,e))*al;gl_FragColor=vec4(min(k,1.)*a,a);}`;
const sh=(ty,src)=>{let o=gl.createShader(ty);gl.shaderSource(o,src);gl.compileShader(o);if(!gl.getShaderParameter(o,gl.COMPILE_STATUS))throw Error(gl.getShaderInfoLog(o));return o};
const pr=gl.createProgram();gl.attachShader(pr,sh(gl.VERTEX_SHADER,'attribute vec2 a;varying vec2 v;void main(){v=vec2(a.x*.5+.5,.5-a.y*.5);gl_Position=vec4(a,0,1);}'));gl.attachShader(pr,sh(gl.FRAGMENT_SHADER,FS));gl.linkProgram(pr);gl.useProgram(pr);
gl.bindBuffer(gl.ARRAY_BUFFER,gl.createBuffer());gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,1,-1,-1,1,1,1]),gl.STATIC_DRAW);gl.enableVertexAttribArray(0);gl.bindAttribLocation(pr,0,'a');gl.vertexAttribPointer(gl.getAttribLocation(pr,'a'),2,gl.FLOAT,false,0,0);
const U=k=>gl.getUniformLocation(pr,k),TX=[];gl.uniform1i(U('B'),1);
window.ready=Promise.all([...Array(13)].map(async(_,i)=>{let m=new Image;m.src=`gemini/s${i}.jpg`;await m.decode();let x=TX[i]=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,x);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGB,gl.RGB,gl.UNSIGNED_BYTE,m);for(const[a,b]of[[gl.TEXTURE_MIN_FILTER,gl.LINEAR],[gl.TEXTURE_MAG_FILTER,gl.LINEAR],[gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE],[gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE]])gl.texParameteri(gl.TEXTURE_2D,a,b)}));
// كل نقطة تحريك: [س، ص، نصف العرض، نصف الارتفاع، إزاحة س، إزاحة ص، دوران، تكبير]
const bt=t=>t/BEAT,hit=t=>Math.exp(-((t%BEAT)/BEAT)*5),sw=(t,k=1,f=0)=>S(bt(t)*PI*k+f),nod=(x,y,t,a=1,r=135)=>[x,y,r,r*1.12,sw(t)*7*a,(hit(t)*11-4)*a,sw(t)*.045*a,0];
const cat=t=>[930,640,95,60,0,0,0,S(t*2.4)*.035],LA=[270,370,150],LB2=[22,690,120],fl=(l,t,a=.16)=>[...l,a+.05*S(t*9)+.04*S(t*23)];
const I={
0:t=>({p:[nod(472,415,t,.8),[720,655,60,60,S(t*2)*10,S(t*2.6)*12,S(t*2)*.2,0],[632,755,65,60,S(t*2.2+2)*9,S(t*2.4+1)*12,S(t*1.8)*.18,0],[95,590,45,60,S(t*3)*6,0,0,0],cat(t)],l:[fl(LA,t),[800,232,70,.12]]}),
1:t=>({p:[nod(470,415,t,.8),[740,690,50,50,0,0,S(t*3)*.12,0],[555,240,45,80,0,0,S(t*2)*.09,0],[590,440,90,60,S(t*2.4)*5,0,0,0]],l:[fl([555,240,70],t)]}),
2:t=>({p:[nod(472,410,t,1.3),...[[318,200,85],[505,170,75],[225,290,75],[260,460,65],[635,265,65],[165,370,85]].map(([x,y,r],i)=>[x,y,r,r,S(t*2.6+i*1.1)*15,Math.cos(t*2.6+i*1.1)*15,S(t*3+i)*.22,0]),[215,600,80,70,S(t*2.5)*13,S(t*3)*11,S(t*2)*.16,0]],l:[fl([505,170,120],t,.2),fl([225,290,120],t+1,.2),fl([635,265,110],t+2,.18)]}),
3:t=>({p:[nod(472,410,t),[540,590,75,70,0,-hit(t)*6,sw(t)*.03,0],[660,370,60,45,S(t*2)*6,S(t*3)*9,0,0],[640,452,65,40,S(t*2+1)*6,S(t*3+1)*9,0,0],[728,412,50,40,S(t*2+2)*6,S(t*3+2)*9,0,0],[95,590,45,60,S(t*3)*6,0,0,0],cat(t)],l:[fl(LA,t),fl([540,560,130],t,.12)]}),
4:t=>({p:[nod(472,412,t),nod(692,375,t+BEAT,1),[600,565,85,80,0,sw(t)*5,sw(t)*.03,0],cat(t)],l:[fl(LA,t)]}),
5:t=>({p:[nod(742,365,t,1),[530,610,95,70,0,sw(t,2)*9,-sw(t,2)*.07,0],[915,645,80,70,0,sw(t,2)*9,sw(t,2)*.07,0],[235,590,120,90,0,0,0,hit(t)*.02]],l:[fl([235,560,140],t,.12)]}),
6:t=>({p:[[490,700,190,330,0,-Math.abs(sw(t))*34+12,0,0],[360,480,75,80,-4,-hit(t)*14,sw(t,2)*.16,0],[610,470,75,80,4,-hit(t)*14,-sw(t,2)*.16,0],[72,400,50,75,0,0,S(t*2)*.08,0]],l:[fl([72,400,70],t),fl([200,410,90],t+1,.12),fl([340,430,80],t+2,.12)]}),
7:t=>({p:[nod(415,392,t),nod(635,382,t+BEAT),[512,190,95,110,0,S(t*3)*9,S(t*2)*.05,hit(t)*.07],cat(t)],l:[fl([512,180,150],t,.24),fl(LA,t)]}),
8:t=>({p:[nod(425,385,t),[385,575,80,70,sw(t,2)*8,-hit(t)*10,sw(t,2)*.09,0],[95,590,45,60,S(t*3)*6,0,0,0]],l:[fl(LB2,t)]}),
10:t=>({p:[nod(425,385,t),[268,455,70,85,sw(t)*10,-hit(t)*8,sw(t)*.13,0],[95,590,45,60,S(t*3)*6,0,0,0]],l:[fl(LB2,t)]}),
12:t=>({p:[nod(425,385,t,1.2),nod(720,392,t+BEAT,1.2),[228,365,85,95,sw(t)*14,-hit(t)*10,sw(t)*.16,0],[575,370,60,80,sw(t)*8,-hit(t)*8,sw(t)*.1,0],[890,365,80,95,sw(t)*14,-hit(t)*10,sw(t)*.16,0],[340,200,150,70,0,S(t*3)*10,0,0],[790,215,150,90,0,S(t*3+2)*10,0,0]],l:[fl(LB2,t)]})};
// draw: يرسم الصورة n بكاميرا (مركز، تكبير، دوران) ويرجع تحويل SVG المطابق لإضافة كتابة فوقها
function draw(n,t,{x=512,y=512,z=1.04,r=0,mx=0,al=1}={}){let o=I[n==9?8:n==11?10:n](t),B=n==8?9:n==10?11:n,h=512/z;z*=1+.012*hit(t);x=cl(x,h,GW-h);y=cl(y,h,GW-h);
 gl.viewport(0,0,1080,1080);gl.clearColor(0,0,0,0);gl.clear(gl.COLOR_BUFFER_BIT);gl.activeTexture(gl.TEXTURE1);gl.bindTexture(gl.TEXTURE_2D,TX[n]);gl.activeTexture(gl.TEXTURE0);gl.bindTexture(gl.TEXTURE_2D,TX[B]);
 gl.uniform1f(U('mx'),mx);gl.uniform1f(U('al'),al);gl.uniform4f(U('cam'),x,y,z,r);let P=[],Q=[],Z=[];for(let i=0;i<NP;i++){let a=o.p[i]||[-9e3,-9e3,1,1,0,0,0,0];P.push(...a.slice(0,4));Q.push(...a.slice(4))}for(let i=0;i<3;i++)Z.push(...(o.l[i]||[-9e3,-9e3,1,0]));
 gl.uniform4fv(U('P[0]'),P);gl.uniform4fv(U('Q[0]'),Q);gl.uniform4fv(U('L[0]'),Z);gl.drawArrays(gl.TRIANGLE_STRIP,0,4);let k=1000/1024;return `translate(540 1060) scale(${k*z}) rotate(${r*180/PI}) translate(${-x} ${-y})`}
const FACE=[[472,420],[470,425],[472,420],[560,440],[580,420],[742,400],[490,520],[525,360]],WIDE=[[512,560],[430,480],[472,430],[540,500],[560,520],[480,520],[430,460],[512,430]];
const mouth=t=>{let i=Math.round(t*30),e=D.env;return((e[i-1]||0)+(e[i]||0)+(e[i+1]||0))/3>.27?1:0};
const sign=(m,k)=>g(m,`<text transform="matrix(1 .19 0 1 249 158)" font-family="Al" font-weight="700" font-size="${D.k?66:78}" text-anchor="middle" fill="#fbe9c0" stroke="#4a2a14" stroke-width="7" paint-order="stroke" opacity="${k}">${T.shop}</text>`);
const conf=(t,u)=>[...Array(26)].map((_,i)=>{let a=(u*1.1+rnd(i))%1;return g(`translate(${110+rnd(i+5)*860} ${590+a*820}) rotate(${a*500+i*40})`,r(-10,-6,20,12,2,[C.terra,C.must,C.rose,C.teal][i%4],''),`opacity="${1-a*a}"`)}).join('');
function singer(who,t,z=1.12,y=520){let q=who=='R'?10:8;draw(q,t,{x:440+sw(t,.5)*14,y,z,mx:spk(t)&&spk(t).who==who?mouth(t):0,r:sw(t,.5)*.008});return ''}
const thumb=[[0,640,770,300],[1,250,230,330],[2,470,330,330],[3,590,470,280],[6,480,430,380]];
window.render=t=>{let l=spk(t),s='',tx='',CD=D.cards,al=1,ci=CD.findLastIndex((a,i)=>t>=(i?a.t0:a.ta));
 if(t<CD[0].ta){let A1=D.lines.find(a=>a.kind=='a'),who=(t>=A1.t-.05&&t<A1.words.at(-1)[2]+.06)?'R':'A',q=D.lines.filter(a=>a.t-.05<=t).at(-1)||D.lines[0];singer(who,t,who=='R'?1.2:1.12);tx=words(q,t)}
 else if(t<D.ok-.06){let a=CD[ci],s0=ci?a.t0:a.ta,e=CD[ci+1]?CD[ci+1].t0:D.ok-.06,u=cl((t-s0)/(e-s0)),j=ez((t-a.ta)*6),V2=[[0,600,640,1.25,1.5],[2,472,300,1.2,1.05],[3,600,480,1.2,1.5],[1,300,330,1.5,1.25],[4,600,430,1.3,1.5],[6,430,420,1.05,1.3]][a.v];
  let m=draw(V2[0],t,{x:V2[1],y:V2[2],z:V2[3]+(V2[4]-V2[3])*j+.03*u,r:(1-ez((t-s0)*6))*.04});if(V2[0]==6)s+=sign(m,1)+conf(t,u);
  tx=`<div class=en dir=ltr>${a.en}</div>`+(t>=a.ta-.03?`<div class=ir dir=rtl style="transform:scale(${.7+.3*pop((t-a.ta+.03)*7)})">${a.ir}</div>`:'')}
 else if(t<D.rb-.08){let q=D.lines.filter(a=>a.who=='A'&&a.t>=D.ok-.01&&a.t-.12<=t).at(-1)||D.lines.find(a=>a.t>=D.ok-.01),i=D.lines.filter(a=>a.kind=='story').indexOf(q);singer('A',t,i%2?1.28:1.14,i%2?470:510);
  if(i>=0){let u=t-q.t,k=pop((u-.3)*4),b=thumb[i],R=138,z=2*R/b[3];if(k>0)s+=`<clipPath id="cp"><circle r="${R}"/></clipPath>`+g(`translate(845 ${735+S(t*3)*7}) scale(${k}) rotate(${S(t*2)*2})`,`<circle r="${R+11}" fill="${C.cream}" stroke="${C.ink}" stroke-width="5"/><g clip-path="url(#cp)"><image href="gemini/s${b[0]}.jpg" width="1024" height="1024" transform="scale(${z*(1+.06*u)}) translate(${-b[1]} ${-b[2]})"/></g>`)+(u>.4?c(706,860,15,C.cream)+c(676,890,9,C.cream):'')}tx=words(q,t)}
 else if(t<D.lb){let X=D.lines.filter(a=>(a.kind=='rap'||a.kind=='chant')&&t>=a.t-.08),q=X.at(-1)||D.lines.find(a=>a.kind=='rap');
  if(q.kind=='rap'){let i=q.i,nx=D.lines.find(a=>a.t>q.t&&(a.kind=='rap'||a.kind=='chant')),s0=q.t-.08,e=nx?nx.t-.08:D.lb,u=cl((t-s0)/(e-s0)),half=q.words[i==7?"findLastIndex":"findIndex"](w=>/[،؟:]$/.test(w[0])),ln=q.words,cut=ln[(i==5?2:half<0?0:half)+1][1]-.04,b2=t>=cut,w=WIDE[i],f=FACE[i],j=(1-ez((t-(b2?cut:s0))*7));
   // نصف الجملة الأول المشهد كاملاً، والثاني لقطة أقرب على الضربة
   let re=t>=D.re-.1;let m=draw(i,t,b2?{x:f[0],y:f[1]+20,z:1.42+.1*u-.16*j,r:(i%2?-1:1)*(.012+.03*j)}:{x:w[0]+(i%2?-1:1)*j*60,y:w[1],z:1.03+.08*u+.12*j,r:(i%2?1:-1)*.035*j});
   if(i==6)s+=(b2?'':sign(m,1))+conf(t,u);if(i==4)s+=sparks(t,540,820,330,6);
   let h7=half+1;tx=(i==7&&q.words.length>5?`<div style="font-size:${D.k?58:66}px;white-space:nowrap;line-height:1.6">${words({...q,words:q.words.slice(0,h7)},t)}<br>${words({...q,words:q.words.slice(h7)},t)}</div>`.replace(/<\/div><br>/,'</div>'):words(q,t))+`<div class=sub dir=ltr>${EN[i]}</div>`}
  else{let n=0;for(let k=X.length-1;k>=0&&X[k].kind=='chant';k--)n++;let lt=t-q.t+.03;draw(12,t,{x:530,y:470,z:1.02+.05*n+.05*Math.exp(-lt/.12),r:S(t*30)*.014*Math.exp(-lt/.2)});s+=notes(t,540,1010,10+n*4);
   tx=`<div dir=rtl style="color:${HI};font-size:${112+n*16}px;line-height:1.35;transform:scale(${.7+.3*pop(lt*6)})">${T.ch}</div>`}}
 else{let q=t-D.lb;al=1-ez(q*3);draw(12,D.lb,{x:530,y:470,z:1.2,al});s+=g(`translate(540 900) scale(${.6+.4*pop(q*2.4)}) translate(-540 -900)`,LOGO,`opacity="${ez(q*3)}"`);if(q>.4)tx=`<div style="position:absolute;top:800px;left:0;right:0;opacity:${ez((q-.4)*4)}"><div dir=rtl style="font-size:62px">${T.cta}</div><div dir=ltr style="font-size:44px;color:${HI};margin-top:14px">@shwanicompany</div></div>`}
 $('#s').innerHTML=defs(1)+s;$('#tx').innerHTML=tx};
