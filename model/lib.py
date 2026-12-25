# Small modelling kit. Site axes: x right, y up, camera looks to -z. Blender: (x, -z, y).
import bpy, bmesh, math, random, json, struct, os, sys
import numpy as np
from mathutils import Vector, noise
B = lambda p: Vector((p[0], -p[2], p[1]))
MATS = ['plaster','floor','concrete','stone','rock','water','wood','oxide','books','leaf','paper','earth','brass','bark','cloth']
class Place:
    def __init__(s, name): s.name=name; s.v=[]; s.f=[]; s.m=[]; s.smooth=[]; s.meta={}
    def add(s, vs, fs, mat, smooth=False):
        o=len(s.v); s.v+= [tuple(map(float,p)) for p in vs]; k=MATS.index(mat)
        for f in fs: s.f.append(tuple(i+o for i in f)); s.m.append(k); s.smooth.append(smooth)
    def box(s, mat, x0,x1,y0,y1,z0,z1):
        x0,x1=sorted((x0,x1)); y0,y1=sorted((y0,y1)); z0,z1=sorted((z0,z1))
        s.add([(x0,y0,z0),(x1,y0,z0),(x1,y1,z0),(x0,y1,z0),(x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1)],[(3,2,1,0),(4,5,6,7),(0,1,5,4),(2,3,7,6),(1,2,6,5),(3,0,4,7)],mat)
    def wall(s, mat, x0,x1,y0,y1,z0,z1, holes=(), axis='x'):
        """Wall with rectangular openings (a0,a1,y0,y1); runs along x, or along z when axis='z'."""
        A0,A1=(x0,x1) if axis=='x' else (z0,z1); A0,A1=sorted((A0,A1)); xs=sorted({A0,A1,*[max(A0,min(A1,h[i])) for h in holes for i in(0,1)]}); ys=sorted({y0,y1,*[h[i] for h in holes for i in(2,3)]})
        for a,b in zip(xs,xs[1:]):
            run=None
            for c,d in zip(ys,ys[1:]):
                hole=any(h[0]<=a+1e-6 and h[1]>=b-1e-6 and h[2]<=c+1e-6 and h[3]>=d-1e-6 for h in holes)
                if hole: 
                    if run: s._w(mat,axis,a,b,run,x0,x1,z0,z1); run=None
                else: run=[run[0],d] if run else [c,d]
            if run: s._w(mat,axis,a,b,run,x0,x1,z0,z1)
    def _w(s,mat,axis,a,b,r,x0,x1,z0,z1): s.box(mat,a,b,r[0],r[1],z0,z1) if axis=='x' else s.box(mat,x0,x1,r[0],r[1],a,b)
    def cyl(s, mat, x,z,r,y0,y1,n=40):
        c=[(x+r*math.cos(2*math.pi*i/n), z+r*math.sin(2*math.pi*i/n)) for i in range(n)]
        s.add([(a,y0,b) for a,b in c]+[(a,y1,b) for a,b in c],[((i+1)%n,i,i+n,(i+1)%n+n) for i in range(n)],mat,True); s.add([(a,y1,b) for a,b in c],[tuple(range(n))[::-1]],mat); s.add([(a,y0,b) for a,b in c],[tuple(range(n))],mat)
    def prism(s, mat, poly, a0,a1, axis='x'):
        """Extrude a (u,y) outline along x (u = z) or along z (u = x)."""
        P=(lambda u,y,a:(a,y,u)) if axis=='x' else (lambda u,y,a:(u,y,a)); n=len(poly)
        s.add([P(u,y,a0) for u,y in poly]+[P(u,y,a1) for u,y in poly],[tuple(range(n)),tuple(range(n,2*n))[::-1]]+[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)],mat)
    def boulder(s, mat, c, r, seed=0, sub=4, rough=.16, squash=0):
        bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=sub,radius=1); off=Vector((seed*7.31,seed*3.17,seed*1.93)); rn=random.Random(seed); a=rn.random()*6.28; ca,sa=math.cos(a),math.sin(a); vs=[]
        for v in bm.verts:
            p=v.co.copy(); d=noise.noise(p*.9+off)*rough*1.5+noise.noise(p*2.1+off)*rough*.55+noise.noise(p*5+off)*rough*.12
            p*=1+d; e=2.6; l=(abs(p.x)**e+abs(p.y)**e+abs(p.z)**e)**(1/e); p*=(.55+.45*p.length/max(l,1e-6)); q=(p.x*r[0],p.y*r[1],p.z*r[2]); vs.append((c[0]+q[0]*ca-q[2]*sa,c[1]+q[1],c[2]+q[0]*sa+q[2]*ca))
        s.add(vs,[tuple(v.index for v in f.verts) for f in bm.faces],mat,True); bm.free()
    def ground(s, mat, x0,x1,z0,z1,n,m,h):
        vs=[(x0+(x1-x0)*i/n, h(x0+(x1-x0)*i/n, z0+(z1-z0)*j/m), z0+(z1-z0)*j/m) for j in range(m+1) for i in range(n+1)]; w=n+1
        s.add(vs,[(j*w+i,(j+1)*w+i,(j+1)*w+i+1,j*w+i+1) for j in range(m) for i in range(n)],mat,True)
    def pile(s, cx,cz,rad,n,seed,y=0,big=6,sub=3):
        r=random.Random(seed); s.boulder('earth',(cx,y-rad*.06,cz),(rad*1.25,rad*.24,rad*.95),seed+900,4,.1)  # the hill they sit on
        for i in range(n):
            t=r.random()**.6; a=r.random()*6.28; R=big*(1.15-t*.75)*(.6+.6*r.random()); h=y+(1-t)*rad*.2
            s.boulder('rock',(cx+math.cos(a)*t*rad,h+R*.25,cz+math.sin(a)*t*rad*.7),(R*(.9+.5*r.random()),R*(.65+.35*r.random()),R*(.8+.4*r.random())),seed*100+i,sub)
    def tree(s, x,z,h,seed,y=0,sub=2):
        r=random.Random(seed); s.cyl('bark',x,z,h*.03,y,y+h*.55,7)
        for i in range(7): a=r.random()*6.28; q=h*.2*r.random(); R=h*(.17+.13*r.random()); s.boulder('leaf',(x+math.cos(a)*q,y+h*(.55+.28*r.random()),z+math.sin(a)*q),(R*1.25,R*.8,R*1.25),seed*50+i,sub,.4)
    # --- out
    def blender(s):
        me=bpy.data.meshes.new(s.name); me.from_pydata([B(p) for p in s.v],[],s.f); 
        for n in MATS: me.materials.append(MAT(n))
        me.polygons.foreach_set('material_index',s.m); me.polygons.foreach_set('use_smooth',s.smooth); me.update(); bm=bmesh.new(); bm.from_mesh(me); bm.free()
        o=bpy.data.objects.new(s.name,me); bpy.context.collection.objects.link(o); return o
    def export(s, folder):
        v=np.array(s.v,np.float32); lo=v.min(0); hi=v.max(0); tri=[];mat=[]
        for f,m in zip(s.f,s.m):
            for i in range(1,len(f)-1): tri.append((f[0],f[i],f[i+1])); mat.append(m)
        tri=np.array(tri,np.uint32); vm=np.zeros(len(v),np.uint8); vm[tri.reshape(-1)]=np.repeat(np.array(mat,np.uint8),3)
        q=np.round((v-lo)/(hi-lo)*65535).astype(np.uint16); open(f'{folder}/{s.name}.bin','wb').write(struct.pack('<2I6f',len(v),len(tri),*lo,*hi)+q.tobytes()+vm.tobytes()+b'\0'*((4-(len(v)*7)%4)%4)+(tri.tobytes()))
        json.dump(s.meta,open(f'{folder}/{s.name}.json','w'),separators=(',',':')); print(s.name,len(v),'verts',len(tri),'tris')
