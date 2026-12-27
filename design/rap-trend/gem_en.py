"""صوت الراب الإنگليزي من Google AI Studio (Gemini 3.8 Flash TTS، صوت Enzo): أخذة وحدة، الأبيات أول شي وبعدها كلمات السؤال والجواب.
نطابقها مع أخذة vo_en.py (Kokoro) اللي نعرف توقيت مقاطعها، وبعدها نشد كل بيت حتى تنزل مقاطعه على الإيقاع.
python3 gem_en.py take.wav   ← vo-src/genrap.mp3 و genqa.mp3 والتوقيت في words.json"""
import sys,json,subprocess,numpy as np,librosa,soundfile as sf
from pedalboard import time_stretch
SR=24000; HOP=120; S16=60/74.44/4; NS=8
W=json.load(open('vo-src/words.json')); G=librosa.load(sys.argv[1],sr=SR)[0]
CUT=float(sys.argv[2]) if len(sys.argv)>2 else 30.0      # نهاية الراب وبداية السؤال والجواب
ref=lambda n: librosa.load(f'vo-src/{n}.mp3',sr=SR)[0]
def feat(x):
    m=librosa.feature.mfcc(y=x,sr=SR,n_mfcc=20,n_fft=1024,hop_length=HOP,n_mels=64); e=m[0]; m=m[1:]; m=(m-m.mean(1,keepdims=True))/(m.std(1,keepdims=True)+1e-6)
    e=np.clip((e-e.max())/200,-2,0)*2.5; d=librosa.feature.delta(m,width=5); return np.vstack([m,.7*d/(d.std(1,keepdims=True)+1e-6),3*e[None]])
def align(a,b):          # وقت بالمرجع ← وقت بأخذة Gemini
    p=librosa.sequence.dtw(feat(a),feat(b),metric='euclidean',step_sizes_sigma=np.array([[1,1],[1,2],[2,1],[1,0],[0,1]]),weights_mul=np.array([1,1.5,1.5,1.4,1.4]))[1][::-1]
    t=np.unique(p[:,0]); q=np.array([np.median(p[p[:,0]==k,1]) for k in t]); return lambda x: np.interp(np.asarray(x)*SR/HOP,t,q)*HOP/SR
def squash(x,words):     # نشيل السكتات الطويلة من المرجع حتى تقرب من الأخذة
    keep=np.zeros(len(x),bool)
    for _,a,c in words: keep[int((a-.1)*SR):int((c+.1)*SR)]=1
    cum=np.concatenate([[0],np.cumsum(keep)]); return x[keep],lambda t: cum[np.clip((np.asarray(t)*SR).astype(int),0,len(x))]/SR
