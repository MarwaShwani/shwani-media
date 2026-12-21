"""راب شواني: يركّب الأصوات على إيقاع 96 نبضة ويؤلف الموسيقى (كلها مولّدة هنا، بلا حقوق لأحد)."""
import json, subprocess, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, fftconvolve
SR=44100; BPM=96; B=60/BPM; BAR=4*B; TOTAL=61.8
N=int(TOTAL*SR); rng=np.random.default_rng(7)
def load(n):
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'vo-src/{n}.mp3','-ac','1','-ar',str(SR),f'/tmp/{n}.wav'],check=True)
    return sf.read(f'/tmp/{n}.wav')[0]
SRC={n:load(n) for n in('en','ir','rapA2','chA')}
def bp(x,lo=None,hi=None,o=2):
    if lo: x=sosfilt(butter(o,lo,'hp',fs=SR,output='sos'),x)
    if hi: x=sosfilt(butter(o,hi,'lp',fs=SR,output='sos'),x)
    return x
def stretch(x,r):               # r = نسبة الطول الجديد
    if abs(r-1)<.012: return x
    sf.write('/tmp/i.wav',x,SR)
    subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/i.wav','-af',f'rubberband=tempo={1/r}:formant=preserved:pitchq=quality','/tmp/o.wav'],check=True)
    return sf.read('/tmp/o.wav')[0]
def fade(x,a=.006,b=.03):
    x=x.copy();a=int(a*SR);b=int(b*SR);x[:a]*=np.linspace(0,1,a);x[-b:]*=np.linspace(1,0,b);return x
vox=np.zeros(N); W=[]            # W: توقيت كل كلمة على الشاشة
def put(buf,x,t,g=1):
    i=int(t*SR); 
    if i<0: x=x[-i:]; i=0
    e=min(N,i+len(x)); 
    if e>i: buf[i:e]+=g*x[:e-i]
def norm(x): return x*(.13/np.sqrt((x[np.abs(x)>.02]**2).mean()))
def line(src,who,kind,words,t,end,anchor=None,at=None,disp=None):
    """words=[(نص,بداية,نهاية)]؛ anchor رقم الكلمة التي يجب أن تقع على اللحظة at"""
    x=SRC[src]; s=words[0][1]-.03; s=max(s,0)
    if anchor is None:
        seg=norm(fade(x[int(s*SR):int(end*SR)])); put(vox,seg,t-.03)
        f=lambda q:t+(q-words[0][1])
    else:
        a=words[anchor][1]; r=(at-t)/(a-words[0][1]); xf=.012
        p1=stretch(x[int(s*SR):int((a+xf)*SR)],r); p2=x[int((a-0)*SR):int(end*SR)]
        k=int(xf*SR); ramp=np.linspace(0,1,k); cut=int((at-t+.03*r)*SR); p1=np.pad(p1,(0,max(0,cut+k-len(p1))))[:cut+k]
        y=np.concatenate([p1[:-k],p1[-k:]*(1-ramp)+p2[:k]*ramp,p2[k:]]); put(vox,norm(fade(y)),t-.03*r)
        f=lambda q:t+(q-words[0][1])*r if q<a else at+(q-a)
        print(kind,round(r,2),end=' ')
    W.append(dict(who=who,kind=kind,t=round(f(words[0][1]),3),words=[[w,round(f(a),3),round(f(b),3)] for w,a,b in words]))
