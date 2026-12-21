"""يشتق من Alexandria Bold خطاً فيه الحروف الكردية الناقصة (ێ ۆ ڕ ڵ ە): نفس رسم Alexandria + علامة ˇ صغيرة. الترخيص OFL، والاسم مختلف حسب شرط الترخيص."""
from fontTools.ttLib import TTFont
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.recordingPen import DecomposingRecordingPen
from fontTools.ttLib.tables import otTables as ot
f=TTFont('../node_modules/@fontsource/alexandria/files/alexandria-arabic-700-normal.woff'); gs=f.getGlyphSet(); gl=f['glyf']; order=f.getGlyphOrder()
def box(g): x=gl[g]; return x.xMin,x.yMin,x.xMax,x.yMax
def make(new,base,mark=None):         # mark=(cx,y) مركز العلامة وأسفلها
    r=DecomposingRecordingPen(gs); gs[base].draw(r); p=TTGlyphPen(None); r.replay(p)
    if mark:
        cx,y=mark; w,h,t=118,118,78
        P=[(-w,h),(-w+t*.9,h),(0,t*.95),(w-t*.9,h),(w,h),(t*.42,0),(-t*.42,0)]
        P=[(round(cx+a),round(y+b)) for a,b in P]; p.moveTo(P[0]); [p.lineTo(q) for q in P[1:]]; p.closePath()
    order.append(new); gl.glyphs[new]=p.glyph(); gl.glyphs[new].recalcBounds(gl); f['hmtx'][new]=(f['hmtx'][base][0],gl.glyphs[new].xMin)
    if 'GDEF' in f and f['GDEF'].table.GlyphClassDef: f['GDEF'].table.GlyphClassDef.classDefs[new]=1
up=lambda g,dx=0,gap=60:((box(g)[0]+box(g)[2])/2+dx,box(g)[3]+gap)
sub={2:{},3:{},4:{}}; cm={}
yeh={'':'uni06CC','.i':'uniFBFE','.m':'uniFBFF','.f':'uniFBFD'}; lam={'':'uni0644','.i':'uniFEDF','.m':'uniFEE0','.f':'uniFEDE'}
def body_top(g):                       # أعلى الحرف
    return box(g)[3]
for s,b in yeh.items(): make('uni06CE'+s,b,up(b))
for s,b in lam.items():
    x0,y0,x1,y1=box(b); make('uni06B5'+s,b,((x0+x1)/2-(60 if s in('','.f') else 0),y1-230) if s in('','.f') else ((x0+x1)/2,y1+50))
for s,b in {'':'uni0648','.f':'uniFEEE'}.items(): make('uni06C6'+s,b,up(b))
for s,b in {'':'uni0631','.f':'uniFEAE'}.items(): x0,y0,x1,y1=box(b); make('uni0695'+s,b,((x0+x1)/2+30,y0-170))
for s,b in {'':'uni0647','.f':'uniFEEA'}.items(): make('uni06D5'+s,b)
f.setGlyphOrder(order); f['maxp'].numGlyphs=len(order)
for t in f['cmap'].tables:
    if t.isUnicode(): t.cmap.update({0x6CE:'uni06CE',0x6B5:'uni06B5',0x6C6:'uni06C6',0x695:'uni0695',0x6D5:'uni06D5'})
L=f['GSUB'].table.LookupList.Lookup
for i,s,names in((2,'.i',('uni06CE','uni06B5')),(3,'.m',('uni06CE','uni06B5')),(4,'.f',('uni06CE','uni06B5','uni06C6','uni0695','uni06D5'))):
    st=L[i].SubTable[0]; st=getattr(st,'ExtSubTable',st); st.mapping.update({n:n+s for n in names})
for n in f['name'].names:
    if n.nameID in(1,3,4,6,16): n.string='SHWANIKurdishBold' if n.nameID==6 else 'SHWANI Kurdish Bold'
f.flavor='woff'; f.save('fonts/shwani-kurdish-700.woff'); print({g:box(g) for g in('uni0644','uniFEDF','uni0648','uni0631','uni06CC')})