if __name__=='__main__':
    for name,seg,off in(('enrap',G[:int(CUT*SR)],0),('enqa',G[int(CUT*SR):],CUT)):
        ws=W[name]; r,f=squash(ref(name),ws); al=align(r,seg); g=lambda t,al=al,f=f,off=off:al(f(t))+off
        W['g'+name]=[[w,round(float(g(a)),3),round(float(g(c)),3)] for w,a,c in ws]
        if name=='enrap': RA=lambda t,g=g: g(t)
    def warp(x,src,dst):     # x بين src[0] و src[-1]؛ كل نقطة تنزل بمكانها بـdst
        x=x[int(src[0]*SR):int(src[-1]*SR)]; n=len(x); t=np.arange(n)/SR+src[0]; r=np.interp(t,(np.array(src[1:])+src[:-1])/2,np.diff(src)/np.diff(dst)) if len(src)>2 else np.full(n,(src[1]-src[0])/(dst[1]-dst[0]))
        k=int(.03*SR); r=np.convolve(np.pad(r,k,'edge'),np.ones(2*k+1)/(2*k+1),'valid')
        y=time_stretch(x.astype(np.float32),SR,stretch_factor=r.astype(np.float64),high_quality=True,transient_mode='mixed',use_long_fft_window=False,preserve_formants=True)[0].astype(float)
        c=np.concatenate([[0],np.cumsum(1/r)])/SR; return y,(lambda u: np.interp(np.asarray(u)-src[0],np.arange(n+1)/SR,c)),r
    def edge(x,a=.004,c=.04):
        x=x.copy(); a=int(a*SR); c=int(c*SR); x[:a]*=np.linspace(0,1,a); x[-c:]*=np.linspace(1,0,c); return x
    # ---- الأبيات
    gw=W['genrap']; T0=W['enrap_t0']; ew=W['enrap']; out=np.zeros(int(T0[-1]*SR)+5*SR); nw=[]
    for i,t0 in enumerate(T0):
        nx=T0[i+1]-.5 if i<7 else 1e9; ix=[j for j,q in enumerate(ew) if t0-.5<q[1]<nx]; g0=gw[ix[0]][1]; g1=gw[ix[-1]][2]
        prev=gw[ix[0]-1][2] if i else 0; nxt=gw[ix[-1]+1][1] if i<7 else CUT; a=max(prev+.01,g0-.09); z=min(nxt-.03,g1+.16)
        sl=[s for s in range(0,16,2) if t0+s*S16<ew[ix[-1]][2]-.12]; src=[float(RA(t0+s*S16)) for s in sl]; dst=[t0+s*S16 for s in sl]
        pre=min(src[0]-a,.16); a=src[0]-pre; post=min((z-src[-1])*.92,t0+16.5*S16-dst[-1]); tg=np.array([dst[0]-pre]+dst+[dst[-1]+post]); d=tg.copy()
        for _ in range(8):       # نصحح حتى تنزل كل نقطة بالضبط
            q=[a]+src+[z]; y,m,r=warp(G,q,d); d=d+(tg-tg[0])-np.array([float(m(u)) for u in q]); d=np.maximum.accumulate(d+np.arange(len(d))*1e-6)
        sh=t0-float(m(src[0])); y=edge(y/np.abs(y).max()*.8); at=int(sh*SR); out[at:at+len(y)]+=y
        err=[round(float(m(u))+sh-d,3) for u,d in zip(src,dst)]; print(i+1,'سرعة %.2f–%.2f'%(r.min(),r.max()),'انحراف',err,'طول',round(len(y)/SR,2))
        nw+=[[ew[j][0],round(float(m(gw[j][1]))+sh,3),round(float(m(gw[j][2]))+sh,3)] for j in ix]
    W['genrap']=nw; W['genrap_t0']=T0
    # ---- السؤال والجواب: كل عبارة لحالها، وتنضغط شوية إذا أطول من مكانها
    qw=W['genqa']; eq=W['enqa']; P=((0,4),(4,5),(5,7),(7,8),(8,9),(9,10),(10,11),(11,15)); buf=[np.zeros(SR//4)]; t=.25; nw=[]
    for i,j in P:
        a=max(qw[i][1]-.06,(qw[i-1][2]+.02) if i else CUT); z=min(qw[j-1][2]+.12,len(G)/SR,qw[j][1]-.03 if j<15 else 1e9); r=max(1.,(qw[j-1][2]-qw[i][1])/((eq[j-1][2]-eq[i][1])*1.12)); y,m,_=warp(G,[a,z],[0,(z-a)/r])
        y=edge(y/np.abs(y).max()*.8); buf+=[y,np.zeros(SR//2)]; nw+=[[w,round(t+float(m(b)),3),round(t+float(m(c)),3)] for w,b,c in qw[i:j]]; t+=len(y)/SR+.5; print(qw[i][0],'×%.2f'%r)
    W['genqa']=nw
    for n,x in(('genrap',out),('genqa',np.concatenate(buf))):
        sf.write(f'/tmp/{n}.wav',x,SR); subprocess.run(['ffmpeg','-v','error','-y','-i',f'/tmp/{n}.wav','-b:a','192k',f'vo-src/{n}.mp3'],check=True)
    json.dump(W,open('vo-src/words.json','w'),ensure_ascii=False)
