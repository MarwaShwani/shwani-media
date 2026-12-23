"""راب شواني، نسخة الترند (t عراقي، kt سوراني): الراب مُغنّى على نغمات فا صغير بصوت عميق، والختام ببيت الراب.
مبني على النسخة الطويلة بإيقاع ترند ديسمبر: 74.44 نبضة، ضربة على كل نبضة، مقام حجاز على دو / فا صغير.
الموسيقى مؤلفة ومولّدة هنا (نفس السرعة والأسلوب، لحن خاص بنا). التشغيل: python3 audio_long.py l (عراقي) | kl (سوراني) | l2 / kl2 (أسرع وأقوى حسب مراجعة جيميناي)
قاعدة الراب: كل جملة بار واحد: الشطر الأول على النبضة 1، الثاني على النبضة 3، وكلمة القافية على النبضة 4."""
import sys, json, subprocess, numpy as np, soundfile as sf
from pedalboard import time_stretch
from scipy.signal import butter, sosfilt, sosfiltfilt, fftconvolve
SR=44100; X='-'+sys.argv[1]; KU=X[1]=='k'; V2=X[-1]=='2'; BPM=(88 if KU else 92) if V2 else 74.44; B=60/BPM; BAR=4*B; rng=np.random.default_rng(11)
ST,RB,CB,LB=6,11,19,19; RE=CB+2; SPD=1; TOTAL=round(LB*BAR+3.4,1); N=int(TOTAL*SR); b=lambda bar,beat=0: bar*BAR+beat*B
def load(n):
    f=f'/tmp/L{n}{X}.wav'; subprocess.run(['ffmpeg','-v','error','-y','-i',f'vo-src/{n}.mp3','-ac','1','-ar',str(SR),f],check=True); return sf.read(f)[0]
TT=json.load(open('vo-src/words.json')); SRC={n:load(n) for n in ('en','ir','rap1','rap2','rap3','own2','emp1','ken1','kir1','kir2','krap1','krap2')}
import pyworld as pw, parselmouth
def analyse(x,lo=80,hi=420):       # تحليل الصوت: نغمة وطيف وخشونة كل 5 ملي ثانية
    x=x.astype(float); f,t=pw.dio(x,SR,f0_floor=lo,f0_ceil=hi,frame_period=5); f=pw.stonemask(x,f,t,SR); return f,pw.cheaptrick(x,f,t,SR),pw.d4c(x,f,t,SR)
def warpf(sp,k):                   # k<1 صوت أعمق
    n=sp.shape[1]; i=np.minimum(np.arange(n)/k,n-1); a=i.astype(int); z=np.minimum(a+1,n-1); w=i-a; return np.ascontiguousarray(np.exp(np.log(sp[:,a]+1e-16)*(1-w)+np.log(sp[:,z]+1e-16)*w))
def deepen(x,semi,k,flat=1):       # خفض الصوت، flat يقلل التنغيم المبالغ
    f,sp,ap=analyse(x); v=f>0; m=np.exp(np.log(f[v]).mean()); f[v]=m*(f[v]/m)**flat*2**(semi/12); y=pw.synthesize(f,warpf(sp,k),ap,SR,5); return y[:len(x)]*rms(x)/(rms(y)+1e-9)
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
for n,c in dict(en=(-8,.88,.8),own2=(-13,.86,.6),ken1=(-8,.88,.8),ir=(-5,.94,.8),kir1=(-5,.94,.8),kir2=(-5,.94,.8)).items(): SRC[n]=deepen(SRC[n],*c)
BOOST={'done!':2.4,'website…':1.35,'Iraqi?':1.5,'A':1.5,'lot?':1.4,'Now?':1.4,'Easy?':1.4,'Shop?':1.3,'Done?':1.4,'this!':1.3,'زۆر!':1.4,'ئێستا!':1.3}   # كلمات تغطيها الموسيقى
def level(y,ws,names=()):                 # توازن كل كلمة على حدة
    g=[np.clip((.13/r)**.95,.4,8) if (r:=rms(y[max(0,int(a*SR)):int(c*SR)])) else 1 for a,c in ws]; g=[x*(BOOST.get(n,1)) for x,n in zip(g,names or ['']*len(g))]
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
# ---- 3) الراب المُغنّى
if KU:
    R=['هەموو ڕۆژێ ئەڵێم سبەی، هیلاک و شەکەتی ژیان!','دوکانم بێ لۆگۆیە، دەرگای ڕووت و بێ نیشان!','بیرۆکە زۆرە لە سەرمدا، ماومەتەوە حەیران!','نامەم نارد بۆ شوانی، هەموویم باس کرد بۆیان!',
    'وتیان: ئاسانە کاکە، دڵخۆش بە و شادمان!','لۆگۆ و براند و وێبسایت، کاری هونەرمەندان!','تەواو! دوکانەکەم بوو بە جوانترین دوکان!','بیرۆکەت هەیە؟ شوانی ناونیشان!']; TAKE=['krap2']*8
