"""Peyton Survey VII, Roman: color cutouts of whole cells, and raw cutouts of the chosen galaxies.
usage: cut_pictures.py LIST.pkl OUTDIR CANDDIR THREADS   (LIST: dict cell-key -> {'prog','cell','keys':[(filter,s3key)...] (R,G,B or R,B),'gal':DataFrame,'cand':DataFrame})"""
import sys,os,io,time,pickle,re,gc,numpy as np,cv2,concurrent.futures as cf,traceback,warnings; warnings.filterwarnings('ignore')
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','data_release_1','code'))
import roman; from roman import *
cv2.setNumThreads(1)
L=pickle.load(open(sys.argv[1],'rb')); O=sys.argv[2]; OC=sys.argv[3]; NT=int(sys.argv[4]); os.makedirs(O,exist_ok=True); os.makedirs(OC,exist_ok=True); PX=0.055; S=192
W3={'f062':2.3,'f087':1.6,'f106':1.3,'f129':1.12,'f146':1.15,'f158':1.0,'f184':.95,'f213':.95}
def plane(k):
    for n in range(4):
        try: a,y,_=load(k); break
        except Exception as e:
            if n==3: raise
            time.sleep(2+3*n)
    return a
def cutsq(a,x,y,h):
    x0,y0=int(round(x))-h,int(round(y))-h; t=np.full((2*h,2*h),np.nan,'f4'); xa,ya=max(0,x0),max(0,y0); xb,yb=min(a.shape[1],x0+2*h),min(a.shape[0],y0+2*h)
    if xb>xa and yb>ya: t[ya-y0:yb-y0,xa-x0:xb-x0]=a[ya:yb,xa:xb]
    return t
def one(key):
    out=f'{O}/{key}.pkl'; oc=f'{OC}/{key}.pkl'; e=L[key]; hasc=e.get('cand') is not None and len(e['cand'])>0; need=not os.path.exists(out); needc=hasc and not os.path.exists(oc)
    if not need and not needc: return key,-1
    I=[]
    for f,k in e['keys']:
        a=np.nan_to_num(plane(k).astype('f4')); g=a[::7,::7]; g=g[g!=0]
        if len(g)<500:
            if need: pickle.dump([],open(out,'wb'))
            if needc: pickle.dump([],open(oc,'wb'))
            return key,0
        m=np.median(g); s=1.4826*np.median(np.abs(g-m)); g=g[np.abs(g-m)<3*s]; m=np.median(g); s=g.std(); z=a==0; a-=m; a[z]=np.nan; I.append((f,a,float(s)))
    if needc:
        R=[]
        for r in e['cand'].itertuples():
            bx=max(r.bbox_xmax-r.bbox_xmin,r.bbox_ymax-r.bbox_ymin); h=int(np.clip(max(1.15*bx,5.2*r.semimajor/PX,64),64,900))
            R.append(dict(g=int(r.g),h=h,x=float(r.x_centroid),y=float(r.y_centroid),bands=[f for f,_,_ in I],noise=[s for _,_,s in I],raw=[cutsq(a,r.x_centroid,r.y_centroid,h) for _,a,_ in I],keys=[k for _,k in e['keys']]))
        pickle.dump(R,open(oc+'.t','wb'),protocol=5); os.replace(oc+'.t',oc)
    if not need: return key,0
    I=[(a*W3[f],s*W3[f]) for f,a,s in I]; R=[]
    for r in e['gal'].itertuples():
        x,y=r.x_centroid,r.y_centroid; bx=max(r.bbox_xmax-r.bbox_xmin,r.bbox_ymax-r.bbox_ymin); h=int(np.clip(max(0.72*bx,3.4*r.semimajor/PX,40),40,600)); T=[]; bad=False
        for a,s in I:
            t=cutsq(a,x,y,h)
            if np.isnan(t).mean()>.12: bad=True; break
            T.append(np.nan_to_num(t))
        if bad: continue
        C=[cv2.resize(t,(S,S),interpolation=cv2.INTER_AREA if h>S/2 else cv2.INTER_CUBIC) for t in T]
        if len(C)==2: C=[C[0],(C[0]+C[1])/2,C[1]]
        elif len(C)==1: C=[C[0]]*3
        C=np.stack(C,-1); i=np.maximum(C.mean(-1),1e-9); n=np.mean([s for _,s in I]); pk=np.percentile(i[S//2-12:S//2+12,S//2-12:S//2+12],90); Q=9.; st=max(6*n,pk/22)
        f=np.arcsinh(Q*i/st)/Q/i*0.42; rgb=np.clip(C*f[...,None]*2.2+.03,0,None); mx=rgb.max(-1,keepdims=True); rgb=np.where(mx>1,rgb/mx,rgb); rgb=np.flipud(rgb)
        ok,b=cv2.imencode('.jpg',(rgb[...,::-1]*255).astype('u1'),[1,88]); R.append((int(r.Index),h,b.tobytes()))
    pickle.dump(R,open(out+'.t','wb')); os.replace(out+'.t',out); return key,len(R)
t=time.time(); n=0; keys=list(L); print('cells',len(keys),flush=True)
with cf.ThreadPoolExecutor(NT) as ex:
    fs=[ex.submit(one,k) for k in keys]
    for j,fu in enumerate(cf.as_completed(fs)):
        try: k,m=fu.result(); n+=max(m,0)
        except Exception as e: print('ERR',repr(e)[:160],flush=True); continue
        if j%25==0: print(j+1,n,round(time.time()-t),'s',flush=True)
print('DONE',n,round(time.time()-t),'s',flush=True)
