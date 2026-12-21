"""راب شواني: يركّب الأصوات على إيقاع 84 نبضة ويؤلف الموسيقى (كلها مولّدة هنا، بلا حقوق لأحد)."""
import sys, json, subprocess, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, fftconvolve
SR=44100; KU='k' in sys.argv; BPM=78 if KU else 84; B=60/BPM; BAR=4*B; G='g' in sys.argv or KU      # python3 audio.py k ← نسخة الراب السوراني، python3 audio.py g ← النسخة القصيرة حسب مراجعة جيميناي
RB,CB=(5,13) if G else (13,21); LB=14.5 if G else 23.; TOTAL=round(LB*BAR+4.3,1); X='-k' if KU else '-g' if G else ''
N=int(TOTAL*SR); rng=np.random.default_rng(7)
def load(n):
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'vo-src/{n}.mp3','-ac','1','-ar',str(SR),f'/tmp/{n}.wav'],check=True)
    return sf.read(f'/tmp/{n}.wav')[0]
SRC={n:load(n) for n in('en','ir','rap1','rap2','rap3','own1','own2','emp1','emp2')+(('ken1','kir1','krap1','krap2','krap3') if KU else ())}
TT=json.load(open('vo-src/words.json'))   # توقيت كلمات التسجيلات الجديدة
def tighten(k,keep=.07):         # السوراني أطول مقاطعاً: نقصّر سكتات الفواصل داخل الجملة بدل تسريع الكلام
    x=SRC[k]; n=int(.01*SR); q=np.array([np.sqrt((x[i:i+n]**2).mean()) for i in range(0,len(x)-n,n)])<.006; cuts=[]; w=TT[k]
    for a,c in zip(w,w[1:]):
        if a[0][-1] not in '،؟:': continue
        i=int(a[2]*100)-12; e=int(c[1]*100)+6; run=best=0
        for j in range(i,e):
            run=run+1 if q[j] else 0
            if run>best: best,z=run,j+1
        if best*.01>keep+.02: cuts.append(((z-best)*.01+keep/2,z*.01-keep/2))
    f=lambda t:t-sum(max(0,min(t,b)-a) for a,b in cuts)
    out=[];p=0
    for a,b in cuts: out.append(fade(x[int(p*SR):int(a*SR)],.002,.004)); p=b
    SRC[k]=np.concatenate(out+[x[int(p*SR):]]); TT[k]=[[n,f(a),f(c)] for n,a,c in w]; print(k,'سكتات مقصّرة',len(cuts),round(sum(b-a for a,b in cuts),2))
def bp(x,lo=None,hi=None,o=2):
    if lo: x=sosfilt(butter(o,lo,'hp',fs=SR,output='sos'),x)
    if hi: x=sosfilt(butter(o,hi,'lp',fs=SR,output='sos'),x)
    return x
def stretch(x,r):               # r = نسبة الطول الجديد
    if abs(r-1)<.012: return x
    sf.write(f'/tmp/i{X}.wav',x,SR)
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'/tmp/i{X}.wav','-af',f'rubberband=tempo={1/r}:formant=preserved:pitchq=quality',f'/tmp/o{X}.wav'],check=True)
    return sf.read(f'/tmp/o{X}.wav')[0]
def fade(x,a=.006,b=.03):
    x=x.copy();a=int(a*SR);b=int(b*SR);x[:a]*=np.linspace(0,1,a);x[-b:]*=np.linspace(1,0,b);return x
if KU: [tighten(k) for k in('krap1','krap2','krap3')]
vox=np.zeros(N); W=[]; SPAN=[]   # W: توقيت كل كلمة على الشاشة، SPAN: مدى كل جملة
def put(buf,x,t,g=1):
    i=int(t*SR)
    if i<0: x=x[-i:]; i=0
    e=min(N,i+len(x))
    if e>i: buf[i:e]+=g*x[:e-i]
def rms(x):
    x=x[np.abs(x)>.012]; return np.sqrt((x**2).mean()) if len(x)>200 else 0