else:
    R=['كِل يُوم أَگُول باچِر، وآني تَعبان!','مَحَلّي بَلا شِعار، والباب عِريان!','هْوايَه أَفكار بْراسي، وآني حَيران!','دَزّيت لِـ شْواني هَسَّه، حْچيت اللي چان!',
    'گالَوا: سَهلَة عْيوني، خَلّيك فَرحان!','شِعار، وهَوِيَّة، ومَوقِع، شُغُل فَنّان!','خِلَص! صار المَحَل أَحلى دُكّان!','لَو عِندَك فِكرَة، شْواني العِنوان!']; TAKE=['rap3']*5+['rap2']+['rap3']*2
R=[r.split(' ') for r in R]; AT=[sum(map(len,R[:i])) for i in range(9)]; s16=B/4
# لحننا: نغمة لكل ثُمن (8 بالبار)، فا صغير، خطوات قريبة ونزلة بآخر كل سطر؛ آخر نغمتين لكلمة القافية
NOTE=[(53,55,56,56,58,58,56,55),(58,58,56,55,56,55,53,53),(60,60,60,61,60,58,58,56),(61,60,58,58,56,55,55,53),
      (60,60,61,60,58,58,56,58),(56,58,60,58,56,56,55,55),(53,56,60,60,61,60,58,60),(61,60,58,56,58,56,55,53)]
KEY=int(sys.argv[2]) if len(sys.argv)>2 else 0
def nucleus(x,a,c):              # بداية حرف المد «ـا» في كلمة القافية
    h=int(.005*SR); e=np.array([np.sqrt((x[int(q*SR):int(q*SR)+2*h]**2).mean()) for q in np.arange(a,c,.005)]); e=np.convolve(e,np.ones(5)/5,'same')
    p=len(e)*2//5+e[len(e)*2//5:int(len(e)*.9)].argmax(); i=p
    while i>1 and e[i]>.5*e[p]: i-=1
    return a+i*.005
