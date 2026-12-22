"""فحص وضوح الصوت: مستوى كل كلمة، وفرق الكلام عن الموسيقى أثناء الكلام."""
import sys,json,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt
X='-kl' if 'kl' in sys.argv else '-l' if 'l' in sys.argv else '-k' if 'k' in sys.argv else '-g' if 'g' in sys.argv else ''
v,sr=sf.read(f'/tmp/vox{X}.wav'); m,_=sf.read(f'/tmp/mus{X}.wav'); v=v*1.25
bp=lambda x:sosfilt(butter(2,(300,4000),'bp',fs=sr,output='sos'),x)
vb,mb=bp(v),bp(m); db=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9); L=[];S=[]
for l in json.load(open(f'timing{X}.json'))['lines']:
    for w,a,c in l['words']:
        if c-a<.05: continue
        i,j=int(a*sr),int(c*sr); L.append((db(v[i:j]),w,round(a,2))); S.append((db(vb[i:j])-db(mb[i:j]),w,round(a,2)))
x=np.array([q[0] for q in L]); print('كلمات',len(L),'وسيط',x.mean().round(1),'انحراف',x.std().round(1)); print('أهدأ',[(round(a-np.median(x),1),b,c) for a,b,c in sorted(L)[:8]]); print('أقل فرق عن الموسيقى',[(round(a,1),b,c) for a,b,c in sorted(S)[:8]],'وسيط',round(float(np.median([q[0] for q in S])),1))
