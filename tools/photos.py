# photos for the site: finished photo if there is one, otherwise my own render of the same view
import os, sys, numpy as np, cv2; from PIL import Image; from concurrent.futures import ThreadPoolExecutor
def unblue(im):
    # the library pictures: ground that is cut is flat blue. Fill it with the colours next to it so blue never bleeds onto a wall
    a=np.asarray(im).astype(np.float32); b=(a[...,2]-np.maximum(a[...,0],a[...,1])>38).astype(np.uint8); b=cv2.morphologyEx(b,cv2.MORPH_OPEN,np.ones((3,3))); b=cv2.dilate(b,np.ones((7,7))); k=1-b[...,None].astype(np.float32); C=[a*k]; K=[k]
    while min(C[-1].shape[:2])>2: C.append(cv2.resize(C[-1],None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA)); q=cv2.resize(K[-1],None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA); K.append(q[...,None] if q.ndim<3 else q)
    f=C[-1]/np.maximum(K[-1],1e-4)
    for c,q in zip(C[-2::-1],K[-2::-1]): f=cv2.resize(f,(c.shape[1],c.shape[0]),interpolation=cv2.INTER_LINEAR); w=np.minimum(1,q*1.0); f=c/np.maximum(q,1e-4)*w+f*(1-w)
    return Image.fromarray(np.clip(f,0,255).astype(np.uint8))
def job(i):
    a=f'ref/plates/{i}-reg.png'; src=a if os.path.exists(a) else f'ref/guide/{i}.png' if os.path.exists(f'ref/guide/{i}.png') else f'ref/guide/{i}-low.png'
    if not os.path.exists(src): return i+' missing'
    im=Image.open(src).convert('RGB'); im=im.resize((1536,1024),Image.LANCZOS) if im.size!=(1536,1024) else im; im=unblue(im) if i[0]=='c' else im; im.save(f'site/photos/{i}.webp',quality=86,method=5); return f'{i} {src} {os.path.getsize(f"site/photos/{i}.webp")//1024} KB'
with ThreadPoolExecutor(3) as ex: print('\n'.join(ex.map(job, sys.argv[1:] or 'a0 a1 a2 b1 b2 b3 b4 c0 c1 c2 c3 d'.split())))