b=lambda bar,beat=0: bar*BAR+beat*B
# ---- 1) سؤال وجواب
line('en','A','q',[('Iraqi',.08,.56),('is',.64,.72),('easy,',.88,1.08),('right?',1.12,1.4)],b(0)+.06,1.62)
line('ir','R','a',[('إي،',.213,.52),('كُلِّش',.64,1.0),('سَهِل!',1.04,1.64)],b(0,2.25),1.82)
line('en','A','q',[('How',2.304,2.32),('do',2.4,2.44),('you',2.48,2.56),('say',2.64,2.88),('“tomorrow”',3.04,3.64),('in',3.68,3.76),('Iraqi?',3.96,4.56)],b(1,.5),4.8)
QA=[('Tomorrow','باچِر!',2.096,2.78,None),('A lot','هْوايَه!',2.928,3.88,[('And…',4.96,5.76),('a',5.8,5.84),('lot?',6.0,6.32),6.7]),
('Now','هَسَّه!',4.112,4.8,[('Now?',6.88,7.2),7.6]),('Shop','دُكّان!',4.88,5.82,[('Shop?',7.76,8.16),8.5]),
('Easy','سَهلَة!',6.032,6.64,[('Easy?',8.88,9.04),9.4]),('Done','خِلَص!',6.96,7.5,[('Done?',9.696,9.84),10.2])]
cards=[]
for i,(en,ir,s,e,q) in enumerate(QA):
    bar=2+i
    if q: line('en','A','qw',q[:-1],b(bar-1,2 if i>1 else 1.9),q[-1])
    line('ir','R','aw',[(ir,s,e-.16)],b(bar),e)
    cards.append(dict(en=en,ir=ir,t0=b(bar-1,2) if q else b(bar-1,.5),ta=b(bar)))