FM=.88; low=np.zeros(N); GANG=[]; REP=[]
for i in range(8):
    k=TAKE[i]; at=AT[i]; x=SRC[k]; W0=[list(w) for w in TT[k][at:at+len(R[i])]]; h=int(.01*SR)
    e=lambda q:np.sqrt((x[int(q*SR):int(q*SR)+h]**2).mean()) if 0<q<len(x)/SR-.02 else 0
    for j,w in enumerate(W0):    # بداية الصوت الحقيقية بعد السكتات
        if j==0 or R[i][j-1][-1] in '،؟:!':
            m=max(W0[j-1][2]-.04 if j else 0,w[1]-.35)
            while w[1]>m and max(e(w[1]-.01),e(w[1]-.02),e(w[1]-.03))>.004: w[1]-=.01
    if i==7:                     # «لو عندك فكرة» / «بیرۆکەت هەیە؟» مرتين حتى يمتلئ البار
        r2=2 if KU else 3; a,c=W0[0][1]-.02,W0[r2-1][2]+.03; x=np.concatenate([x[int(a*SR):int(c*SR)],x[int(a*SR):]]); d=c-a; W0=[[w[0],w[1]-a,w[2]-a] for w in W0[:r2]]+[[w[0],w[1]-a+d,w[2]-a+d] for w in W0]; R[i]=R[i][:r2]+R[i]
    for w in W0: w[2]=min(w[2],len(x)/SR-.04)
    end=W0[-1][2]; lim=TT[k][at+len(R[i])][1]-.03 if i<7 else len(x)/SR-.03
    while end<min(lim,W0[-1][2]+.3) and e(end)>.006: end+=.01
    nu=nucleus(x,W0[-1][1],end); s=W0[0][1]-.03
    y=level(x[int(max(s,0)*SR):int((end+.03)*SR)],[(a-s,c-s) for _,a,c in W0]); f,sp,ap=analyse(y)
    # توزيع الكلمات على شبكة 1/16: السكتات تنقصر، والمد الأخير على النبضة 4
    on=[w[1] for w in W0]; nat=[0]
    for j in range(1,len(W0)): nat.append(nat[-1]+on[j]-on[j-1]-max(0,on[j]-W0[j-1][2]-.05))
    Dn=nat[-1]+nu-on[-1]; s0=min(range(1,7),key=lambda q:abs(np.log((12-q)*s16/Dn))+.05*(q-1)**2); u=(12-s0)*s16/Dn; sl=[s0]
    for j in range(1,len(nat)): q=s0+nat[j]*u/s16; q=round(q*2)/2 if KU else round(q); sl.append(max(sl[-1]+(.5 if KU else 1),q))
    T0=b(RB+i); hold=(15.6 if i%2==0 else 16.4)*s16
    # نقاط المصدر ← الهدف
    A=[s]; Z=[sl[0]*s16-.03]
    for j in range(len(W0)):
        if j and on[j]-W0[j-1][2]>.06: A.append(W0[j-1][2]+.02); Z.append(max(Z[-1]+.02,sl[j]*s16-.035)); A.append(on[j]-.015); Z.append(sl[j]*s16-.005 if sl[j]*s16-.005>Z[-1] else Z[-1]+.01)
        else: A.append(on[j]); Z.append(sl[j]*s16)
    v1=nu+.05; v2=max(v1+.04,nu+.45*(end-nu)); A+=[nu,v1,v2,end+.02]; Z+=[12*s16,12*s16+.05,max(12*s16+.06,hold-(end-v2)),hold+.02]
    keep=[0]
    for q in range(1,len(A)):
        if A[q]>A[keep[-1]]+.004 and Z[q]>Z[keep[-1]]+.004: keep.append(q)
    A=np.array(A)[keep]; Z=np.array(Z)[keep]
    tt=np.arange(Z[0],Z[-1],.005); fi=(np.interp(tt,Z,A)-s)/.005; fi=np.clip(fi,0,len(f)-1.001); a0=fi.astype(int); w=fi-a0
    lsp=np.log(sp+1e-16); S=np.exp(lsp[a0]*(1-w[:,None])+lsp[np.minimum(a0+1,len(f)-1)]*w[:,None]); P=ap[a0]; voiced=f[a0]>0
    # النغمة: كل ثُمن نغمة، والتبديل على أقرب بداية كلمة، مع انزلاق قصير
    note=NOTE[i]; ch=[q*2 for q in range(8)]; on2=np.array(sl)
    for q in range(1,8):
        d=on2-ch[q]; z=np.abs(d).argmin()
        if abs(d[z])<=1: ch[q]=float(on2[z])
    ch[6]=12; ch[7]=14
    M0=np.array(note,float)[np.clip(np.searchsorted(np.array(ch)*s16,tt+.012,'right')-1,0,7)]; g=9; M0=np.convolve(np.pad(M0,g,'edge'),np.hanning(2*g+1)/np.hanning(2*g+1).sum(),'same')[g:-g]
    of=f[a0]; lf=np.where(of>0,12*np.log2(np.maximum(of,1)/440)+69,np.nan); mu=np.nanmedian(lf); dev=np.nan_to_num(np.clip(lf-mu,-6,6)); vib=.18*np.sin(2*np.pi*5.2*tt)*np.clip((tt-12*s16-.25)/.25,0,1)
    mid=M0+KEY+.05*dev+vib; F=np.where(voiced,440*2**((mid-69)/12),0)
    o=pw.synthesize(F,warpf(S,FM),P,SR,5); o2=pw.synthesize(F/2 if KEY>-9 else F*2,warpf(S,.86),P,SR,5); ref=rms(o)+1e-9
    put(vox,fade(o*.13/ref,.004,.04),T0+Z[0]); put(low,fade(o2*.13/(rms(o2)+1e-9),.004,.04),T0+Z[0]+.006)
    fw=lambda q:float(np.interp(q,A,Z)); wd=[[n,round(T0+fw(on[j]),3),round(T0+(fw(W0[j+1][1])-.02 if j+1<len(W0) else hold),3)] for j,n in enumerate(R[i])]
    if i==3 and not KU: wd=wd[:1]+[['لِشْواني',wd[1][1],wd[2][2]]]+wd[3:]
    W.append(dict(who='A',kind='rap',t=wd[0][1],words=wd,i=i)); SPAN.append(('rap',R[i][0],T0+Z[0],T0+hold,[round(u,2)])); REP.append((i,at+len(R[i])-1,T0+hold)); GANG.append((i,len(TT[k])-1 if i==7 else at+len(R[i])-1,T0+sl[-1]*s16,hold))
    print('سطر',i+1,'تمديد',round(u,2),'خانات',sl)
