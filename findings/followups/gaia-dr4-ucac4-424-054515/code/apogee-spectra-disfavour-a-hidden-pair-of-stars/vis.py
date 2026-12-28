"""Each APOGEE visit against the mean of all visits: the giant cancels, moving lines stay"""
import os;os.environ.setdefault('KIND','giant')
from so import *;from multiprocessing import Pool
from scipy.ndimage import uniform_filter1d as uf
SHV=np.arange(-45,46)
def visits(i):
    h=fits.open(f'vis/{S.apogee_id[i]}.fits');F,E_,B=(h[k].data for k in(1,2,3));o,_,m=load(S.apogee_id[i]);out=[]
    if F.ndim<2 or F.shape[0]<4:return None
    V=F[2:].astype(float);e=E_[2:].astype(float);bad=(B[2:]&(1|2|4|8|16|32|64|4096))>0;ok=OK&(V>0)&(e>0)&~bad
    sn=np.array([np.median((a/b)[k]) if k.sum()>2000 else 0 for a,b,k in zip(V,e,ok)]);keep=sn>35
    if keep.sum()<3:return None
    V,e,ok,sn=V[keep],e[keep],ok[keep],sn[keep];L=[]
    c0=np.where(o>.2,o,np.nan)
    for a,b,k in zip(V,e,ok):
        g=k&np.isfinite(c0);r=np.where(g,a/np.where(g,c0,1),0);w=uf(g*1.,401);lv=uf(r,401)/np.maximum(w,1e-9)
        for it in(0,1):   # level each visit against the combined spectrum
            g2=g&(abs(r/lv-1)<.08);lv=uf(np.where(g2,r,0),401)/np.maximum(uf(g2*1.,401),1e-9)
        L.append((np.where(g,r/lv*np.where(g,c0,0),np.nan),np.where(g,b/np.where(g,c0,1)/lv,np.nan)))
    X=np.array([l[0] for l in L]);EE=np.array([l[1] for l in L]);return X,EE,sn,keep
def diff(X,EE,sn):
    w=np.where(np.isfinite(X),1/EE**2,0);w=np.where(np.isfinite(w),w,0);n=len(X);out=[]
    tot=w.sum(0);sx=(np.nan_to_num(X)*w).sum(0)
    for k in range(n):   # visit minus mean of the others
        ow=tot-w[k];g=(w[k]>0)&(ow>0);d=np.where(g,np.nan_to_num(X[k])-np.where(ow>0,(sx-np.nan_to_num(X[k])*w[k])/np.where(ow>0,ow,1),0),0);er=np.where(g,np.sqrt(1/np.where(g,w[k],1)+1/np.where(ow>0,ow,1)),1e9);er=np.hypot(er,.003);out.append((np.clip(d,-.1,.1),er))
    return out
TB=np.array([[hp(np.roll(T[t],s)) for s in SHV] for t in ('T3700','T4400','T5200')])
def score(D,U=None):
    r=[]
    for d,er in D:
        w=np.where(OK,1/er,0);y=hp(d)*w;g=(w>1)&(y!=0);A=TB.reshape(-1,N)*w
        if U is not None:q=np.linalg.qr((U*w).T)[0];y=y-q@(q.T@y);A=A-(A@q)@q.T
        sc=1.4826*np.median(abs(y[g]));n=(A*A).sum(1);z=(A@y)/np.sqrt(n)/sc;r.append((z.max(),SHV[z.argmax()%len(SHV)]*KMS,(z/np.sqrt(n)*sc)[z.argmax()]))
    return r