def level(y,ws):                 # يوازن كل كلمة على حدة: الهادئة ترتفع والعالية تنزل
    R=[rms(y[max(0,int(a*SR)):int(c*SR)]) for a,c in ws]; g=[np.clip((.13/r)**.95,.4,5) if r else 1 for r in R]
    xs=[p for a,c in ws for p in(a,max(a+.01,c-.04))]; k=int(.05*SR); G=np.interp(np.arange(len(y))/SR,xs,np.repeat(g,2))
    return y*np.convolve(np.pad(G,k,'edge'),np.ones(k)/k,'same')[k:-k]
def line(src,who,kind,words,t,end,anchor=None,at=None,pre=.05,squeeze=1,lo=.9):
    """words=[(نص,بداية,نهاية)]؛ anchor رقم الكلمة التي يجب أن تقع على اللحظة at. الجملة كلها تتمدد بنسبة واحدة فلا يتغير نطقها فجأة"""
    # توقيت المولّد يتأخر 0.15–0.3 ثانية عن أول حرف بعد السكتة، فنرجع لبداية الصوت الحقيقية حتى لا يُقص الحرف الأول
    x=SRC[src]; h=int(.01*SR); e=lambda q:np.sqrt((x[max(0,int(q*SR)):max(0,int(q*SR))+h]**2).mean()) if 0<q<len(x)/SR-.02 else 0
    w0=words[0][1]; lim=max(0,w0-.42)
    while w0>lim and max(e(w0-.01),e(w0-.02),e(w0-.03))>.004: w0-=.01
    words=[(words[0][0],w0,max(words[0][2],w0+.12))]+words[1:]; pre=.02; s=max(w0-pre,0); r=squeeze
    lim=end+(0 if src in('en','ir','ken1','kir1') else .2)
    while end<lim and e(end)>.006: end+=.01
    if 'rap' in src and end>=lim-.001 and lim>words[-1][2]+.1:                  # ماكو سكتة: نقص عند أهدأ نقطة حتى لا تدخل بداية الجملة التالية
        end=min(np.arange(words[-1][2]+.02,lim,.01),key=e)
    if anchor is not None: r=float(np.clip((at-t)/(words[anchor][1]-w0),lo,1.02 if KU else 1.12)); t=at-(words[anchor][1]-w0)*r
    y=stretch(x[int(s*SR):int(end*SR)],r); f=lambda q:(q-s)*r
    y=fade(level(y,[(f(a),f(c)) for _,a,c in words]),.004,.04); t0=t-(w0-s)*r; put(vox,y,t0)
    e=np.nonzero(np.abs(y)>.012)[0]; SPAN.append((kind,words[0][0],t0+e[0]/SR,t0+e[-1]/SR,round(r,2)))
    W.append(dict(who=who,kind=kind,t=round(t,3),words=[[w,round(t0+f(a),3),round(t0+f(c),3)] for w,a,c in words]))
b=lambda bar,beat=0: bar*BAR+beat*B
OWN,EMP='own2','emp1'; TAKE=['rap3','rap3','rap3','rap3','rap3','rap2','rap3','rap3']   # أفضل محاولة لكل جملة
# ---- 1) سؤال وجواب
if KU:
    E,I=TT['ken1'],TT['kir1']; Q=lambda a,z,names=None:[(n,w[1],w[2]) for n,w in zip(names or [w[0] for w in E[a:z]],E[a:z])]
    line('ken1','A','q',Q(0,4,['Kurdish','is','easy,','right?']),b(0)+.04,E[3][2]+.1)
    line('kir1','R','a',[(n,w[1],w[2]) for n,w in zip(('ئەرێ،','زۆر','ئاسانە!'),I)],b(0,2.5),I[2][2]+.05)
    line('ken1','A','q',Q(4,11,['How','do','you','say','“tomorrow”','in','Kurdish?']),b(1,.85),E[10][2]+.1)
    cards=[]
    for bar,(v,en,ir,k,q) in zip((2,3,4),((0,'Tomorrow','سبەی!',3,None),(2,'Now','ئێستا!',4,11),(5,'Done','تەواو!',5,12))):
        if q: line('ken1','A','qw',Q(q,q+1),b(bar-1,2),E[q][2]+.1)
        w=I[k]; line('kir1','R','aw',[(ir,w[1],w[2]-.1)],b(bar),w[2]+.05); cards.append(dict(v=v,en=en,ir=ir,t0=b(bar-1,2),ta=b(bar)))
    line('ken1','A','q',Q(13,17,['Okay,',"let's",'try','this!']),b(4,1.2),E[16][2])