COL=dict(plaster=(.74,.70,.64,.9),floor=(.17,.165,.165,.32),concrete=(.43,.41,.385,.8),stone=(.34,.32,.31,.6),rock=(.40,.335,.29,.95),water=(.02,.035,.035,.04),wood=(.30,.17,.09,.5),oxide=(.27,.043,.026,.22),books=(.45,.30,.2,.8),leaf=(.07,.12,.035,.9),paper=(.8,.79,.75,.9),earth=(.36,.24,.165,1),brass=(.7,.45,.15,.3),bark=(.14,.1,.07,.9),cloth=(.78,.74,.66,1))
def MAT(n):
    m=bpy.data.materials.get(n)
    if m: return m
    m=bpy.data.materials.new(n); m.use_nodes=True; t=m.node_tree; p=t.nodes['Principled BSDF']; r,g,b,ro=COL[n]; p.inputs['Base Color'].default_value=(r,g,b,1); p.inputs['Roughness'].default_value=ro
    if n in('rock','earth','leaf','concrete','plaster','floor'):
        tc=t.nodes.new('ShaderNodeTexCoord'); no=t.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value={'rock':.9,'earth':.5,'leaf':3,'concrete':1.4,'plaster':.6,'floor':1.5}[n]; no.inputs['Detail'].default_value=8; t.links.new(tc.outputs['Object'],no.inputs['Vector'])
        mx=t.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; k={'rock':.45,'earth':.35,'leaf':.6}.get(n,.12); mx.inputs[6].default_value=(r*(1-k),g*(1-k),b*(1-k),1); mx.inputs[7].default_value=(min(1,r*(1+k)),min(1,g*(1+k)),min(1,b*(1+k)),1); t.links.new(no.outputs['Fac'],mx.inputs[0]); t.links.new(mx.outputs[2],p.inputs['Base Color'])
    return m
