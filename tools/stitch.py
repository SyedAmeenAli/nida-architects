# stitch.py <id> <base> [tiles...]   base = capture of the whole picture (960x641); tiles = sharper captures of parts of it, placed by matching -> ref/plates/<id>.png
import sys, os, glob, numpy as np, cv2
D=[os.environ.get('CAPTURES','ref/captures')]  # folder with the captured picture tiles
def rd(p):
    q=glob.glob(D+'/*'+p+'*') if not os.path.exists(p) else [p]; return cv2.imdecode(np.fromfile('\\\\?\\'+os.path.abspath(q[0]).replace('/','\\'),np.uint8),1)
i,b,*T=sys.argv[1:]; B=rd(b)
if B.shape[1]>1000: B=B[141:782,320:1280]
B=B[1:-1,1:-1].copy(); h0,w0=B.shape[:2]; m=np.zeros((h0,w0),np.uint8); cv2.rectangle(m,(14,0),(w0-15,h0),255,-1); cv2.rectangle(m,(0,14),(w0,h0-15),255,-1); [cv2.circle(m,c,14,255,-1) for c in ((14,14),(w0-15,14),(14,h0-15),(w0-15,h0-15))]; B=cv2.inpaint(B,255-cv2.erode(m,np.ones((3,3)),borderType=cv2.BORDER_REPLICATE),5,cv2.INPAINT_TELEA); up=cv2.resize(B,(1536,1024),interpolation=cv2.INTER_LANCZOS4).astype(np.float32); bl=cv2.GaussianBlur(up,(0,0),1.4); base=np.clip(up+(up-bl)*.7,0,255); out=base.copy(); PAD=60; ref=cv2.copyMakeBorder(cv2.cvtColor(up.astype(np.uint8),cv2.COLOR_BGR2GRAY),PAD,PAD,PAD,PAD,cv2.BORDER_REPLICATE)
s=1536/(1539.4286*1.5625); num=np.zeros_like(out); den=np.zeros(out.shape[:2]+(1,),np.float32)
for t in T:
    im=rd(t); y0,x0=130,162 if (im[300:800:20,8:12].mean()<14) else 108; c=im[y0:im.shape[0]-6,x0:im.shape[1]-6]; best=None; big=im.shape[1]==1104; S=1.1787 if big else s
    if big: c=im[20:-3,20:-3]
    for k in [S*(1+j*.001) for j in ((-9,-6,-3,0,3,6,9) if big else (-2,0,2))]:
        q=cv2.resize(c,None,fx=k,fy=k,interpolation=cv2.INTER_LANCZOS4 if big else cv2.INTER_AREA); r=cv2.matchTemplate(ref,cv2.GaussianBlur(cv2.cvtColor(q,cv2.COLOR_BGR2GRAY),(0,0),.8),cv2.TM_CCOEFF_NORMED); _,v,_,p=cv2.minMaxLoc(r)
        if best is None or v>best[0]: best=(v,p[0]-PAD,p[1]-PAD,q)
    v,x,y,q=best; print('  tile',t[-10:],'match %.3f at'%v,x,y); 
    if v<.9: continue
    # polish the fit
    h,w=q.shape[:2]; X0,Y0=max(0,x),max(0,y); X1,Y1=min(1536,x+w),min(1024,y+h); a=q[Y0-y:Y1-y,X0-x:X1-x].astype(np.float32); g=cv2.cvtColor(up[Y0:Y1,X0:X1].astype(np.uint8),cv2.COLOR_BGR2GRAY).astype(np.float32); W=np.eye(2,3,dtype=np.float32)
    try: _,W=cv2.findTransformECC(g,cv2.GaussianBlur(cv2.cvtColor(a.astype(np.uint8),cv2.COLOR_BGR2GRAY),(0,0),.8).astype(np.float32),W,cv2.MOTION_AFFINE,(3,30,1e-5),None,5)
    except cv2.error: pass
    a=cv2.warpAffine(a,W,(X1-X0,Y1-Y0),flags=cv2.INTER_LANCZOS4|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE); m=np.zeros((Y1-Y0+2,X1-X0+2),np.uint8); m[3:-3,3:-3]=1; d=cv2.distanceTransform(m,cv2.DIST_L2,3)[1:-1,1:-1]; d=np.minimum(d,28)[...,None]/28; num[Y0:Y1,X0:X1]+=a*d; den[Y0:Y1,X0:X1]+=d
k=np.minimum(den,1); out=np.where(den>0,num/np.maximum(den,1e-3),0)*k+base*(1-k); os.makedirs('ref/plates',exist_ok=True); cv2.imwrite(f'ref/plates/{i}.png',np.clip(out,0,255).astype(np.uint8)); print(i,'sharp area %.0f%%'%(k.mean()*100))
