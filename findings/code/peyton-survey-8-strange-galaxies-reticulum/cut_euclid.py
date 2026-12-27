"""Peyton Survey VIII: Euclid's visible-light pictures (Data Release 1, VIS) on the pixel grid of Roman's cutouts.
usage: vis8.py LIST.pkl OUT.pkl THREADS   (LIST: list of dicts g, ra, dec, x, y, h, J; J turns arcseconds (east, north) into arcseconds along the axes of the Roman mosaic)"""
import sys,os,json,re,time,pickle,threading,numpy as np,cv2,concurrent.futures as cf
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','data_release_1','code')); from pslib import s3get
cv2.setNumThreads(1); EB='nasa-irsa-euclid-dr1'; PXA=.055; PV=.1
T=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'euclid_tiles.json'))); K=[k for k in T if T[k]['w'][0] is not None]; C=np.array([T[k]['w'][:4] for k in K]); r0,d0=np.radians(C[:,0]),np.radians(C[:,1]); V=np.column_stack([np.cos(d0)*np.cos(r0),np.cos(d0)*np.sin(r0),np.sin(d0)])
HD={}; LK=threading.Lock()
def pix(j,ra,de):
    w=T[K[j]]['w']; a,b,a0,b0=map(np.radians,(ra,de,w[0],w[1])); c=np.sin(b0)*np.sin(b)+np.cos(b0)*np.cos(b)*np.cos(a-a0); xi=np.degrees(np.cos(b)*np.sin(a-a0)/c); et=np.degrees((np.cos(b0)*np.sin(b)-np.sin(b0)*np.cos(b)*np.cos(a-a0))/c)
    m=np.array([[w[4] if w[4] is not None else w[8],w[5] or 0.],[w[6] or 0.,w[7] if w[7] is not None else w[9]]]); p=np.linalg.solve(m,[xi,et]); return p[0]+w[2]-1,p[1]+w[3]-1
def where(ra,de,need):
    v=np.array([np.cos(np.radians(de))*np.cos(np.radians(ra)),np.cos(np.radians(de))*np.sin(np.radians(ra)),np.sin(np.radians(de))]); o=np.argsort(-(V@v))[:6]; best=None
    for j in o:
        x,y=pix(j,ra,de); w=T[K[j]]['w']; m=min(x,y,w[10]-1-x,w[11]-1-y)
        if best is None or m>best[0]: best=(m,int(j),x,y)
    return best if best and best[0]>10 else None
def zp(j):
    k=T[K[j]]['VIS']
    if k not in HD:
        h=s3get(EB,k,(0,14399)).decode('latin1'); m=re.search(r'MAGZERO\s*=\s*([-+.\dEe]+)',h); HD[k]=float(m[1]) if m else None
    return HD[k]
def grab(j,x,y,h):
    t=T[K[j]]; N,M=int(t['w'][10]),int(t['w'][11]); off=t['off']; x0,y0=int(round(x))-h,int(round(y))-h; ya,yb=max(0,y0),min(M,y0+2*h); xa,xb=max(0,x0),min(N,x0+2*h); b=s3get(EB,t['VIS'],(off+4*N*ya+4*xa,off+4*N*(yb-1)+4*xb-1)); f=np.frombuffer(b[:len(b)//4*4],'>f4'); q=np.full((2*h,2*h),np.nan,'f4')
    for i in range(yb-ya): q[ya-y0+i,xa-x0:xb-x0]=f[i*N:i*N+(xb-xa)]
    return q,x0,y0
def one(r):
    b=where(r['ra'],r['dec'],0)
    if b is None: return r['g'],None
    _,j,x,y=b; h=r['h']; hv=int(np.ceil(h*PXA/PV*1.45))+6; t,x0,y0=grab(j,x,y,hv); bad=float(np.mean(~np.isfinite(t)|(t==0)))
    z=zp(j) or 24.5; t=np.where(np.isfinite(t)&(t!=0),t,np.nan)*10**(-.4*(z-23.9))*100*0.0425451   # MJy/sr
    e=t[np.isfinite(t)]
    if e.size<100: return r['g'],None
    m=np.median(e); s=1.4826*np.median(np.abs(e-m)); e=e[np.abs(e-m)<3*s]; m=np.median(e); s=e.std()
    # affine: arcseconds east, north -> VIS pixels, from two small steps
    cd=np.cos(np.radians(r['dec'])); xe,ye=pix(j,r['ra']+10/3600/cd,r['dec']); xn,yn=pix(j,r['ra'],r['dec']+10/3600); A=np.array([[(xe-x)/10,(xn-x)/10],[(ye-y)/10,(yn-y)/10]]); B=A@np.linalg.inv(np.array(r['J']))*PXA
    u=np.arange(2*h)+int(round(r['x']))-h-r['x']; v=np.arange(2*h)+int(round(r['y']))-h-r['y']; U,W=np.meshgrid(u,v); mx=(B[0,0]*U+B[0,1]*W+x-x0).astype('f4'); my=(B[1,0]*U+B[1,1]*W+y-y0).astype('f4')
    q=cv2.remap(np.nan_to_num(t-m).astype('f4'),mx,my,cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT,borderValue=0); n=cv2.remap(np.isnan(t).astype('f4'),mx,my,cv2.INTER_NEAREST,borderMode=cv2.BORDER_CONSTANT,borderValue=1)>.5; q[n]=np.nan
    return r['g'],dict(raw=q,noise=float(s),tile=K[j],zp=z,bad=bad,key=T[K[j]]['VIS'])
if __name__=='__main__':
    L=pickle.load(open(sys.argv[1],'rb')); O=pickle.load(open(sys.argv[2],'rb')) if os.path.exists(sys.argv[2]) else {}; L=[r for r in L if r['g'] not in O]; t=time.time(); bad=0
    with cf.ThreadPoolExecutor(int(sys.argv[3])) as ex:
        F=[ex.submit(one,r) for r in L]
        for k,f in enumerate(cf.as_completed(F)):
            try: g,d=f.result(); O[g]=d
            except Exception as e: bad+=1; print('ERR',repr(e)[:150],flush=True)
            if k%250==249: print(k+1,round(time.time()-t),'s errors',bad,flush=True)
    pickle.dump(O,open(sys.argv[2]+'.t','wb'),protocol=5); os.replace(sys.argv[2]+'.t',sys.argv[2]); print('DONE',len(O),'without a picture',sum(v is None for v in O.values()),round(time.time()-t),'s',flush=True)
