# The four places. Metres.
import math, random, sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *

def clinic():
    s=Place('clinic'); H=4.4; b=s.box; p='plaster'
    b('floor',-9,5.2,-.4,0,8,-10.5)
    for a in ((-9,5.2,8,-6.8),(2.2,5.2,-6.8,-7.6),(-9,5.2,-7.6,-10.5)): b('concrete',a[0],a[1],H,5.5,a[2],a[3])
    s.wall(p,-9.4,-9,0,H,8,-10.5,[(-3,1.5,0,3.2)],'z'); s.wall(p,5.2,5.6,0,6.4,8,-10.5,[(1.5,5.5,.0,3.0)],'z')
    s.wall(p,-9,5.2,0,H,8,8.4,[(-7,-3.4,0,3.4),(-.5,3.6,0,3.4)])
    s.wall(p,-9,-2.0,0,H,-4.4,-4.95,[(-3.35,-2.6,.95,2.65),(-7.6,-6,0,2.6)])
    s.cyl(p,-1.35,-6.9,.42,0,H); s.cyl(p,1.45,-9.35,.42,0,H); s.cyl(p,-5.2,-9.1,.42,0,H)
    b(p,-9,2.2,3.05,H,-7.6,-7.95)
    b('concrete',-9,5.2,3.95,H,-10.1,-10.5)
    n=18; g=4.8/n; r=3.06/n
    for i in range(n): b('stone',2.4,4.7,0,r*(i+1),-5-g*i,-5-g*(i+1)) if i==n-1 else b('stone',2.4,4.7,0,r*(i+1),-5-g*i,-9.8)
    b('stone',2.4,4.7,0,3.06,-9.8,-10.5)
    s.prism(p,[(-4.75,0),(-4.75,1.05),(-5.1,1.05),(-9.8,3.06+1.0),(-10.5,4.06),(-10.5,0)],2.18,2.4,'x'); b(p,4.7,5.2,0,H,-4.6,-10.5)
    # courtyard
    b('stone',-8.6,7.1,-.8,-.3,-10.5,-17); b('stone',-9,5.2,-.4,-.15,-10.5,-10.95)
    s.boulder('rock',(-3.5,-.05,-13.7),(2.15,1.6,1.75),3,5); s.boulder('rock',(4.4,-.2,-14.9),(1.0,.62,.8),8,4)
    b('stone',.9,2.5,-.3,.15,-12.6,-12.05)
    s.wall(p,-9.4,7.6,-.4,7.6,-17,-17.9,[(-1.05,1.05,-.4,2.75),(-6.4,-4.5,1.35,3.25),(3.5,4.7,-.4,2.4),(-3.2,3.0,4.35,6.3)])
    s.wall(p,-9,-8.5,-.4,7.6,-10.5,-17,[(-14.6,-12.9,-.4,2.6)],'z'); s.wall(p,6.6,7.1,-.4,7.6,-10.5,-17,[(-15.4,-13.4,1.2,2.9)],'z')
    # rooms behind
    b('stone',-9,7,-.8,-.4,-17.9,-27); b('concrete',-9,-1.05,3.6,3.9,-17.9,-27); b('concrete',1.05,7,3.6,3.9,-17.9,-27); s.wall(p,-1.35,-1.05,-.4,3.6,-17.9,-26,[(-24.6,-22.4,-.4,2.4)],'z'); s.wall(p,1.05,1.35,-.4,3.6,-17.9,-26,[(-21.6,-19.6,-.4,2.4)],'z'); b('concrete',-1.05,1.05,2.9,3.2,-17.9,-22.2); b(p,-1.05,1.05,-.4,7,-26,-26.4); b(p,-9,7,-.4,3.6,-26.4,-26.7)
    b('concrete',-3.4,3.2,4.0,4.35,-17.9,-21); b(p,-3.4,3.2,4.35,7.6,-20.6,-21); b('concrete',-3.4,3.2,6.3,6.6,-17.9,-21); b(p,-3.6,-3.2,4.0,7.6,-17.9,-21); b(p,3.0,3.4,4.0,7.6,-17.9,-21); b(p,-9.4,-9,-.4,3.6,-17.9,-26.4); b(p,7,7.4,-.4,3.6,-17.9,-26.4)
    b('concrete',-9.4,-8.4,H,5.5,8,-10.5)
    s.meta=dict(cams=dict(a0=dict(p=(3.3,1.65,3.6),yaw=15,T=.55,sy=.14),a1=dict(p=(0,1.65,0),yaw=0,T=.55,sy=.14),am=dict(p=(.03,1.62,-5.6),yaw=0,T=.55,sy=.15),a2=dict(p=(.05,1.6,-9.7),yaw=0,T=.55,sy=.16)))
    return s

