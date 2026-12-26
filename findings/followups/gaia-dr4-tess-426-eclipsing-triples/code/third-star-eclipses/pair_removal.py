"""Light left over after removing the pair's own folded light curve and slow drift; lists the deepest dips and rises."""
import numpy as np,pandas as pd,glob,re,sys
from multiprocessing import Pool
Y=pd.read_csv('short.csv').drop_duplicates('tic').set_index('tic');H=pd.read_csv('hits.csv')
def lc(f,ap=1.5,step=1/144):
    a=np.load(f);t,F,q=a['t'],a['F'],a['q'];g=np.isfinite(t)&(q==0)&(t>0)&(np.nansum(F,(1,2))!=0);t,F=t[g],F[g];c=F.shape[1]//2;y,x=np.indices(F.shape[1:]);r=np.hypot(x-c,y-c);m=np.nanmedian(F,0);A=r<=ap;B=(m<np.nanpercentile(m,30))&(r>3);b=np.nanmedian(F[:,B],1);f=np.nansum(F[:,A],1)-b*A.sum();d=np.median(np.diff(t));w=max(1,round(step/d))
    k,i,n=np.unique(np.floor(t/(w*d)).astype(int),return_inverse=True,return_counts=True);mean=lambda v:np.bincount(i,v)/n;t,f,b=mean(t),mean(f),mean(b);k=n>w/2;return t[k],f[k]/np.median(f[k]),b[k]
def basis(t,P,H=18,w=1.2,Hs=6):
    """folded curve (H waves), slow change of the first waves, and drift (knots every w days, split at gaps)"""
    p=2*np.pi*np.outer(t/P,np.arange(1,H+1));z=(t-t.mean())/np.ptp(t)*2;G=np.r_[0,np.cumsum(np.diff(t)>.4)];c=[np.cos(p),np.sin(p),np.cos(p[:,:Hs])*z[:,None],np.sin(p[:,:Hs])*z[:,None]];D=[]
    for k in np.unique(G):
        i=G==k;a,b=t[i].min(),t[i].max();n=max(2,int(round((b-a)/w))+1);x=np.linspace(a,b+1e-6,n);B=np.maximum(0,1-abs(t[:,None]-x)/(x[1]-x[0]))*i[:,None];D.append(B)
    return np.hstack(c+D)
def resid(t,f,P,w=1.2,it=25,H=18):
    X=basis(t,P,H,w);W=np.ones(len(t))
    for _ in range(it):
        q=np.linalg.lstsq(X*W[:,None],f*W,rcond=None)[0] if not _ else np.linalg.solve((X*W[:,None]).T@X+1e-9*np.eye(X.shape[1]),(X*W[:,None]).T@f);r=f-X@q;s=1.4826*np.median(abs(r));W=1/(1+(r/(2.5*s))**4)
    return r,s,X@q
def one(f):
    tic,k=map(int,re.findall(r'(\d+)_(\d+)\.npz',f)[0]);t,y,b=lc(f);P=Y.Pin[tic];r,s,m=resid(t,y,P);n=6;R=np.convolve(r,np.ones(n)/n,'same');S=1.4826*np.median(abs(R));O=[]
    e=np.minimum(t-t[0],t[-1]-t);g=np.r_[9,np.diff(t)];ed=np.array([min(abs(t[g>.4]-x).min() if (g>.4).any() else 9,9) for x in t]);ok=(ed>.3)&(e>.3)&(b<np.median(b)+4*np.std(np.sort(b)[:len(b)*3//4])+30)
    Q=np.where(ok,R,0)
    for sg in(-1,1):
        Z=Q.copy()*sg
        for _ in range(3):i=Z.argmax();O.append((sg*Z[i]/S,t[i],sg*Z[i]));Z[abs(t-t[i])<.4]=0
    h=H[(H.tic==tic)&(H.sector==k)];h=h.iloc[0] if len(h) else pd.Series(dict(kind="-",t=0,et=0))
    return tic,k,h.kind,h.t,h.et,S,O
if __name__=='__main__':
    with Pool(6) as p:R=p.map(one,sorted(glob.glob('cut/*.npz')))
    R.sort(key=lambda r:r[6][0][0])
    for tic,k,kind,t,et,S,O in R:print('%d S%d %-14s exp %.1f+-%.1f noise %.5f | dips '%(tic,k,kind,t,et,S)+'  '.join('%.0fs@%.2f %.4f'%o for o in O[:3])+' | rises '+' '.join('%.0fs@%.1f'%o[:2] for o in O[3:]))
