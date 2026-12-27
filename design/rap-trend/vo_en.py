"""صوت الراب الإنگليزي بنموذج Kokoro المفتوح (kokoro-onnx 0.7، النموذج kokoro-v1.0 من إصدارات GitHub، رخصة Apache 2.0).
نتحكم بمدة كل صوت قبل التوليد: بداية كل مقطع صوتي (حرف العلة) تقع على جزء 1/16 من البار، فيطلع راب على الإيقاع بلا تمديد.
python3 vo_en.py <مجلد النموذج> [صوت]   ← vo-src/enrap.mp3 و enqa.mp3 وتوقيت الكلمات في words.json"""
import sys, json, os, subprocess, numpy as np, onnx, onnxruntime as rt, soundfile as sf
from onnx import helper, TensorProto
from kokoro_onnx import Kokoro
KD=sys.argv[1]; VOICE=sys.argv[2] if len(sys.argv)>2 else 'am_fenrir'; SR=24000; HOP=600; S16=60/74.44/4; V='AIOWYæɑɔəɛɜɪiʊuʌᵊɚ'
P=f'{KD}/kokoro-rap.onnx'
if not os.path.exists(P):        # نخلي المدد مدخلاً ونبرة الصوت قابلة للتوسيع
    m=onnx.load(f'{KD}/kokoro-v1.0.onnx'); g=m.graph; C='/encoder/Clip_output_0'; F='/encoder/F0_proj/Conv_output_0'
    for n in g.node:
        for i,x in enumerate(n.input):
            if x==C: n.input[i]='dur_used'
            if x==F: n.input[i]='f0_used'
    g.node.extend([helper.make_node('Where',['use_dur','dur',C],['dur_used'])]); fi=[i for i,n in enumerate(g.node) if F in n.output][0]
    ns=[helper.make_node('Clip',[F,'f0_min'],['f0c']),helper.make_node('Div',['f0c','f0_mid'],['f0r']),helper.make_node('Pow',['f0r','f0_exp'],['f0p']),helper.make_node('Mul',['f0p','f0_out'],['f0x']),
        helper.make_node('Greater',[F,'f0_min'],['f0v']),helper.make_node('Where',['f0v','f0x',F],['f0_used'])]
    for j,n in enumerate(ns): g.node.insert(fi+1+j,n)
    w=g.node.pop(); ci=[i for i,n in enumerate(g.node) if C in n.output][0]; g.node.insert(ci+1,w)
    g.input.extend([helper.make_tensor_value_info('use_dur',TensorProto.BOOL,[1]),helper.make_tensor_value_info('dur',TensorProto.FLOAT,None)]+[helper.make_tensor_value_info(k,TensorProto.FLOAT,[1]) for k in('f0_min','f0_mid','f0_exp','f0_out')])
    g.output.extend([helper.make_tensor_value_info(C,TensorProto.FLOAT,None),helper.make_tensor_value_info(F,TensorProto.FLOAT,None)]); onnx.save(m,P)
K=Kokoro(f'{KD}/kokoro-v1.0.onnx',f'{KD}/voices-v1.0.bin'); S=rt.InferenceSession(P); vocab=K.tokenizer.vocab; ST=K.voices[VOICE]
def run(ph,dur=None,speed=1.,mid=None,ex=1.,out=None):
    t=[0]+[vocab[c] for c in ph]+[0]; f=lambda x:np.array([x],np.float32)
    o=S.run(None,{'tokens':np.array([t],np.int64),'style':ST[len(ph)-1].astype(np.float32),'speed':f(speed),'use_dur':np.array([dur is not None]),'dur':np.ones(1,np.float32) if dur is None else dur.astype(np.float32),
        'f0_min':f(50),'f0_mid':f(mid or 100),'f0_exp':f(ex),'f0_out':f(out or mid or 100)})
    return [np.asarray(q) for q in o]
def parse(l):                    # «كلمة|نطق.نطق» والنقطة تفصل المقاطع
    W=[];ph='';syl=[]
    for tok in l.split():
        w,p=tok.split('|'); a=len(ph)
        for s in p.split('.'):
            v=next(i for i,c in enumerate(s) if c in V); syl.append(len(ph)+v); ph+=s
        W.append([w,a,len(ph)]); ph+=(w[-1] if w[-1] in ',!?' else '')+' '
    return W,ph.rstrip(),syl
