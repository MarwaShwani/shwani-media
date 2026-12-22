"""راب شواني، النسخة الطويلة بإيقاع ترند ديسمبر: 74.44 نبضة، ضربة على كل نبضة، مقام حجاز على دو / فا صغير.
الموسيقى مؤلفة ومولّدة هنا (نفس السرعة والأسلوب، لحن خاص بنا). التشغيل: python3 audio_long.py l (عراقي) | kl (سوراني) | l2 / kl2 (أسرع وأقوى حسب مراجعة جيميناي)
قاعدة الراب: كل جملة بار واحد: الشطر الأول على النبضة 1، الثاني على النبضة 3، وكلمة القافية على النبضة 4."""
import sys, json, subprocess, numpy as np, soundfile as sf
from pedalboard import time_stretch
from scipy.signal import butter, sosfilt, sosfiltfilt, fftconvolve
SR=44100; X='-'+sys.argv[1]; KU=X[1]=='k'; V2=X[-1]=='2'; BPM=(88 if KU else 92) if V2 else 74.44; B=60/BPM; BAR=4*B; rng=np.random.default_rng(11)
ST,RB,CB,LB=(7,12,20,25) if V2 else (6,11,19,21); RE=CB+2; SPD=.88 if V2 else 1; TOTAL=round(LB*BAR+4.4,1); N=int(TOTAL*SR); b=lambda bar,beat=0: bar*BAR+beat*B
def load(n):
    f=f'/tmp/L{n}{X}.wav'; subprocess.run(['ffmpeg','-v','error','-y','-i',f'vo-src/{n}.mp3','-ac','1','-ar',str(SR),f],check=True); return sf.read(f)[0]
TT=json.load(open('vo-src/words.json')); SRC={n:load(n) for n in ('en','ir','rap1','rap2','rap3','own2','emp1','ken1','kir1','kir2','krap1','krap2')}
def bp(x,lo=None,hi=None,o=2):
    if lo: x=sosfilt(butter(o,lo,'hp',fs=SR,output='sos'),x)
    if hi: x=sosfilt(butter(o,hi,'lp',fs=SR,output='sos'),x)
    return x
def fade(x,a=.006,c=.03):
    x=x.copy();a=int(a*SR);c=int(c*SR);x[:a]*=np.linspace(0,1,a);x[-c:]*=np.linspace(1,0,c);return x
def put(buf,x,t,g=1):
    i=int(t*SR)
    if i<0: x=x[-i:]; i=0
    e=min(N,i+len(x))
    if e>i: buf[i:e]+=g*x[:e-i]
def rms(x): x=x[np.abs(x)>.012]; return np.sqrt((x**2).mean()) if len(x)>200 else 0
BOOST={'کرد':1.7,'just':1.4,'done!':1.5,'A':1.4,'بوو':1.25}   # كلمات تغطيها الموسيقى
def level(y,ws,names=()):                 # توازن كل كلمة على حدة
    g=[np.clip((.13/r)**.95,.4,8) if (r:=rms(y[max(0,int(a*SR)):int(c*SR)])) else 1 for a,c in ws]; g=[x*(BOOST.get(n,1) if V2 else 1) for x,n in zip(g,names or ['']*len(g))]
    xs=[p for a,c in ws for p in(a,max(a+.01,c-.04))]; k=int(.05*SR); G=np.interp(np.arange(len(y))/SR,xs,np.repeat(g,2))
    return y*np.convolve(np.pad(G,k,'edge'),np.ones(k)/k,'same')[k:-k]