def noon():
    s=Place('noon'); b=s.box; y0,y1=5.0,6.2; X,Z0,Z1=15,-12,12
    b('oxide',-X,X,-.45,0,Z1,-8); b('oxide',-X,-4,-.45,0,-8,Z0); b('oxide',4,X,-.45,0,-8,Z0); b('oxide',-4,4,-.45,0,-11.2,Z0); b('stone',-4,4,-.7,-.4,-8,-11.2); b('water',-4,4,-.4,-.12,-8,-11.2)
    # deep roof: blades both ways, closed on top but for the cuts
    k=1.0; n=int(2*X/k)
    for i in range(n+1): x=-X+i*k; b('concrete',x-.07,x+.07,y0,y1,Z1,Z0)
    m=int((Z1-Z0)/k)
    for j in range(m+1): z=Z1-j*k; b('concrete',-X,X,y0+.02,y1,z-.07,z+.07)
    b('concrete',-X-.1,X+.1,y1-.3,y1+.05,Z1+.1,Z0-.1)
    s.boulder('rock',(-10.6,1.9,-3.0),(2.7,3.5,2.5),11,5); s.boulder('rock',(10.6,1.9,-4.6),(2.8,3.5,2.6),14,5); s.boulder('rock',(-7.6,1.9,-10.6),(2.0,3.45,1.9),17,5); s.boulder('rock',(8.4,1.9,-11),(2.0,3.45,1.8),19,5)
    # things to live with
    b('stone',-5.6,-1.9,0,.9,-6.0,-5.2); b('wood',3.0,5.4,.32,.42,-5.4,-3.2); [b('wood',x,x+.1,0,.32,z,z-.1) for x in(3.05,5.25) for z in(-3.25,-5.25)]; b('cloth',3.05,5.35,.42,.58,-5.35,-3.25); b('cloth',3.15,3.75,.58,.74,-5.2,-3.4)
    b('wood',-1.2,1.0,.52,.58,-6.9,-6.35)
    for x in(-1.1,.9): b('brass',x-.012,x+.012,.58,y0+.3,-6.64,-6.616)
    s.cyl('brass',-4.8,-5.6,.16,.9,1.12,24); s.cyl('brass',-4.2,-5.55,.11,.9,1.05,24); s.cyl('stone',-2.6,-5.6,.2,.9,1.0,24)
    # Deccan rock country
    h=lambda x,z:-.5+.5*noise.noise(Vector((x*.05,z*.05,1)))*min(1,max(0,(abs(x)-14)/12 if abs(x)>14 else (-z-16)/12 if z<-16 else 0))
    s.ground('earth',-170,170,40,-260,68,60,h)
    r=random.Random(5)
    s.pile(-34,-66,17,24,1,-1,3.4); s.pile(26,-92,24,34,2,-1.5,4.6); s.pile(66,-80,20,20,3,-1,3.6); s.pile(-86,-120,30,28,4,-2,6); s.pile(-6,-190,60,40,6,-3,8); s.pile(-19,-26,4,7,7,-.5,1.5); s.pile(18,-24,4,8,9,-.5,1.6); s.pile(-27,-6,5,7,12,0,2.4); s.pile(27,-3,5,7,13,0,2.4)
    for i in range(26): x=r.uniform(-75,75); z=-r.uniform(24,90); s.tree(x,z,r.uniform(2.6,5.5),i+3,-.6)
    s.meta=dict(cams=dict(b=dict(p=(0,1.8,10.6),yaw=0,T=.46,sy=-.06)),roof=[y0,y1])
    return s