def rap(l,slots=None):
    W,ph,syl=parse(l); slots=slots or list(range(len(syl))); a0,d0=run(ph)[:2]; shape=d0.shape; d=d0.ravel().copy(); f0=run(ph)[2].ravel(); mid=np.median(f0[f0>60])
    LEAD=14; T=[round((LEAD*HOP/SR+s*S16)*SR/HOP) for s in slots]; y=[i+1 for i in syl]      # +1: رمز البداية
    q=d.copy(); q[0]=max(1,T[0]-d[1:y[0]].sum())
    for a,b,n in zip(y,y[1:],np.diff(T)):          # من علة إلى علة: الحروف الساكنة قريبة من طولها الطبيعي والعلة تأخذ الباقي
        c=np.minimum(d[a+1:b],np.array([1 if ph[i-1] in ' ,!?ˈˌ' else 4 for i in range(a+1,b)])); r=n-c.sum()
        while r<3 and c.max()>1: c[c.argmax()]-=1; r+=1
        q[a]=max(2,r); q[a+1:b]=c
    q[y[-1]]=max(11,min(15,d[y[-1]]*1.4)); q[y[-1]+1:]=np.minimum(d[y[-1]+1:],4)
    x=run(ph,q.reshape(shape),mid=mid,ex=1.45,out=mid*1.04)[0].ravel(); c=np.concatenate([[0],np.cumsum(q)])*HOP/SR
    print(ph,'| أقصر علة',int(q[y].min()),'مدد',np.diff(T)); return x,[[w,float(c[a+1]),float(c[b+1])] for w,a,b in W],float(c[y[0]])
def say(l,speed=1.):
    W,ph,syl=parse(l); o=run(ph,speed=speed); f0=o[2].ravel(); mid=np.median(f0[f0>60]); x,d=run(ph,speed=speed,mid=mid,ex=1.4,out=mid*1.06)[:2]; c=np.concatenate([[0],np.cumsum(d.ravel())])*HOP/SR
    return x.ravel(),[[w,float(c[a+1]),float(c[b+1])] for w,a,b in W],0
RAP=["Every|ˈɛv.ɹi day|dˈA I|I said|sˈɛd “tomorrow”,|tə.mˈɑ.ɹO I|I was|wʌz stuck|stˈʌk and|ænd feeling|fˈi.lɪŋ slow!|slˈO",
"Had|hˈæd a|ə shop|ʃˈɑp without|wɪð.ˈWt a|ə logo,|lˈO.ɡO had|hˈæd a|ə door|dˈɔɹ that|ðæt didn't|dˈɪd.ᵊnt show!|ʃˈO",
"Got|ɡˈɑt a|ə hundred|hˈʌn.dɹəd big|bˈɪɡ ideas,|I.dˈi.əz didn't|dˈɪd.ᵊnt know|nˈO which|wɪʧ way|wˈA to|tu go!|ɡˈO",
"So|sˈO I|I sent|sˈɛnt a|ə text|tˈɛkst to|tu SHWANI,|ʃwˈɑ.ni told|tˈOld them|ðəm all|ˈɔl they|ðA need|nˈid to|tu know!|nˈO",
"And|ˈænd they|ðA said:|sˈɛd it's|ɪts easy,|ˈi.zi brother,|bɹˈʌ.ðəɹ sit|sˈɪt back|bæk and|ˈænd enjoy|ɛn.ʤˈY the|ðə show!|ʃˈO",
"Got|ɡˈɑt a|ə logo,|lˈO.ɡO brand,|bɹˈænd and|ænd website,|wˈɛb.sIt now|nˈW my|mI business|bˈɪz.nəs got|ɡˈɑt a|ə glow!|ɡlˈO",
"Now|nˈW it's|ɪts done!|dˈʌn My|mI little|lˈɪ.tᵊl shop|ʃˈɑp is|ɪz shining|ʃˈI.nɪŋ best|bˈɛst in|ɪn all|ˈɔl the|ðə row!|ɹˈO",
"If|ˈɪf you|ju got|ɡˈɑt a|ə big|bˈɪɡ idea,|I.dˈi.ə SHWANI's|ʃwˈɑ.niz here,|hˈɪɹ just|ʤʌst say|sˈA hello!|hə.lˈO"]
QA=["English|ˈɪŋ.ɡlɪʃ is|ɪz easy,|ˈi.zi right?|ɹˈIt","Tomorrow!|tə.mˈɑ.ɹO","A|ə lot!|lˈɑt","Now!|nˈW","Shop!|ʃˈɑp","Easy!|ˈi.zi","Done!|dˈʌn","Okay,|O.kˈA let's|lˈɛts rap|ɹˈæp this!|ðˈɪs"]
if __name__=='__main__':
    WJ=json.load(open('vo-src/words.json')); clean=lambda x:x/np.abs(x).max()*.8
    for name,L,fn in(('enrap',RAP,rap),('enqa',QA,say)):
        buf=[np.zeros(SR//4)]; t=.25; words=[]; starts=[]
        for l in L:
            x,w,b0=fn(l); starts.append(round(t+b0,4)); buf+=[clean(x),np.zeros(SR//2)]; words+=[[n,round(t+a,3),round(t+c,3)] for n,a,c in w]; t+=len(x)/SR+.5
        sf.write(f'/tmp/{name}.wav',np.concatenate(buf),SR); subprocess.run(['ffmpeg','-v','error','-y','-i',f'/tmp/{name}.wav','-b:a','160k',f'vo-src/{name}.mp3'],check=True); WJ[name]=words; WJ[name+'_t0']=starts
    json.dump(WJ,open('vo-src/words.json','w'),ensure_ascii=False)
