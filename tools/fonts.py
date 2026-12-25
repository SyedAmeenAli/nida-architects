# latin + latin-ext in one file per face, only the letters the site uses, plus the two signature words
import glob, io, os, sys
from fontTools.ttLib import TTFont; from fontTools import subset; from fontTools.merge import Merger
base='node_modules/@fontsource-variable/'
def sub(src,out,text,layout=('kern','liga','tnum','mark','mkmk','ccmp','locl')):
    o=subset.Options(); o.flavor='woff2'; o.layout_features=list(layout) if layout!='*' else ['*']; o.notdef_outline=True; f=subset.load_font(src,o); s=subset.Subsetter(o); s.populate(text=text); s.subset(f); subset.save_font(f,out,o); print(out, os.path.getsize(out)//1024,'KB', 'chars', len(f.getBestCmap()))
print([os.path.basename(p) for p in glob.glob(base+'anybody/files/*')][:12]); print([os.path.basename(p) for p in glob.glob(base+'familjen-grotesk/files/*')])
L=''.join(chr(c) for c in range(32,127))+'–—‘’“”…·×©'; X='īĪḍḌṇṭāēōū'
sub(base+'anybody/files/anybody-latin-standard-normal.woff2','site/fonts/anybody.woff2',L); sub(base+'anybody/files/anybody-latin-ext-standard-normal.woff2','site/fonts/anybody-x.woff2',X)
sub(base+'familjen-grotesk/files/familjen-grotesk-latin-wght-normal.woff2','site/fonts/familjen.woff2',L); sub(base+'familjen-grotesk/files/familjen-grotesk-latin-ext-wght-normal.woff2','site/fonts/familjen-x.woff2',X)
for a,t in (('telugu','నీడ'),('devanagari','नीड')):
    b=f'{base}anek-{a}/files/anek-{a}-{a}-'; sub(b+('standard' if os.path.exists(b+'standard-normal.woff2') else 'wght')+'-normal.woff2',f'site/fonts/{a}.woff2',t,'*')