vox=np.zeros(N); W=[]; SPAN=[]
def line(src,who,kind,words,t,end,pins=(),lo=.68,hi=1.2,sp1=1):
    """pins=[(رقم الكلمة، وقتها بالبار)]: الصوت يتمدد بين النقاط فتقع الكلمة على النبضة، والطبقة تبقى نفسها"""
    x=SRC[src]; h=int(.01*SR); e=lambda q:np.sqrt((x[int(q*SR):int(q*SR)+h]**2).mean()) if 0<q<len(x)/SR-.02 else 0
    def onset(q,back,floor):     # بداية الصوت الحقيقية: توقيت المولّد يتأخر بعد السكتات
        m=max(floor,q-back)
        while q>m and max(e(q-.01),e(q-.02),e(q-.03))>.004: q-=.01
        return q
    ws=[list(w) for w in words]; ws[0][1]=onset(ws[0][1],.03 if words[0][0]=='ئاسانە!' else .42,0)
    for i,_ in pins: ws[i][1]=onset(ws[i][1],.3,ws[i-1][2]-.04)
    lim=end+.2 if 'rap' in src else end
    while end<lim and e(end)>.006: end+=.01
    if 'rap' in src and end>=lim-.001 and lim>ws[-1][2]+.1: end=min(np.arange(ws[-1][2]+.02,lim,.01),key=e)
    s=max(ws[0][1]-.02,0); y=level(x[int(s*SR):int(end*SR)],[(a-s,c-s) for _,a,c in ws],[w[0] for w in ws]); n=len(y)
    PA=[]; A=[ws[0][1]-s]; Z=[t]        # نقاط المصدر والهدف
    for i,q in pins:             # السكتة بعد الفاصلة هي التي تطول أو تقصر، والكلام يبقى قريباً من سرعته
        if ws[i-1][0][-1] in '،؟:' and (g:=ws[i][1]-ws[i-1][2])>.05:
            sp=ws[i-1][2]-s-A[-1]; T=q-Z[-1]; u=float(np.clip((T-g)/sp,.76 if V2 else .82,1.1)); u=min(u,(T-.04)/sp); A.append(ws[i-1][2]-s); Z.append(Z[-1]+sp*u); PA.append(len(A)-1)
        A.append(ws[i][1]-s); Z.append(q)
    R=[(z2-z1)/(a2-a1) for a1,a2,z1,z2 in zip(A,A[1:],Z,Z[1:])]
    for k in range(len(R)):      # إذا المقطع يحتاج تمديداً كبيراً نخليه يبدأ متأخراً شوية بدل تشويه الصوت
        if k not in PA and not lo<=R[k]<=hi: print('  !! نسبة',words[0][0],k,round(R[k],2))
    if not R and sp1!=1: R=[]; r=np.full(n,sp1)
    else: r=None
    if R or r is not None:
        tail=np.clip(R[-1],.78 if V2 else .85,1) if R else 1
        if R: r=np.concatenate([np.full(int(A[0]*SR),1.)]+[np.full(int(a2*SR)-int(a1*SR),np.clip(q,*((.1,6) if j in PA else (.7,1.35)))) for j,(a1,a2,q) in enumerate(zip(A,A[1:],R))]+[np.full(n-int(A[-1]*SR),tail)])[:n]
        sm=int(.012*SR); r=np.convolve(np.pad(r,sm,'edge'),np.ones(sm)/sm,'same')[sm:-sm]
        y=time_stretch(y.astype(np.float32),SR,stretch_factor=1/r.astype(np.float64),high_quality=True,transient_mode='mixed',use_long_fft_window=False,preserve_formants=True)[0].astype(float)
        cum=np.concatenate([[0],np.cumsum(r)])/SR; f=lambda q:cum[int(np.clip((q-s)*SR,0,n))]
    else: f=lambda q:q-s
    y=fade(y,.004,.04); t0=t-f(ws[0][1]); put(vox,y,t0)
    k=np.nonzero(np.abs(y)>.012)[0]; SPAN.append((kind,words[0][0],t0+k[0]/SR,t0+k[-1]/SR,[round(float(q),2) for q in R]))
    W.append(dict(who=who,kind=kind,t=round(t,3),words=[[w,round(t0+f(a),3),round(t0+f(c),3)] for w,a,c in ws]))