SPAN.sort(key=lambda q:q[2])
o=dict(g=True,k=KU,long=True,re=b(LB)+9,st=b(ST),rb=b(RB),cb=b(CB),lb=b(LB),ok=round(OK,3),bpm=BPM,total=TOTAL,lines=sorted(W,key=lambda l:l['t']),cards=cards)
# ---- الموسيقى: بيس منزلق مع وتر منقور يعزف نفس الجملة، طبل عميق على كل نبضة، سنير على 2 و4
KICK=np.zeros(N); SN=np.zeros(N); H=np.zeros(N); BS=np.zeros(N); L=np.zeros(N); PAD=np.zeros(N); env=lambda n,d:np.exp(-np.arange(n)/SR/d); hz=lambda m:440*2**((m-69)/12)
def boom(d=.13):
    n=int(.62*SR);t=np.arange(n)/SR;f=46+80*np.exp(-t/.05)+420*np.exp(-t/.014);return fade(np.tanh(1.5*np.sin(2*np.pi*np.cumsum(f)/SR)*env(n,d))+.7*bp(rng.normal(size=n),400,9000)*env(n,.007),.001,.05)
def snare():
    n=int(.25*SR);t=np.arange(n)/SR;f=158+60*np.exp(-t/.015);return .9*np.sin(2*np.pi*np.cumsum(f)/SR)*env(n,.06)+.5*bp(rng.normal(size=n),900,9000)*env(n,.045)
def hat(d): n=int(.14*SR);return bp(rng.normal(size=n),7000)*env(n,d)
def slide(ms,d,sus=.3):                 # بيس 808: ms=[(وقت، نغمة)] بانزلاق بين النغمات
    n=int(d*SR);t=np.arange(n)/SR;m=np.full(n,float(ms[0][1]))
    for (a,p),(z,q) in zip(ms,ms[1:]): m+=(q-p)/(1+np.exp(-np.clip((t-z)/.012,-50,50)))
    ph=2*np.pi*np.cumsum(hz(m))/SR; y=np.sin(ph)+1.1*np.sin(2*ph)+.45*np.sin(3*ph)+.25*np.sin(4*ph); y*=.62; amp=np.zeros(n)
    for a,_ in ms: i=int(a*SR); amp[i:]=sus+(1-sus)*np.exp(-t[:n-i]/.28)
    return fade(np.tanh(1.2*y*amp),.006,.05)
def pluck(m,d=.8,br=4200,dc=.3):
    n=int(d*SR);P=max(2,round(SR/hz(m)-.5));z=bp(rng.uniform(-1,1,P),None,br,1);z-=z.mean();y=np.zeros(n+P+1);y[:P]=z
    for i in range(P,n,P-1): k=min(P-1,n-i);y[i:i+k]=.9965*.5*(y[i-P:i-P+k]+y[i-P+1:i-P+1+k])
    return fade(y[:n]*env(n,dc),.001,.04)
def reed(ms,d):                  # زورنة/ناي: جملة متصلة مع انزلاق واهتزاز
    n=int(d*SR);t=np.arange(n)/SR;m=np.full(n,float(ms[0][1]))
    for (a,p),(z,q) in zip(ms,ms[1:]): m+=(q-p)/(1+np.exp(-np.clip((t-z)/.014,-50,50)))
    m=m+.35*np.sin(2*np.pi*5.6*t)*np.clip((t-.1)/.3,0,1); ph=2*np.pi*np.cumsum(hz(m))/SR
    return fade(bp(sum(np.sin(k*ph)/k**(.9 if k>1 else 1.2) for k in range(1,12)),350,5000),.03,.08)*.25
BO,SNR,H1,H2=boom(),snare(),hat(.018),hat(.055)
RIFF=[(0,29),(3,29),(6,36),(8,32),(12,34),(14,32),(16,36),(19,37),(22,36),(24,34),(28,32),(30,31)]      # جملتنا على بارين بالـ1/16
CHORD={29:(53,60,65),36:(55,60,64),32:(56,60,63),34:(58,61,65),37:(56,61,65),31:(55,58,64)}
def stab(t,m,g,top=1):
    put(L,pluck(m+12,.9),t,g*1.5); put(L,pluck(m+24,.8),t,g*.6)
    if top: [put(L,pluck(c,.7,5200,.22),t+.004*j,g*.38) for j,c in enumerate(CHORD[m])]