else:
    line('en','A','q',[('Iraqi',.08,.56),('is',.64,.72),('easy,',.88,1.08),('right?',1.12,1.4)],b(0)+.06,1.62)
    line('ir','R','a',[('إي،',.213,.52),('كُلِّش',.64,1.0),('سَهِل!',1.04,1.64)],b(0,2.32),1.82)
if KU: pass
elif G:
    line('en','A','q',[('How',2.304,2.32),('do',2.4,2.44),('you',2.48,2.56),('say',2.64,2.88),('“tomorrow”',3.04,3.64),('in',3.68,3.76),('Iraqi?',3.96,4.56)],b(1,.5),4.8)
    cards=[]
    for bar,(v,en,ir,s,e,q) in zip((2,3,4),((0,'Tomorrow','باچِر!',2.096,2.78,None),(2,'Now','هَسَّه!',4.112,4.8,[('Now?',6.88,7.2),7.6]),(5,'Done','خِلَص!',6.96,7.5,[('Done?',9.696,9.84),10.2]))):
        if q: line('en','A','qw',q[:-1],b(bar-1,2),q[-1])
        line('ir','R','aw',[(ir,s,e-.16)],b(bar),e)
        cards.append(dict(v=v,en=en,ir=ir,t0=b(bar-1,2),ta=b(bar)))
    line('en','A','q',[('Okay,',10.32,10.8),("let's",10.88,11.04),('try',11.16,11.28),('this!',11.44,11.68)],b(4,1.75),12.05)
else:
    line('en','A','q',[('How',2.304,2.32),('do',2.4,2.44),('you',2.48,2.56),('say',2.64,2.88),('“tomorrow”',3.04,3.64),('in',3.68,3.76),('Iraqi?',3.96,4.56)],b(1,.5),4.8)
    QA=[('Tomorrow','باچِر!',2.096,2.78,None),('A lot','هْوايَه!',2.928,3.88,[('And…',4.96,5.76),('a',5.8,5.84),('lot?',6.0,6.32),6.7]),
    ('Now','هَسَّه!',4.112,4.8,[('Now?',6.88,7.2),7.6]),('Shop','دُكّان!',4.88,5.82,[('Shop?',7.76,8.16),8.5]),
    ('Easy','سَهلَة!',6.032,6.64,[('Easy?',8.88,9.04),9.4]),('Done','خِلَص!',6.96,7.5,[('Done?',9.696,9.84),10.2])]
    cards=[]
    for i,(en,ir,s,e,q) in enumerate(QA):
        bar=2+i
        if q: line('en','A','qw',q[:-1],b(bar-1,2 if i>1 else 1.6),q[-1])
        line('ir','R','aw',[(ir,s,e-.16)],b(bar),e)
        cards.append(dict(v=i,en=en,ir=ir,t0=b(bar-1,2) if q else b(bar-1,.5),ta=b(bar)))
    line('en','A','q',[('Okay,',10.32,10.8),("let's",10.88,11.04),('try',11.16,11.28),('this!',11.44,11.68)],b(7,1.7),12.05)
    # ---- 2) القصة بالإنكليزي
    E=[([('Every',12.16,12.4),('day',12.48,12.64),('I',12.72,12.8),('said:',12.92,13.12),('“tomorrow!”',13.36,14.08)],14.3,4),
    ([('My',14.448,14.48),('shop',14.6,14.72),('had',14.8,14.96),('no',15.04,15.12),('logo,',15.2,15.6),('just',15.68,15.76),('a',15.84,15.92),('naked',16,16.32),('door!',16.4,16.8)],17.1,8),
    ([('A',17.184,17.2),('lot',17.28,17.44),('of',17.52,17.6),('ideas,',17.68,18.16),('but',18.24,18.32),('my',18.4,18.48),('head',18.56,18.72),('was',18.84,18.96),('spinning!',19.04,19.52)],19.74,8),
    None,
    ([('Logo,',22.24,22.72),('brand,',22.8,23.28),('website…',23.56,24.24),('done!',24.4,24.79)],24.8,3)]
    for i,q in enumerate(E):
        if q: line('en','A','story',q[0],b(8+i),q[1],q[2],b(8+i,(2.4,2.75,2.75,0,2.5)[i]))
        else:                        # الجملة الجديدة: SHWANI بسكون الشين
            w=TT[OWN][:5]; line(OWN,'A','story',[(n,a,c) for n,(_,a,c) in zip(('I','messaged','SHWANI,','easy','peasy!'),w)],b(8+i,.1),w[4][2]+.1)