# ---- 1) سؤال وجواب: كل كلمة نص بار، السؤال على نبضة والجواب على النبضة التالية
HOW=[('How',2.304,2.32),('do',2.4,2.44),('you',2.48,2.56),('say',2.64,2.88),('“tomorrow”',3.04,3.64),('in',3.68,3.76),('Iraqi?',3.96,4.56)]
LOT=[('And…',4.96,5.76),('a',5.8,5.84),('lot?',6.0,6.32)]
if KU:
    E,I,I2=TT['ken1'],TT['kir1'],TT['kir2']; Q=lambda a,z,n:[(k,w[1],w[2]) for k,w in zip(n,E[a:z])]
    line('ken1','A','q',Q(0,4,['Kurdish','is','easy,','right?']),b(0)+.04,E[3][2]+.1)
    line('kir1','R','a',[(n,w[1],w[2]) for n,w in zip(('ئەرێ،','زۆر','ئاسانە!'),I)],b(0,2.8 if V2 else 2.45),I[2][2]+.05)
    line('ken1','A','q',Q(4,11,['How','do','you','say','“tomorrow”','in','Kurdish?']),b(1,1.4 if V2 else .95),E[10][2]+.1)
    QA=[(0,'Tomorrow','سبەی!','kir1',*I[3][1:],None),(1,'A lot','زۆر!','kir2',I2[1][1],I2[1][2]-.03,('en',LOT,6.7)),
        (2,'Now','ئێستا!','kir1',*I[4][1:],('ken1',Q(11,12,['Now?']),E[11][2]+.1)),(4,'Easy','ئاسانە!','kir2',*(I2[2][1],1.95),('en',[('Easy?',8.88,9.04)],9.4)),(5,'Done','تەواو!','kir1',*I[5][1:],('ken1',Q(12,13,['Done?']),E[12][2]+.1))]
    LETS=('ken1',Q(13,17,['Okay,',"let's",'try','this!']),E[16][2]+.03)
else:
    line('en','A','q',[('Iraqi',.08,.56),('is',.64,.72),('easy,',.88,1.08),('right?',1.12,1.4)],b(0)+.04,1.62)
    line('ir','R','a',[('إي،',.213,.52),('كُلِّش',.64,1.0),('سَهِل!',1.04,1.64)],b(0,2.5 if V2 else 2.1),1.82)
    line('en','A','q',HOW,b(1,1 if V2 else .8),4.8)
    QA=[(0,'Tomorrow','باچِر!','ir',2.096,2.78,None),(1,'A lot','هْوايَه!','ir',2.928,3.88,('en',LOT,6.7)),(2,'Now','هَسَّه!','ir',4.112,4.8,('en',[('Now?',6.88,7.2)],7.6)),
        (3,'Shop','دُكّان!','ir',4.88,5.62,('en',[('Shop?',7.76,8.16)],8.5)),(4,'Easy','سَهلَة!','ir',6.032,6.58,('en',[('Easy?',8.88,9.04)],9.4)),(5,'Done','خِلَص!','ir',6.96,7.5,('en',[('Done?',9.696,9.84)],10.2))]
    LETS=('en',[('Okay,',10.32,10.8),("let's",10.88,11.04),('try',11.16,11.28),('this!',11.44,11.68)],12.05)
cards=[]; pos=9 if V2 else 8                  # رقم نبضة الجواب من أول المقطع
for v,en,ir,src,a,c,q in QA:
    if q: pos+=((4 if v==1 else 3 if v in(2,4,5) else 2) if KU else 4 if v==1 else 3 if v in(2,5) else 2) if V2 else (4 if v==1 else 3 if v==2 else 2) if KU else 3 if v==1 else 2
    q0=pos*B-((2.35 if V2 else 1.8) if v==1 else 1)*B
    if q: line(q[0],'A','qw',q[1],q0,q[2])
    line(src,'R','aw',[(ir,a,c-.1)],pos*B,c+(.05 if KU else 0)); cards.append(dict(v=v,en=en,ir=ir,t0=q0,ta=pos*B))
OK=(ST*4-(2.7 if V2 else 2.3))*B; line(LETS[0],'A','q',LETS[1],OK,LETS[2]); print('فراغ قبل المقطع الثاني',round(OK/B-pos,2),'نبضة')
# ---- 2) القصة بالإنكليزي
E=[([('Every',12.16,12.4),('day',12.48,12.64),('I',12.72,12.8),('said:',12.92,13.12),('“tomorrow!”',13.36,14.08)],14.3),
([('My',14.448,14.48),('shop',14.6,14.72),('had',14.8,14.96),('no',15.04,15.12),('logo,',15.2,15.6),('just',15.68,15.76),('a',15.84,15.92),('naked',16,16.32),('door!',16.4,16.8)],17.1),
([('A',17.184,17.2),('lot',17.28,17.44),('of',17.52,17.6),('ideas,',17.68,18.16),('but',18.24,18.32),('my',18.4,18.48),('head',18.56,18.72),('was',18.84,18.96),('spinning!',19.04,19.52)],19.74),None,
([('Logo,',22.24,22.72),('brand,',22.8,23.28),('website…',23.56,24.24),('done!',24.4,24.79)],24.8)]
for i,q in enumerate(E):
    if q: line('en','A','story',q[0],b(ST+i,.08 if V2 else .12),q[1],sp1=min(1,(BAR-.2)/(q[1]-q[0][0][1])) if V2 else 1)
    else: w=TT['own2'][:5]; line('own2','A','story',[(n,a,c) for n,(_,a,c) in zip(('I','messaged','SHWANI,','easy','peasy!'),w)],b(ST+i,.12),w[4][2]+.1,sp1=.95 if V2 else 1)