def riff(T,g,sel=None,pl=.5,sus=.3):
    ev=[(i,m) for i,m in RIFF if sel is None or i in sel]
    for part in((0,16),(16,32)):
        e2=[(i,m) for i,m in ev if part[0]<=i<part[1]]
        if e2: a=e2[0][0]; put(BS,slide([((i-a)*s16,m) for i,m in e2],(part[1]-a)*s16-.02,sus),T+a*s16,g)
    for i,m in ev: stab(T+i*s16+rng.normal()*.0015,m,pl)
for bar in range(LB):
    T0=b(bar); q=lambda i:T0+i*s16+rng.normal()*.002
    if bar>=RB:
        r=bar-RB
        if r%2==0: riff(T0,.5,None,.5)
        for i in(0,4,8,12): put(KICK,BO,T0+i*s16,1. if i%8==0 else .5)
        for i in(4,12): put(SN,SNR,T0+i*s16,.6)
        for i in range(0,16,2): put(H,H2 if i%8==6 else H1,q(i),.2 if i%4==0 else .3)
        for i in(3,7,11,15): put(H,H1,q(i),.12)
        if r%4==3: put(KICK,BO,T0+10*s16,.8); put(KICK,BO,T0+14*s16,.9)
        if r%4==1:               # جواب قصير بنهاية السطر الثاني
            put(PAD,reed([(0,77),(s16,75),(2*s16,73)],3*s16),T0+13*s16,.4)
    elif bar>=ST:                # القصة: وتر متباعد وضربة واحدة أول البار
        r=bar-ST
        put(KICK,BO,T0,.8); T=T0-(16*s16 if r%2 else 0); sel=(0,12,14) if r%2==0 else (16,24,30)
        riff(T,.36,sel,.6,.04)
        if r%2: put(SN,SNR,T0+12*s16,.22)
    elif bar>=1:                 # المقدمة: نفس الجملة خفيفة
        r=bar-1
        put(KICK,BO,T0,.8); 
        if bar>=2: put(KICK,BO,T0+8*s16,.7); put(SN,SNR,T0+12*s16,.25); [put(H,H1,q(i),.16) for i in(2,6,10,14)]
        T=T0-(16*s16 if r%2 else 0); riff(T,.4,(0,6,12) if r%2==0 else (16,22,28,30),.55,.06)
    else: riff(T0,.34,(8,14),.5,.06)
