"""الريل الثالث «الإنگليزي سهل، صح؟»: كلمة بالعراقي وجوابها بالإنگليزي، ثم 8 أبيات راب إنگليزي على نفس موسيقى audio_long.py (74.44 نبضة).
python3 audio_en.py   ← rap-mix-en.wav و data-en.js و timing-en.json (الأصوات من gem_en.py، والكلمات العراقية من vo-src/ir.mp3)"""
import sys
src=open('audio_long.py').read(); head,rest=src.split('# ---- 1) سؤال وجواب'); music=rest.split('# ---- الموسيقى')[1]
sys.argv=['audio_long.py','en']
def rep(s,a,b): assert a in s,a; return s.replace(a,b)
head=rep(head,'(6,11,19,21); RE=CB+2','(5,5,13,13); RE=CB'); head=rep(head,"KU=X[1]=='k'",'KU=False'); head=rep(head,"SRC={n:load(n) for n in ('en','ir','rap1','rap2','rap3','own2','emp1','ken1','kir1','kir2','krap1','krap2')}","SRC={n:load(n) for n in ('ir','genqa','genrap')}")
exec(head)
Q=TT['genqa']; F=lambda i,j:([(w,a,c) for w,a,c in Q[i:j]],Q[j-1][2]+.12)
w,e=F(0,4); line('genqa','A','q',w,b(0)+.04,e)
line('ir','R','a',[('إي،',.213,.52),('كُلِّش',.64,1.0),('سَهِل!',1.04,1.64)],b(0,2.1),1.82)
cards=[]; beat=4                      # العراقي على نبضة والإنگليزي على اللي بعدها
for v,ir,en,a,c,i,j,d in((0,'باچِر؟','Tomorrow!',2.096,2.78,4,5,1),(1,'هْوايَه؟','A lot!',2.928,3.88,5,7,1.5),(2,'هَسَّه؟','Now!',4.112,4.8,7,8,1),(3,'دُكّان؟','Shop!',4.88,5.62,8,9,1),(4,'سَهلَة؟','Easy!',6.032,6.58,9,10,1),(5,'خِلَص؟','Done!',6.96,7.5,10,11,1)):
    line('ir','R','qw',[(ir,a,c-.1)],beat*B,c); w,e=F(i,j); line('genqa','A','aw',w,(beat+d)*B,e); cards.append(dict(v=v,en=en,ir=ir,t0=beat*B-.04,ta=(beat+d)*B)); beat+=d+1
OK=17*B; w,e=F(11,15); line('genqa','A','q',w,OK,e)
W8=TT['genrap']; k=0; T0=TT['genrap_t0']; x=SRC['genrap']
for i,t0 in enumerate(T0):            # كل بيت بار واحد، وأول علة فيه على النبضة 1
    end=(T0[i+1]-.5 if i<7 else W8[-1][2]); ws=[q for q in W8 if t0-.5<q[1]<(T0[i+1]-.5 if i<7 else 1e9)]; s=ws[0][1]-.06; y=level(x[int(s*SR):int((ws[-1][2]+.12)*SR)],[(a-s,c-s) for _,a,c in ws]); at=b(RB+i)-(t0-s)
    put(vox,fade(y,.004,.05),at); W.append(dict(who='A',kind='rap',t=round(at+.06,3),words=[[n,round(at+a-s,3),round(at+c-s,3)] for n,a,c in ws],i=i)); SPAN.append(('rap',ws[0][0],at,at+len(y)/SR,[]))
SPAN.sort(key=lambda q:q[2])
for p,q in zip(SPAN,SPAN[1:]+[None]): print(p[0],p[1],'%.2f–%.2f'%p[2:4],p[4],'فراغ',round(q[2]-p[3],2) if q else '')
o=dict(g=True,k=False,en=True,long=True,re=b(RE),st=b(ST),rb=b(RB),cb=b(CB),lb=b(LB),ok=round(OK,3),bpm=BPM,total=TOTAL,lines=sorted(W,key=lambda l:l['t']),cards=cards)
music=rep(music,'for bar in(RB,CB):','for bar in(RB,):'); GANG=[]; music=rep(music,'(1.25 if V2 else 1.4)','1.72')
exec(music)