# ---- 3) الراب
if KU:
    R=['هەموو ڕۆژێ ئەڵێم سبەی، هیلاک و شەکەتی ژیان!','دوکانم بێ لۆگۆیە، دەرگای ڕووت و بێ نیشان!','بیرۆکە زۆرە لە سەرمدا، ماومەتەوە حەیران!','نامەم نارد بۆ شوانی، هەموویم باس کرد بۆیان!',
    'وتیان: ئاسانە کاکە، دڵخۆش بە و شادمان!','لۆگۆ و براند و وێبسایت، کاری هونەرمەندان!','تەواو! دوکانەکەم بوو بە جوانترین دوکان!','بیرۆکەت هەیە؟ شوانی ناونیشان!']; TAKE=['krap2']*8
    P=[(4,7),(3,7),(4,5),(4,7),(3,6),(5,6),(4,5),(2,3)]          # (أول كلمة بالشطر الثاني، كلمة القافية)
else:
    R=['كِل يُوم أَگُول باچِر، وآني تَعبان!','مَحَلّي بَلا شِعار، والباب عِريان!','هْوايَه أَفكار بْراسي، وآني حَيران!','دَزّيت لِـ شْواني هَسَّه، حْچيت اللي چان!',
    'گالَوا: سَهلَة عْيوني، خَلّيك فَرحان!','شِعار، وهَوِيَّة، ومَوقِع، شُغُل فَنّان!','خِلَص! صار المَحَل أَحلى دُكّان!','لَو عِندَك فِكرَة، شْواني العِنوان!']; TAKE=['rap3']*5+['rap2']+['rap3']*2
    P=[(4,5),(3,4),(3,4),(4,6),(3,4),(3,4),(3,4),(3,4)]
R=[r.split(' ') for r in R]; AT=[sum(map(len,R[:i])) for i in range(9)]
GANG=[]
for i,bar in [(i,RB+i) for i in range(8)]+([(6,RE),(7,RE+1)] if V2 else []):
    r=R[i]; k=TAKE[i]; at=AT[i]; w=TT[k][at:at+len(r)]; ws=[(n,a,c) for n,(_,a,c) in zip(r,w)]; h2,rh=P[i]
    # المقطع المنبور من القافية «ـان» على النبضة 4، وبداية الشطر الثاني على أقرب جزء 1/16 يحافظ على سرعة الصوت الطبيعية
    qr=round((3-((w[rh][2]-w[rh][1])*SPD-.34*SPD)/B)*4)/4; d1,d2=w[h2][1]-w[0][1],w[rh][1]-w[h2][1]
    _,st,q2=min((abs(np.log((q-t)*B/d1/SPD))+abs(np.log((qr-q)*B/d2/SPD))+.12*abs(q-2)+.3*t,t,q) for t in np.arange(0,1.1,.25) for q in np.arange(1.25,qr,.25)); q2=qr-.35 if KU and i==7 else q2; p=[(h2,b(bar,q2)),(rh,b(bar,qr))]
    if i==3 and not KU: ws=ws[:1]+[('لِشْواني',ws[1][1],ws[2][2])]+ws[3:]; p=[(h2-1,p[0][1]),(rh-1,p[1][1])]
    line(k,'A','rap',ws,b(bar,st)+.01,ws[-1][2]+.09,p); W[-1]['i']=i; GANG.append((i,at+rh,W[-1]['words'][-1][1]))