T=b(RB); put(PAD,reed([(0,72),(2*s16,73),(3*s16,72),(4*s16,70),(6*s16,68),(7*s16,67)],8*s16),T-8*s16,.32)          # دخلة الراب
for i in(4,5,6,7): put(SN,SNR,T-(8-i)*s16,.1+.06*(i-4))
n=int(b(CB-RB)*SR); t=np.arange(n)/SR; pad=sum(a*np.sin(2*np.pi*hz(m)*t+p)*(1+.15*np.sin(2*np.pi*.3*t+p)) for m,a,p in((41,.5,0),(48,.45,1),(53,.4,2),(60,.3,.7),(72,.08,1.9))); put(PAD,fade(pad,.3,.2),b(RB),.05)
for i in(4,6): put(PAD,reed([(0,(72,75)[i==6]),(3*s16,(70,73)[i==6]),(5*s16,(68,72)[i==6])],8*s16),b(RB+i),.15)
cut=int(b(LB)*SR);k=int(.02*SR)
for q in(BS,L,PAD,KICK,SN,H): q[cut-k:cut]*=np.linspace(1,0,k); q[cut:]=0
put(KICK,BO,b(LB),1.1);put(SN,SNR,b(LB),.5);put(BS,slide([(0,29)],1.6),b(LB),.5)
for j,m in enumerate((41,53,60,65,68,72)): put(L,pluck(m,2.6,5000,.9),b(LB)+j*.03,.55)
put(PAD,reed([(0,72),(B*.5,73),(B*.75,72),(B,70),(B*1.5,68),(B*2,65)],3*B),b(LB)+.75*B,.42); put(KICK,BO,b(LB)+2*B,.6)
def room(x,d,g): n=int(d*4*SR);ir=bp(rng.normal(size=n),300,5000)*env(n,d);ir/=np.sqrt((ir**2).sum());return x+g*fftconvolve(x,ir)[:N]
lp=lambda x,f:sosfilt(butter(1,f,'lp',fs=SR,output='sos'),x)
L=room(bp(L,90),.16,.22); SN=room(SN,.09,.18); PAD=room(PAD,.35,.35)
# الصوت: ضغط وتشبّع خفيف مثل أوتوتيون، وطبقة أوكتاف أوطأ، ومضاعفة يمين ويسار
def comp(v,th=.11,r=.45): e=np.sqrt(np.maximum(lp(v**2,18),1e-9)); return v*np.minimum(1.6,(th/e)**r)
v=comp(comp(bp(vox,75)),.13,.4); v=v+.15*bp(v,5000,14000)-.3*bp(v,900,3800); lo2=comp(bp(low,55,2600))
v=np.tanh(1.9*v)/1.9*1.05; LOW=.6; v=v+LOW*lo2; v=room(v,.07,.07)
rapm=np.zeros(N); rapm[int((b(RB)-.1)*SR):int((b(LB)+.6)*SR)]=1; d8=int(3*s16*SR); ec=np.zeros(N); ec[d8:]=bp(v*rapm,500,3500)[:-d8]*.10
dbl=np.zeros((N,2)); a0,a1=int(b(RB)*SR)-2000,int((b(LB)+.6)*SR); seg=bp(vox[a0:a1],180).astype(np.float32)
for c,(ps,dl) in enumerate(((.13,.014),(-.13,.021))): y=time_stretch(seg,SR,pitch_shift_in_semitones=ps)[0]; y=y[:N-a0-int(dl*SR)]; dbl[a0+int(dl*SR):a0+int(dl*SR)+len(y),c]+=.34*y
dbl+=ec[:,None]
act=np.clip(np.sqrt(np.maximum(lp(vox**2,6),0))/.05,0,1); act=np.maximum(act,np.roll(act,-int(.05*SR))); zp=lambda x,lo,hi:sosfiltfilt(butter(1,(lo,hi),'bp',fs=SR,output='sos'),x)
GK,GS,GH,GB,GL,GP=.95,.75,.5,.62,.62,.8
side=1-.35*np.convolve(np.abs(KICK)>.05,np.ones(int(.06*SR))/int(.06*SR),'same')
mel=BS*GB*side+L*GL+PAD*GP; mel-=.62*act*zp(mel,350,4200); dr=KICK*GK+SN*GS+H*GH; dr-=.35*act*zp(dr,500,4500)
mus=mel+dr; d=int(.011*SR); wd=bp(L*(1-.5*act),400)*.45; wd2=np.zeros(N); wd2[d:]=wd[:-d]; wh=.5*(H*GH); Ls=mus+wd-wd2*.6+wh; Lr=mus+wd2-wd*.6-wh*.6; GM=float(sys.argv[3]) if len(sys.argv)>3 else .6
st=np.stack([(v+dbl[:,c])*1.25+m*GM for c,m in enumerate((Ls,Lr))],1)
def master(y):                   # توازن الترددات النهائي قريب من توازن الترند
    F=np.fft.rfft(y); f=np.fft.rfftfreq(len(y),1/SR); return np.fft.irfft(F*10**(np.interp(np.log2(np.maximum(f,20)),np.log2([20,50,120,300,680,1400,3200,7000,12000,20000]),[0,1,2.2,.3,-1.5,-2.2,-1,.8,2.2,2])/20),len(y))
st=np.stack([master(st[:,c]) for c in(0,1)],1); st[-int(.7*SR):]*=np.linspace(1,0,int(.7*SR))[:,None]
sf.write(f'/tmp/mix{X}.wav',np.tanh(st*1.05)/1.05,SR); sf.write(f'/tmp/vox{X}.wav',v,SR); sf.write(f'/tmp/mus{X}.wav',mus*GM,SR)
subprocess.run(['ffmpeg','-v','error','-y','-i',f'/tmp/mix{X}.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=9,aresample=44100',f'rap-mix{X}.wav'],check=True)
h=SR//30; q=np.array([np.sqrt((v[i:i+h]**2).mean()) for i in range(0,N-h,h)]); q=np.minimum(1,(q/np.percentile(q,96))**.8)
json.dump(o,open(f'timing{X}.json','w'),ensure_ascii=False,indent=1); o['env']=[round(float(x),2) for x in q]; open(f'data{X}.js','w').write('window.D='+json.dumps(o,ensure_ascii=False))
