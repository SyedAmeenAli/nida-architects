# blender -b -P model/shoot.py -- <what> [low]   guide pictures + geometry
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from places import *
a=sys.argv[sys.argv.index('--')+1:]; what=a[0]; low='low' in a; out='ref/guide'; os.makedirs(out,exist_ok=True); os.makedirs('site/geo',exist_ok=True)
SIZE=dict(w=600,h=400,samples=14) if low else dict(w=1536,h=1024)
sfx='-low' if low else ''
if what=='geo':
    reset(2); [f().export('site/geo') for f in ALL.values()]
elif what[0]=='a':
    reset(); p=clinic(); p.blender(); sky(42,-64,.62,.6); [lamp((x,.05,z),(4,3),q,(1,.93,.84),(math.pi,0,0)) for x,z,q in((-4,1.5,170),(1.5,-1.5,150),(-5,-6.3,70))]
    for c in what.split(','): camera(p.meta['cams'][c]); shoot(f'{out}/{c}{sfx}.png',**SIZE)
elif what[0]=='b':
    L=dict(b1=(13,84,.42,.55),b2=(74,60,.5,.35),b3=(12,-82,.42,.55),b4=(-6,-82,.13,1.7))
    for c in what.split(','):
        reset(); p=noon(); p.blender(); el,az,st,ex=L[c]; sky(el,az,st,ex,sun=0 if el<0 else 1)
        if el<0:
            for x,z in((-3.8,-5.6),(4.2,-4.3),(0,-10.5),(-9,-1),(9.4,-4)): lamp((x,3.2,z),(.5,.5),55)
        camera(p.meta['cams']['b']); shoot(f'{out}/{c}{sfx}.png',**SIZE)
elif what[0]=='c':
    for c in what.split(','):
        reset(); p=dug(); p.blender(); sky(62,-40,.6,.95); k=p.meta['cams'][c]
        for b in VOID[6:11]: lamp(((b[0]+b[1])/2,b[3]-.05,(b[4]+b[5])/2),((b[1]-b[0])*.8,(b[5]-b[4])*.7),130)
        lamp((0,-12.8,0),(3,3),30)
        o=cap(k['cut']).blender(); m=bpy.data.materials.new('blue'); m.use_nodes=True; t=m.node_tree; e=t.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value=(.012,.035,.62,1); e.inputs[1].default_value=.8; t.links.new(e.outputs[0],t.nodes['Material Output'].inputs[0]); o.data.materials.clear(); o.data.materials.append(m)
        for q in('visible_diffuse','visible_glossy','visible_shadow','visible_transmission'): setattr(o,q,False)
        for pl in o.data.polygons: pl.material_index=0
        camera(k,p.meta['D']); shoot(f'{out}/{c}{sfx}.png',**SIZE)
elif what[0]=='d':
    reset(); p=built(); p.blender(); sky(24,-58,.42,.35); camera(p.meta['cams']['d']); shoot(f'{out}/d{sfx}.png',**SIZE)