# ---- 3) الراب العراقي: القافية قريبة من الضربة الرابعة، وكل جملة تنتهي قبل بداية التالية
R=['كِل يُوم أَگُول باچِر، وآني تَعبان!','مَحَلّي بَلا شِعار، والباب عِريان!','هْوايَه أَفكار بْراسي، وآني حَيران!','دَزّيت لِـ شْواني هَسَّه، حْچيت اللي چان!',
'گالَوا: سَهلَة عْيوني، خَلّيك فَرحان!','شِعار، وهَوِيَّة، ومَوقِع، شُغُل فَنّان!','خِلَص! صار المَحَل أَحلى دُكّان!','لَو عِندَك فِكرَة، شْواني العِنوان!']
if KU:
    R=['هەموو ڕۆژێ ئەڵێم سبەی، هیلاک و شەکەتی ژیان!','دوکانم بێ لۆگۆیە، دەرگای ڕووت و بێ نیشان!','بیرۆکە زۆرە لە سەرمدا، ماومەتەوە حەیران!','نامەم نارد بۆ شوانی، هەموویم باس کرد بۆیان!',
    'وتیان: ئاسانە کاکە، دڵخۆش بە و شادمان!','لۆگۆ و براند و وێبسایت، کاری هونەرمەندان!','تەواو! دوکانەکەم بوو بە جوانترین دوکان!','بیرۆکەت هەیە؟ شوانی ناونیشان!']; TAKE=['krap2']*8
R=[r.split(' ') for r in R]; pos=0
for i,r in enumerate(R):
    k=TAKE[i]; w=TT[k][pos:pos+len(r)]; pos+=len(r)
    ws=[(n,a,c) for n,(_,a,c) in zip(r,w)]
    if i==3 and not KU: ws=ws[:1]+[('لِشْواني',ws[1][1],ws[2][2])]+ws[3:]      # «لِـ» مع الاسم كلمة واحدة على الشاشة
    line(k,'A','rap',ws,b(RB+i),ws[-1][2]+.09,len(ws)-1,b(RB+i,(2.4 if i==7 else 3) if KU else 2.75),lo=.88 if KU else .97 if i==3 else .9)