VOID=[(-11,11,-2.6,0,-9,9),(-9,9.5,-5.2,-2.6,-7.5,7.5),(-7,7.5,-7.8,-5.2,-6,6),(-5,5.5,-10.4,-7.8,-4.5,4.5),(-3.2,3.6,-13,-10.4,-3,3),(-1.8,1.8,-14.3,-13,-1.7,1.7),
 (-14.2,-9,-5.2,-3.15,-5.2,5.6),(9.5,14,-5.2,-3.15,-6.5,3.4),(-12.6,-7,-7.8,-5.75,-4.6,4.8),(5.5,13.2,-10.4,-5.95,-3.9,3.6),(-11.4,-3.2,-13,-10.75,-2.6,2.8),(7.5,10.6,-7.8+.0,-5.75,4.0,5.9),
 (-13.4,-12.8,-3.15,0,-3.5,3.8),(11.9,12.5,-5.95,0,-2.2,1.8),(-10.9,-10.4,-10.75,-7.8,-1.4,1.4),
 (-3.4,-1.2,-2.6,0,9,16),(12.6,15.2,-2.4,-.0,5.2,10.5)]
def dug():
    s=Place('dug'); add=[]
    xs=sorted({v for b in VOID for v in b[0:2]}); ys=sorted({v for b in VOID for v in b[2:4]}); zs=sorted({v for b in VOID for v in b[4:6]})
    inside=lambda x,y,z:any(b[0]<x<b[1] and b[2]<y<b[3] and b[4]<z<b[5] for b in VOID); mid=lambda a:[(p+q)/2 for p,q in zip(a,a[1:])]
    mx,my,mz=mid(xs),mid(ys),mid(zs); nx,ny,nz=len(mx),len(my),len(mz); G=np.array([[[inside(x,y,z) for z in mz] for y in my] for x in mx])
    get=lambda i,j,k:(0<=i<nx and 0<=j<ny and 0<=k<nz and G[i,j,k]); sky_=lambda j:j>=ny
    for i in range(nx):
        for j in range(ny):
            for k in range(nz):
                if not G[i,j,k]: continue
                x0,x1,y0_,y1_,z0,z1=xs[i],xs[i+1],ys[j],ys[j+1],zs[k],zs[k+1]
                if not get(i-1,j,k): s.add([(x0,y0_,z0),(x0,y0_,z1),(x0,y1_,z1),(x0,y1_,z0)],[(3,2,1,0)],'stone')
                if not get(i+1,j,k): s.add([(x1,y0_,z0),(x1,y0_,z1),(x1,y1_,z1),(x1,y1_,z0)],[(0,1,2,3)],'stone')
                if not get(i,j,k-1): s.add([(x0,y0_,z0),(x1,y0_,z0),(x1,y1_,z0),(x0,y1_,z0)],[(0,1,2,3)],'stone')
                if not get(i,j,k+1): s.add([(x0,y0_,z1),(x1,y0_,z1),(x1,y1_,z1),(x0,y1_,z1)],[(3,2,1,0)],'stone')
                if not get(i,j-1,k): s.add([(x0,y0_,z0),(x1,y0_,z0),(x1,y0_,z1),(x0,y0_,z1)],[(3,2,1,0)],'floor' if y0_>-14 else 'water')
                if not get(i,j+1,k) and y1_<-.01: s.add([(x0,y1_,z0),(x1,y1_,z0),(x1,y1_,z1),(x0,y1_,z1)],[(0,1,2,3)],'concrete')
    def solid(mat,*a,cut=True):
        s.box(mat,*a); 
        if cut: add.append([round(v,3) for v in (min(a[0:2]),max(a[0:2]),min(a[2:4]),max(a[2:4]),min(a[4:6]),max(a[4:6]))])
    # double flights against the far wall of every ring, and one along each side
    def flight(x,dirn,top,bot,z,d=.95,going=.27):
        n=10; r=(top-bot)/n
        for i in range(n): xa=x+dirn*going*i; solid('stone',xa,xa+dirn*going,bot,top-r*i-r*.0,z,z+d,cut=(z<4))
    for (x0,x1,yb,yt,z0,z1),k in zip(VOID[:5],(4,3,2,2,1)):
        w=(x1-x0)/k
        for i in range(k):
            c=x0+w*(i+.5); 
            for q in(-1,1): flight(c+q*.35,q,yt,yb,z0,going=(w/2-.42)/10)
            solid('stone',c-.35,c+.35,yb,yt,z0,z0+.95,cut=True)
    # books: a wall of them at the back of each room, some down the sides
    r=random.Random(2)
    def shelves(x0,x1,y0,y1,z,deep=.42):
        n=max(1,int((x1-x0)/1.25)); w=(x1-x0)/n
        for i in range(n+1): s.box('wood',x0+w*i-.03,x0+w*i+.03,y0,y1,z,z+deep)
        m=max(1,int((y1-y0)/.40)); h=(y1-y0)/m
        for j in range(m+1): s.box('wood',x0,x1,y0+h*j-.02,y0+h*j+.02,z,z+deep)
        for i in range(n):
            for j in range(m):
                a=x0+w*i+.04; e=x0+w*(i+1)-.05
                while a<e-.12: q=r.uniform(.12,.34); t=r.uniform(.62,.9)*h; s.box('books' if r.random()<.75 else 'paper',a,min(e,a+q),y0+h*j+.02,y0+h*j+.02+t,z,z+deep*r.uniform(.6,.9)); a+=q+(.0 if r.random()<.85 else .2)
    for b in (VOID[6],VOID[7],VOID[8],VOID[9],VOID[10]): shelves(b[0]+.05,b[1]-.05 if b[0]<0 else b[1]-.05,b[2],b[3]-.12,b[4]+.0)
    solid('concrete',5.5,13.2,-8.12,-7.98,-3.9,-2.0,cut=True); s.box('brass',5.5,13.2,-7.1,-7.06,-2.06,-2.02)
    for (x,y,z) in ((-11.6,-5.2,1),(-9.4,-7.8,.6),(8.4,-10.4,.6),(-7.4,-13,.3),(11.4,-5.2,-1.5)): s.box('wood',x-1.1,x+1.1,y+.7,y+.76,z-.4,z+.4); s.box('wood',x-1.0,x-.92,y,y+.7,z-.35,z+.35); s.box('wood',x+.92,x+1.0,y,y+.7,z-.35,z+.35); s.box('wood',x-1,x+1,y+.42,y+.47,z+.65,z+.95); s.box('wood',x-.9,x-.84,y,y+.42,z+.7,z+.9); s.box('wood',x+.84,x+.9,y,y+.42,z+.7,z+.9)
    # ground, shade roof, rock country
    gx=sorted({-60,60,*xs}); gz=sorted({-60,16,*zs})
    for x0,x1 in zip(gx,gx[1:]):
        for z0,z1 in zip(gz,gz[1:]):
            if not inside((x0+x1)/2,-.01,(z0+z1)/2): s.add([(x0,0,z0),(x0,0,z1),(x1,0,z1),(x1,0,z0)],[(0,1,2,3)],'stone')
    solid('concrete',-7.6,6.2,2.95,3.25,-10.6,3.0); [s.cyl('concrete',x,z,.13,0,2.95,18) for x,z in((-7,-10),(0,-10),(5.6,-10))]
    s.boulder('rock',(9.4,.9,-13.5),(3.4,2.5,2.6),31,5); s.boulder('rock',(14.2,.7,-15),(2.6,1.8,2.2),32,4); s.boulder('rock',(11.6,3.4,-14.4),(1.9,1.3,1.7),33,4); s.boulder('rock',(-15.4,.6,-14),(2.4,1.7,2.1),34,4); s.boulder('rock',(-20,1.2,-17),(3.8,2.6,3),35,4); s.boulder('rock',(20,1.2,-20),(4.2,3,3.2),36,4)
    s.pile(-30,-70,16,14,41,0,6); s.pile(28,-84,24,18,42,0,8); s.pile(2,-120,46,18,43,0,11)
    q=random.Random(8)
    for i in range(20): s.tree(q.uniform(-42,42),-q.uniform(24,56),q.uniform(4,7.5),i+60)
    s.ground('earth',-150,150,-58,-240,24,16,lambda x,z:-.1)
    D=26
    cams={f'c{i}':dict(p=(0,-5.4,z+D),yaw=0,T=.4,sy=0,cut=z) for i,z in enumerate((7.2,4.3,.9,-3.3))}
    s.meta=dict(cams=cams,void=[list(b) for b in VOID],add=add,D=D); return s