# ---- 4) الهتاف: أربع مرات بالتناوب
for i,(k,n) in enumerate((('own2',5),('emp1',1),('own2',7),('emp1',3))+((('own2',6),('emp1',2)) if V2 else ())):
    _,a,c=[x for x in TT[k] if k=='own2' or 'ʃ' in x[0]][n]
    line(k,'AR'[i%2],'chant',[('شوانی!' if KU else 'شْواني!',a,min(c,a+.85))],b(CB+i//2+(2 if i>3 else 0),2*(i%2))+.02,min(c,a+1.0))
SPAN.sort(key=lambda q:q[2])
for p,q in zip(SPAN,SPAN[1:]+[None]): print(p[0],p[1],'%.2f–%.2f'%p[2:4],p[4],'فراغ',round(q[2]-p[3],2) if q else '')
o=dict(g=True,k=KU,long=True,re=b(RE),st=b(ST),rb=b(RB),cb=b(CB),lb=b(LB),ok=round(OK,3),bpm=BPM,total=TOTAL,lines=sorted(W,key=lambda l:l['t']),cards=cards)
# ---- الموسيقى
M=np.zeros(N); D=np.zeros(N); L=np.zeros(N); env=lambda n,d:np.exp(-np.arange(n)/SR/d); hz=lambda m:440*2**((m-69)/12)
def boom(g=1):                   # طبل كبير: ينزل من 380 إلى 52 هرتز
    n=int(.5*SR);t=np.arange(n)/SR;f=52+90*np.exp(-t/.05)+240*np.exp(-t/.016);return (np.sin(2*np.pi*np.cumsum(f)/SR)*env(n,.15)+.2*bp(rng.normal(size=n),300,3500)*env(n,.006))*g
def daf(hi=0):                   # دف: جلد وحلقات
    n=int(.22*SR);t=np.arange(n)/SR;f=(330 if hi else 190)*(1+.25*np.exp(-t/.012));return .6*np.sin(2*np.pi*np.cumsum(f)/SR)*env(n,.035 if hi else .06)+.35*bp(rng.normal(size=n),2500,9000)*env(n,.03)
def clap():
    n=int(.22*SR);x=bp(rng.normal(size=n),1100,7000);return .5*x*sum(np.where(np.arange(n)>=d*SR,np.exp(-(np.arange(n)/SR-d)/(.007 if d<.025 else .055)),0) for d in(0,.011,.022,.03))
def hat(d): n=int(.12*SR);return bp(rng.normal(size=n),7800)*env(n,d)
def bass(m,d):
    n=int(d*SR);t=np.arange(n)/SR;f=hz(m);return fade(np.tanh(1.6*np.sin(2*np.pi*f*t)+.4*np.sin(4*np.pi*f*t)),.006,.05)*np.exp(-t/.7)
def saz(m,d=.7):                 # وتر منقور مزدوج (Karplus-Strong)
    out=0
    for det in(-.05,.06):
        n=int(d*SR);P=round(SR/hz(m+det)-.5);z=bp(rng.uniform(-1,1,P),None,5200,1);z-=z.mean();y=np.zeros(n+P+1);y[:P]=z
        for i in range(P,n,P-1): k=min(P-1,n-i);y[i:i+k]=.996*.5*(y[i-P:i-P+k]+y[i-P+1:i-P+1+k])
        out=out+y[:n]
    return fade(bp(out*env(n,.34),120),.001,.05)*.55
def bell(m,d=1.6): n=int(d*SR);t=np.arange(n)/SR;return fade(sum(a*np.sin(2*np.pi*hz(m)*k*t)*np.exp(-t/q) for k,a,q in((1,.5,.6),(2,.22,.35),(3,.1,.2),(4.02,.06,.1))),.004,.1)
def reed(m,d):                   # خيط ناعم يسند اللحن (قريب من الناي/الزورنة)
    n=int(d*SR);t=np.arange(n)/SR;ph=2*np.pi*hz(m)*t+.035*hz(m)/60*np.sin(2*np.pi*5.4*t)*np.clip(t/.2,0,1);return fade(bp(sum(np.sin(k*ph)/k**1.3 for k in range(1,8)),200,3800),.03,.07)*.22
BO,DA,DH,CL,H1,H2=boom(),daf(),daf(1),clap(),hat(.02),hat(.06); s16=B/4
MEL=[[(0,72,3),(3,73,1),(4,72,2),(6,70,2),(8,68,2),(10,70,2),(12,72,2),(14,67,2)],[(0,67,2),(2,68,2),(4,70,2),(6,68,2),(8,67,2),(10,65,2),(12,64,2),(14,67,2)],
[(0,77,3),(3,75,1),(4,73,2),(6,72,2),(8,70,2),(10,72,2),(12,73,2),(14,70,2)],[(0,72,2),(2,70,2),(4,68,2),(6,67,2),(8,65,4),(12,64,2),(14,67,2)]]
ROOT=[29,36,34,36]; CH=[(56,60,65),(55,58,64),(53,58,61),(55,60,64)]
for bar in range(LB):
    T0=b(bar); rap=bar>=RB; ch=CB<=bar<RE or bar>=RE+2; k=(bar-RB)%4; q=lambda i:T0+i*s16+(rng.normal()*.002)
    if rap:
        for i in(0,4,8,12): put(D,BO,T0+i*s16,1.); put(D,CL,T0+i*s16+.004,.42 if i%8 else .3)
        for i in(10,15): put(D,BO[:int(.16*SR)]*np.linspace(1,0,int(.16*SR)),q(i),.42)
        for i in range(0,16,2): put(D,H2 if i%4==2 else H1,q(i),.2 if i%4==2 else .15)
        for i in(3,6,7,11,14,15): put(D,DH if i%2 else DA,q(i),.24)
        for i,d in((0,.8),(4,.7),(8,.45),(10,.35),(12,.7)): put(M,bass(ROOT[k] if i<12 or k!=3 else 36,d*B*1.1),T0+i*s16,.42)
        if V2:                   # دفع أقوى: سنير على 2 و4، وهاي هات 1/16
            for i in(4,12): put(D,CL,T0+i*s16,.55); put(D,DH,T0+i*s16,.3)
            for i in range(1,16,2): put(D,H1,q(i),.1)
            if bar%4==(RB+3)%4: [put(D,DH,T0+i*s16,.2+.04*(i-12)) for i in(12,13,14,14.5,15,15.5)]
        for i in(2,6,10,14): [put(L,saz(m,.3),q(i),.2) for m in CH[k]]
        for i,m,d in MEL[k]:
            put(L,saz(m,.8),q(i),.55); put(L,saz(m-12,.7),q(i),.3)
            if ch or bar>=RB+4: put(L,reed(m+(12 if ch else 0),d*s16*.96),T0+i*s16,.42 if ch else .3)
    elif bar>=ST:                # القصة: نبض خفيف
        for i in(0,8): put(D,BO,T0+i*s16,.62)
        for i in(4,12): put(D,CL,T0+i*s16,.2)
        for i in(6,7,10,14): put(D,DA if i%4 else DH,q(i),.17)
        for i in range(2,16,4): put(D,H1,q(i),.12)
        j=(bar-ST)%4; put(M,bass(ROOT[j],1.6*B),T0,.26); put(M,bass(ROOT[j],1.2*B),T0+8*s16,.24)
        for i,m,d in MEL[j][::2]: put(L,saz(m-12,.9),q(i),.42)
    else:                        # المقدمة: رنات هادئة وضربة كل نبضتين بعد السؤال
        if bar>=2:
            for i in(0,8): put(D,BO,T0+i*s16,.55)
            for i in(4,7,12,14): put(D,DA if i%2==0 else DH,q(i),.16)
            put(M,bass(36 if bar%2==0 else 29,1.5*B),T0,.2)
        j=bar%2
        for i,m in(((0,60),(0,67),(4,72),(8,76),(12,79)) if j==0 else ((0,58),(0,65),(4,70),(8,73),(12,72))): put(L,bell(m),q(i),.26); put(L,saz(m,.9),q(i),.24)
for i,m in enumerate((82,82,80,80,79,77,76,79)): put(L,saz(m-12,.5),b(RB)-(8-i)*s16,.55); put(L,reed(m-12,s16),b(RB)-(8-i)*s16,.3)   # نزلة قبل الراب
for i in(4,5,6,7,7.5): put(D,DA,b(RB)-(8-i)*s16,.2+.05*i)
for bar in(RB,CB): n=int(B*2*SR);put(M,bp(rng.normal(size=n),2500,9000)*np.linspace(0,1,n)**2.5,b(bar)-2*B,.08)
cut=int(b(LB)*SR);k=int(.02*SR)
for q in(M,D,L): q[cut-k:cut]*=np.linspace(1,0,k); q[cut:]=0
put(D,BO,b(LB),1.1);put(D,CL,b(LB),.5);put(M,bass(29,1.4),b(LB),.5)
for j,m in enumerate((53,60,65,68,72,77)): put(L,saz(m,3.2),b(LB)+j*.045,.55)
for j,(bt,m) in enumerate(((2,72),(2.5,70),(3,68),(3.5,67),(4,65))): put(L,saz(m,2),b(LB)+bt*B,.4); put(L,bell(m+12),b(LB)+bt*B,.16)
def room(x,d,g): n=int(d*4*SR);ir=bp(rng.normal(size=n),300,5000)*env(n,d);ir/=np.sqrt((ir**2).sum());return x+g*fftconvolve(x,ir)[:N]
L=room(bp(L,140),.2,.3); D=room(D,.06,.1)
lp=lambda x,f:sosfilt(butter(1,f,'lp',fs=SR,output='sos'),x)
v=bp(vox,90); e=np.sqrt(np.maximum(lp(v**2,14),1e-9)); v=v*np.minimum(1,(.10/e)**.35); v=v+.30*bp(v,2500,9000)
if V2:                           # صوت أسمك: ضغط ثانٍ وتشبّع خفيف وطبقتان يمين ويسار، وجمهور على القافية
    e=np.sqrt(np.maximum(lp(v**2,22),1e-9)); v=v*np.minimum(1.25,(.13/e)**.4); v=np.tanh(v*2.2)/2.2*1.06
v=room(v,.05,.05)
act=np.clip(np.sqrt(np.maximum(lp(vox**2,6),0))/.05,0,1); act=np.maximum(act,np.roll(act,-int(.05*SR)))
mel=M*.95+L*.72; zp=lambda x,lo,hi:sosfiltfilt(butter(1,(lo,hi),'bp',fs=SR,output='sos'),x); mel-=.62*act*zp(mel,350,4200); mel*=1-.3*act; dr=D*1.05+bp(D,7000)*.7; dr-=.6*act*zp(dr,320,4500)     # اللحن يفتح مجال للكلام والطبل يبقى قوي
dbl=np.zeros((N,2))
if V2:
    a0,a1=int(b(RB)*SR)-2000,int(b(LB)*SR); seg=bp(vox[a0:a1],160).astype(np.float32)
    for c,(ps,dl) in enumerate(((.16,.013),(-.16,.019))): y=time_stretch(seg,SR,pitch_shift_in_semitones=ps)[0]; y=y[:N-a0-int(dl*SR)]; dbl[a0+int(dl*SR):a0+int(dl*SR)+len(y),c]+=.36*y
    for i,j,t in GANG:           # الجمهور: كلمة القافية من محاولات تسجيل ثانية
        for c,(k,ps) in enumerate(((('krap1',-1.2),('krap1',1.5)) if KU else (('rap1',-1.2),('rap2' if TAKE[i]!='rap2' else 'rap3',1.5)))):
            _,a,z=TT[k][j]; y=fade(SRC[k][int((a-.02)*SR):int((z+.1)*SR)],.01,.06); y=time_stretch(y.astype(np.float32),SR,stretch_factor=1.14,pitch_shift_in_semitones=ps)[0]*.13/(rms(y)+1e-3); x=np.zeros(N); put(x,bp(y,250,6000),t+.012*(c+1)-.01); x=room(x,.12,.35); dbl[:,c]+=.34*x; dbl[:,1-c]+=.12*x
mus=mel+dr; d=int(.011*SR); wd=bp(L*(1-.6*act),400)*.2; Ls=mus+wd; Lr=mus.copy(); Lr[d:]+=wd[:-d]*.9; GM=.62
st=np.stack([(v+dbl[:,c])*(1.25 if V2 else 1.4)+m*GM*(1.12 if V2 else 1) for c,m in enumerate((Ls,Lr))],1); st[-int(.7*SR):]*=np.linspace(1,0,int(.7*SR))[:,None]
sf.write(f'/tmp/mix{X}.wav',np.tanh(st*1.05)/1.05,SR); sf.write(f'/tmp/vox{X}.wav',v,SR); sf.write(f'/tmp/mus{X}.wav',mus*GM,SR)
subprocess.run(['ffmpeg','-v','error','-y','-i',f'/tmp/mix{X}.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=9,aresample=44100',f'rap-mix{X}.wav'],check=True)
h=SR//30; q=np.array([np.sqrt((v[i:i+h]**2).mean()) for i in range(0,N-h,h)]); q=np.minimum(1,(q/np.percentile(q,96))**.8)
json.dump(o,open(f'timing{X}.json','w'),ensure_ascii=False,indent=1); o['env']=[round(float(x),2) for x in q]; open(f'data{X}.js','w').write('window.D='+json.dumps(o,ensure_ascii=False))