# ---- 4) الهتاف: صاحب المحل ثم الموظف بالتناوب، بلا صوتين فوق بعض
for i,(k,n) in enumerate(((OWN,5),(EMP,0),(OWN,7),(EMP,2))[:3 if G else 4]):
    _,a,c=[x for x in TT[k] if k==OWN or 'ʃ' in x[0]][n]
    line(k,'AR'[i%2],'chant',[('شوانی!' if KU else 'شْواني!',a,min(c,a+.8))],b(CB+i//2,2*(i%2)+.12),min(c,a+.95),pre=.13)
SPAN.sort(key=lambda q:q[2])
for p,q in zip(SPAN,SPAN[1:]+[None]): print(p[0],p[1],'%.2f–%.2f'%p[2:4],'x',p[4],'فراغ',round(q[2]-p[3],2) if q else '')
json.dump(dict(g=G,k=KU,rb=b(RB),cb=b(CB),lb=b(LB),ok=round(b(4,1.2) if KU else b(4,1.75) if G else b(7,1.7),3),bpm=BPM,total=TOTAL,lines=W,cards=cards),open(f'timing{X}.json','w'),ensure_ascii=False,indent=1)
# ---- الموسيقى
M=np.zeros(N); L=np.zeros(N); 
env=lambda n,d:np.exp(-np.arange(n)/SR/d)
def kick():
    n=int(.42*SR);t=np.arange(n)/SR;f=46+120*np.exp(-t/.028);return np.sin(2*np.pi*np.cumsum(f)/SR)*env(n,.13)+.25*rng.normal(size=n)*env(n,.002)
def clap():
    n=int(.25*SR);x=bp(rng.normal(size=n),900,7500);e=sum(np.where(np.arange(n)>=d*SR,np.exp(-(np.arange(n)/SR-d)/(.008 if d<.03 else .075)),0) for d in(0,.012,.024,.034));return .5*x*e
def hat(d=.022): n=int(.12*SR);return bp(rng.normal(size=n),7500)*env(n,d)
def dum(): n=int(.35*SR);t=np.arange(n)/SR;return np.sin(2*np.pi*np.cumsum(98+45*np.exp(-t/.02))/SR)*env(n,.09)+.06*bp(rng.normal(size=n),200,2500)*env(n,.01)
def tek(g=1): n=int(.12*SR);t=np.arange(n)/SR;return (.45*np.sin(2*np.pi*620*t)*env(n,.012)+.55*bp(rng.normal(size=n),1800,7000)*env(n,.017))*g
def pluck(m,d=.9,br=.5):         # عود: وتران متقاربان (Karplus-Strong)
    out=0
    for det in(-.04,.05):
        f=440*2**((m-69+det)/12);n=int(d*SR);p=SR/f;P=round(p-(1-br));z=bp(rng.uniform(-1,1,P),None,4200,1);z=z-z.mean()
        y=np.zeros(n+P+1);y[:P]=z
        for i in range(P,n,P-1 if P>2 else 1):
            k=min(P-1,n-i);y[i:i+k]=.996*(br*y[i-P:i-P+k]+(1-br)*y[i-P+1:i-P+1+k])
        out=out+y[:n]
    x=out*env(n,.38);return fade(bp(x,110),.001,.05)*.55
def bass(m,d):
    n=int(d*SR);t=np.arange(n)/SR;f=440*2**((m-69)/12);return fade(np.tanh(1.7*np.sin(2*np.pi*f*t)+.25*np.sin(4*np.pi*f*t)),.008,.06)*np.exp(-t/.9)
K,C,D,T,H,HO=kick(),clap(),dum(),tek(),hat(),hat(.07)
# مقام حجاز على ري
rA=[(0,62),(.75,63),(1,66),(1.5,67),(2,69),(2.75,67),(3,66),(3.5,63)]
rB=[(0,69),(.5,70),(1,69),(1.5,67),(2,66),(2.5,67),(3,63),(3.5,62)]
rC=[(0,74),(.5,72),(1,70),(1.5,69),(2,67),(2.5,66),(3,63),(3.5,62)]
bl={0:[(0,38,.9),(1.75,38,.5),(2.5,39,.8)],1:[(0,36,.9),(1.5,39,.5),(2.5,38,.9)]}
last=int(np.ceil(LB))
for bar in range(last):
    full=bar>=RB; story=not G and 8<=bar<13; intro=bar<(5 if G else 8)
    # إيقاع مقسوم: دم تك _ تك دم _ تك _
    for bt,s in((0,'D'),(.5,'T'),(1.5,'T'),(2,'D'),(3,'T'),(3.5,'t')):
        put(M,D if s=='D' else T*(1 if s=='T' else .5),b(bar,bt)+rng.normal()*.003,.34 if intro else .4)
    if not intro or bar>=2:
        for k in range(8):
            put(M,H,b(bar,k*.5+(.04 if k%2 else 0)),(.10 if k%2 else .15)*(1 if full else .7))
    if full:
        for bt in(0,1.75,2.5): put(M,K,b(bar,bt),.8)
        for bt in(1,3): put(M,C,b(bar,bt),.55)
        if bar%2: [put(M,H,b(bar,3.5+j/6),.09+.03*j) for j in range(3)]
        put(M,HO,b(bar,2.5),.1)
    elif story or bar>=2:
        put(M,K,b(bar,0),.6); put(M,K,b(bar,2.5),.4); put(M,C,b(bar,1),.22 if intro else .35); put(M,C,b(bar,3),.22 if intro else .35)
    if not intro:
        for bt,m,d in bl[bar%2]: put(M,bass(m,d*B),b(bar,bt),.34 if full else .24)
    rif=rC if bar in(RB+3,RB+7,RB+9) else (rB if bar%2 else rA)
    for bt,m in rif:
        if intro and bt%1: continue
        put(L,pluck(m,.9 if not intro else .7),b(bar,bt)+rng.normal()*.004,.5)
        if full: put(L,pluck(m-12,.8),b(bar,bt),.32)
for bar in(RB,CB):              # صعود قبل الراب والهتاف
    n=int(BAR*SR/2);put(M,bp(rng.normal(size=n),2500,9000)*np.linspace(0,1,n)**2.5,b(bar)-BAR/2,.1)
# الخاتمة: ضربة واحدة وعود يهدأ
if G:                           # نفخة خفيفة في الفراغ بين الجمل تربط المشاهد
    for l in W:
        if l['kind'] in('rap','qw'):
            n=int(.24*SR);put(M,bp(rng.normal(size=n),900,6000)*np.sin(np.linspace(0,np.pi,n))**2,l['t']-.27,.13)
cut=int(b(LB)*SR); k=int(.02*SR)
for q in(M,L): q[cut-k:cut]*=np.linspace(1,0,k); q[cut:]=0
put(M,K,b(LB),1);put(M,C,b(LB),.6)
if G: put(M,bass(26,1.3),b(LB),.55); put(M,D,b(LB),.5)
for j,m in enumerate((50,57,62,66,69,74)): put(L,pluck(m,3.6,.5),b(LB)+j*.045,.6)
for j,(bt,m) in enumerate(((2,69),(2.5,67),(3,66),(3.5,63),(4,62))): put(L,pluck(m,2.4),b(LB)+bt*B,.42)
# غرفة صغيرة
def room(x,d,g): n=int(d*4*SR);ir=bp(rng.normal(size=n),300,5000)*env(n,d);ir/=np.sqrt((ir**2).sum());return x+g*fftconvolve(x,ir)[:N]
L=room(bp(L,140),.22,.35)
lp=lambda x,f:sosfilt(butter(1,f,'lp',fs=SR,output='sos'),x)
v=bp(vox,90); e=np.sqrt(np.maximum(lp(v**2,14),1e-9)); v=v*np.minimum(1,(.10/e)**.35)      # ضغط خفيف
v=v+.30*bp(v,2500,9000)                                     # وضوح الحروف
v=room(v,.05,.05)                                           # بلا صدى: الحروف ما تركب على بعض
act=np.clip(np.sqrt(np.maximum(lp(vox**2,6),0))/.05,0,1); act=np.maximum(act,np.roll(act,-int(.05*SR)))
mus=M*.55+L*.75
mid=bp(mus,350,4200); mus=mus-.55*act*mid; mus*=1-.38*act   # الموسيقى تفتح مجال للكلام
d=int(.011*SR); Ls=mus.copy(); Lr=mus.copy(); wd=bp(L*(1-.6*act),400)*.18; Ls=Ls+wd; Lr[d:]=Lr[d:]+wd[:-d]*.9
rap0=int(b(RB)*SR)
st=np.stack([v*1.25+Ls*.62,v*1.25+Lr*.62],1); st[-int(.7*SR):]*=np.linspace(1,0,int(.7*SR))[:,None]
print('\nvox rms',20*np.log10(np.sqrt((v[rap0:rap0+22*SR]**2).mean())*1.25),'mus',20*np.log10(np.sqrt((mus[rap0:rap0+22*SR]**2).mean())*.62))
sf.write(f'/tmp/mix{X}.wav',np.tanh(st*1.1)/1.1,SR)
subprocess.run(['ffmpeg','-v','error','-y','-i',f'/tmp/mix{X}.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=9,aresample=44100',f'rap-mix{X}.wav'],check=True)
sf.write(f'/tmp/vox{X}.wav',v,SR); sf.write(f'/tmp/mus{X}.wav',mus*.62,SR)
# حركة الفم لكل صورة ثم data.js
h=SR//30; q=np.array([np.sqrt((v[i:i+h]**2).mean()) for i in range(0,N-h,h)]); q=np.minimum(1,(q/np.percentile(q,96))**.8)
o=json.load(open(f'timing{X}.json')); o['env']=[round(float(x),2) for x in q]; open(f'data{X}.js','w').write('window.D='+json.dumps(o,ensure_ascii=False))