def reset(threads=6):
    bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene; s.render.engine='CYCLES'; c=s.cycles; c.device='CPU'; c.samples=26; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.max_bounces=7; c.diffuse_bounces=5; c.use_adaptive_sampling=True; c.adaptive_threshold=.04; c.sample_clamp_indirect=6; c.caustics_reflective=False; c.caustics_refractive=False
    s.render.threads_mode='FIXED'; s.render.threads=threads; s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - Medium High Contrast'; s.render.image_settings.file_format='PNG'
def sky(el, az, strength=.32, exposure=0, sun=1., size=.6):
    """az: 0 = sun behind the camera (+z), 90 = from the right (+x), 180 = ahead"""
    s=bpy.context.scene; w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True; t=w.node_tree; bg=t.nodes['Background']; k=t.nodes.new('ShaderNodeTexSky'); k.sky_type='NISHITA'; k.sun_disc=False; k.sun_elevation=math.radians(max(el,1.5)); k.dust_density=1.6
    a=math.radians(az); d=(math.cos(math.radians(el))*math.sin(a), math.sin(math.radians(el)), math.cos(math.radians(el))*math.cos(a)); v=B(d); k.sun_rotation=math.atan2(v.x,v.y); t.links.new(k.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=strength
    if sun>0:
        l=bpy.data.lights.new('sun','SUN'); l.energy=4.6*sun; l.angle=math.radians(size); warm=max(0,1-el/35); l.color=(1,1-.28*warm-.03,1-.62*warm-.09); o=bpy.data.objects.new('sun',l); bpy.context.collection.objects.link(o); o.rotation_euler=v.to_track_quat('Z','Y').to_euler()
    s.view_settings.exposure=exposure; return d
def lamp(p, size, power, color=(1,.72,.42), rot=None):
    l=bpy.data.lights.new('a','AREA'); l.shape='RECTANGLE'; l.size,l.size_y=size; l.energy=power; l.color=color; o=bpy.data.objects.new('a',l); o.location=B(p); bpy.context.collection.objects.link(o); o.visible_camera=False
    if rot: o.rotation_euler=rot
    return o
def camera(c, clip=.05):
    s=bpy.context.scene; d=bpy.data.cameras.new('c'); d.sensor_fit='HORIZONTAL'; d.sensor_width=36; d.lens=18/(c['T']*1.5); d.shift_y=c.get('sy',0)/3; d.shift_x=c.get('sx',0)/2; d.clip_start=clip; d.clip_end=4000; o=bpy.data.objects.new('c',d); bpy.context.collection.objects.link(o); o.location=B(c['p']); o.rotation_euler=(math.pi/2,0,math.radians(c.get('yaw',0))); s.camera=o; return o
def shoot(path, w=1536, h=1024, samples=None):
    s=bpy.context.scene; s.render.resolution_x=w; s.render.resolution_y=h; s.render.resolution_percentage=100; s.render.filepath=os.path.abspath(path)
    if samples: s.cycles.samples=samples
    bpy.ops.render.render(write_still=True)