def cap(z):
    """flat blue where rock is cut, for the guide pictures"""
    c=Place('cap'); xs=sorted({-60,60,*[v for b in VOID for v in b[0:2]]}); ys=sorted({-60,0,*[v for b in VOID for v in b[2:4]]})
    for x0,x1 in zip(xs,xs[1:]):
        for y0,y1 in zip(ys,ys[1:]):
            x,y=(x0+x1)/2,(y0+y1)/2
            if not any(b[0]<x<b[1] and b[2]<y<b[3] and b[4]<z<b[5] for b in VOID): c.add([(x0,y0,z-.02),(x1,y0,z-.02),(x1,y1,z-.02),(x0,y1,z-.02)],[(0,1,2,3)],'paper')
    if z<3.0: c.box('paper',-7.6,6.2,2.95,3.25,z-.03,z-.02)
    return c

def built():
    s=Place('built'); h=lambda x,z:.55*math.exp(-((x-1)**2+(z+1)**2)/90)+.22*noise.noise(Vector((x*.12,z*.12,3)))+.05*noise.noise(Vector((x*.5,z*.5,7)))-.0009*max(0,(x*x+z*z)-150)
    s.ground('rock',-34,34,20,-40,110,96,h)
    s.box('concrete',-.85,.85,-.6,5.6,-.85,.85); s.box('concrete',-.45,.45,5.6,6.0,-.45,.45); s.box('concrete',-4.6,4.6,6.0,7.1,-4.6,4.6)
    s.boulder('rock',(-9.5,1.0,-9),(3.1,2.4,2.6),51,5); s.boulder('rock',(-13,.6,-6.4),(1.9,1.4,1.6),52,4); s.boulder('rock',(11.5,.8,-13),(3.6,2.7,3),53,5); s.boulder('rock',(12.6,4.1,-13.4),(2.0,1.5,1.8),54,4); s.boulder('rock',(8.4,.35,-4.2),(1.0,.7,.85),55,4)
    s.ground('earth',-190,190,-30,-300,40,28,lambda x,z:-3+1.4*noise.noise(Vector((x*.02,z*.02,5))))
    s.pile(-46,-80,24,20,61,-3,8); s.pile(40,-100,30,22,62,-3,10); s.pile(-6,-170,60,26,63,-3,14)
    q=random.Random(4)
    for i in range(24): s.tree(q.uniform(-70,70),-q.uniform(38,90),q.uniform(3,6),i+90,-3.4)
    s.meta=dict(cams=dict(d=dict(p=(1.8,3.5,19),yaw=0,T=.46,sx=.20,sy=.2))); return s
ALL=dict(clinic=clinic,noon=noon,dug=dug,built=built)