line('en','A','q',[('Okay,',10.32,10.8),("let's",10.88,11.04),('try',11.16,11.28),('this!',11.44,11.68)],b(7,1.6),12.05)
# ---- 2) القصة بالإنكليزي
E=[([('Every',12.16,12.4),('day',12.48,12.64),('I',12.72,12.8),('said:',12.92,13.12),('“tomorrow!”',13.36,14.08)],14.3,4),
([('My',14.448,14.48),('shop',14.6,14.72),('had',14.8,14.96),('no',15.04,15.12),('logo,',15.2,15.6),('just',15.68,15.76),('a',15.84,15.92),('naked',16,16.32),('door!',16.4,16.8)],17.1,8),
([('A',17.184,17.2),('lot',17.28,17.44),('of',17.52,17.6),('ideas,',17.68,18.16),('but',18.24,18.32),('my',18.4,18.48),('head',18.56,18.72),('was',18.84,18.96),('spinning!',19.04,19.52)],19.74,8),
([('I',19.824,19.84),('messaged',19.92,20.24),('SHWANI,',20.32,20.96),('easy',21.08,21.2),('peasy!',21.36,21.92)],22.14,4),
([('Logo,',22.24,22.72),('brand,',22.8,23.28),('website…',23.56,24.24),('done!',24.4,24.79)],24.8,3)]
for i,(w,e,a) in enumerate(E): line('en','A','story',w,b(8+i,(1,0,0,.5,0)[i]),e,a,b(8+i,3))
# ---- 3) الراب العراقي: القافية على الضربة الرابعة
R=[([('كِل',.152,.24),('يُوم',.28,.4),('أَگُول',.44,.72),('باچِر،',.84,1.24),('وآني',1.36,1.6),('تَعبان!',1.68,2.4)],2.5,5,.25),
([('مَحَلّي',2.56,2.88),('بَلا',2.96,3.2),('شِعار،',3.28,3.72),('والباب',3.76,4.24),('عِريان!',4.28,4.96)],5.06,4,0),
([('هْوايَه',5.12,5.46),('أَفكار',5.48,5.84),('بْراسي،',5.92,6.4),('وآني',6.48,6.76),('حَيران!',6.8,7.48)],7.56,4,0),
([('دَزّيت',7.6,7.96),('لِشْواني',8,8.44),('هَسَّه،',8.48,8.96),('حْچيت',9.04,9.4),('اللي',9.44,9.68),('چان!',9.76,10.2)],10.3,5,-.25),
([('گالَوا:',10.32,10.92),('سَهلَة',10.96,11.28),('عْيوني،',11.36,11.76),('خَلّيك',11.84,12.2),('فَرحان!',12.24,12.84)],12.93,4,0),
([('شِعار',12.96,13.32),('وهَوِيَّة',13.36,13.8),('ومَوقِع،',13.84,14.427),('شُغُل',14.453,14.72),('فَنّان!',14.773,15.4)],15.48,4,0),
([('خِلَص!',15.52,16.12),('صار',16.24,16.44),('المَحَل',16.48,16.88),('أَحلى',16.96,17.173),('دُكّان!',17.2,17.8)],17.88,4,0),
([('لَو',17.92,18.053),('عِندَك',18.08,18.373),('فِكرَة،',18.4,18.92),('شْواني',18.96,19.253),('العِنوان!',19.28,19.95)],19.957,4,.5)]
for i,(w,e,a,st) in enumerate(R): line('rapA2','A','rap',w,b(13+i,st),e,a,b(13+i,3))
# ---- 4) الهتاف
CA=[(.16,1.08),(1.552,2.32),(2.832,3.6),(4.032,4.70)]; CR=[(7.736,8.32),(8.672,9.28),(9.632,10.2),(10.512,11.1)]
for i in range(4):
    t=b(21+i//2,2*(i%2))
    line('chA','AR','chant',[('شْواني!',*CA[i])],t,CA[i][1]+.02)
    s,e=CR[i]; put(vox,norm(fade(SRC['ir'][int((s-.03)*SR):int((e+.02)*SR)])),t-.03,.6)
json.dump(dict(bpm=BPM,total=TOTAL,lines=W,cards=cards),open('timing.json','w'),ensure_ascii=False,indent=1)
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
last=23
for bar in range(last):
    full=bar>=13; story=8<=bar<13; intro=bar<8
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
    rif=rC if bar in(16,20,22) else (rB if bar%2 else rA)
    for bt,m in rif:
        if intro and bt%1: continue
        put(L,pluck(m,.9 if not intro else .7),b(bar,bt)+rng.normal()*.004,.5)
        if full: put(L,pluck(m-12,.8),b(bar,bt),.32)
for bar in(13,21):              # صعود قبل الراب والهتاف
    n=int(BAR*SR/2);put(M,bp(rng.normal(size=n),2500,9000)*np.linspace(0,1,n)**2.5,b(bar)-BAR/2,.1)
# الخاتمة: ضربة واحدة وعود يهدأ
put(M,K,b(23),1);put(M,C,b(23),.6)
for j,m in enumerate((50,57,62,66,69,74)): put(L,pluck(m,3.6,.5),b(23)+j*.045,.6)
for j,(bt,m) in enumerate(((2,69),(2.5,67),(3,66),(3.5,63),(4,62))): put(L,pluck(m,2.4),b(23,bt),.42)
# غرفة صغيرة
def room(x,d,g): n=int(d*4*SR);ir=bp(rng.normal(size=n),300,5000)*env(n,d);ir/=np.sqrt((ir**2).sum());return x+g*fftconvolve(x,ir)[:N]
L=room(bp(L,140),.22,.35)
v=bp(vox,95); 
for _ in range(1):               # ضاغط بسيط للصوت
    e=np.sqrt(np.maximum(sosfilt(butter(1,18,'lp',fs=SR,output='sos'),v**2),1e-9)); g=np.minimum(1,(.12/e)**.45); v=v*g
v=v+.22*bp(v,3000)               # وضوح
rap0=int(b(13)*SR)-2000; dl=np.zeros(N); k=int(.75*B*SR); dl[k:]=.16*bp(v,500,3500)[:-k]; dl[:rap0]*=.3
v=room(v,.10,.16)+dl
duck=1-.42*np.clip(np.sqrt(np.maximum(sosfilt(butter(1,5,'lp',fs=SR,output='sos'),vox**2),0))/.10,0,1)
mus=(M*.55+L*.75)
mus*=duck
d=int(.011*SR); Ls=mus+.0*L; Lr=mus.copy(); wd=bp(L*duck,400)*.18; Ls=Ls+wd; Lr[d:]=Lr[d:]+wd[:-d]*.9
st=np.stack([v*1.25+Ls*.62,v*1.25+Lr*.62],1); st[-int(.7*SR):]*=np.linspace(1,0,int(.7*SR))[:,None]
print('\nvox rms',20*np.log10(np.sqrt((v[rap0:rap0+20*SR]**2).mean())*1.25),'mus',20*np.log10(np.sqrt((mus[rap0:rap0+20*SR]**2).mean())*.62))
sf.write('/tmp/mix.wav',np.tanh(st*1.1)/1.1,SR)
subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/mix.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=9,aresample=44100','rap-mix.wav'],check=True)
sf.write('/tmp/vox.wav',v,SR)
