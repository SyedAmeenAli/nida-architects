# add a dotted d and D to the reading font, so the name sets in one face
from fontTools.ttLib import TTFont; from fontTools.ttLib.tables._g_l_y_f import Glyph, GlyphComponent; import os
p='site/fonts/familjen.woff2'; f=TTFont(p); g=f['glyf']; gv=f['gvar'] if 'gvar' in f else None; hm=f['hmtx']; hm.metrics; cm=f.getBestCmap(); [g[n] for n in g.keys()]; gv and gv.variations; dot=cm[ord('.')]; dg=g[dot]; h=dg.yMax-dg.yMin; order=list(f.getGlyphOrder())
for ch,base in ((0x1E0D,'d'),(0x1E0C,'D')):
    b=cm[ord(base)]; B=g[b]; cx=(B.xMin+B.xMax)/2; G=Glyph(); G.numberOfContours=-1; G.components=[]
    for n,dx,dy in ((b,0,0),(dot,cx-(dg.xMin+dg.xMax)/2,-h-h*.6-dg.yMin)): c=GlyphComponent(); c.glyphName=n; c.x=int(dx); c.y=int(dy); c.flags=0x0004; G.components.append(c)
    name='uni%04X'%ch; order.append(name); g.glyphs[name]=G; hm.metrics[name]=hm.metrics[b]
    if gv: gv.variations[name]=[]
    for t in f['cmap'].tables:
        if t.isUnicode(): t.cmap[ch]=name
f.setGlyphOrder(order); g.glyphOrder=order
for n in order[-2:]: g.glyphs[n].recalcBounds(g)
if 'HVAR' in f: del f['HVAR']
f.flavor='woff2'; f.save(p); t=TTFont(p); print('has dotted d:', 0x1E0D in t.getBestCmap(), os.path.getsize(p)//1024,'KB')
