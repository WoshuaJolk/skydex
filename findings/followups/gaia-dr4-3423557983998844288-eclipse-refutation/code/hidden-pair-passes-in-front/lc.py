"""Light curve of the target in small apertures, all sectors; search for more dips and for a repeating eclipse of an inner pair"""
from look import *
from scipy.ndimage import median_filter as mf
import json;LC={}
def curve(s):
    t,F,b,q,x,y,pc=load(s);i0=NB.sep.argmin();yy,xx=np.mgrid[:15,:15];m=(abs(xx-x[i0])<1.05)&(abs(yy-y[i0])<1.05);f=F[:,m].sum(1);dt=np.median(np.diff(t));o=np.ones(len(t),bool);out=f*0
    seg=np.cumsum(np.r_[0,np.diff(t)>.3])
    for g in np.unique(seg):
        j=np.flatnonzero(seg==g)
        if len(j)<60:o[j]=False;continue
        T=t[j]-t[j].mean();X=np.c_[np.ones(len(j)),T,pc[j]-np.median(pc[j],0),b[j]-np.median(b[j])];k=np.ones(len(j),bool)
        for _ in range(4):c=np.linalg.lstsq(X[k],f[j][k],rcond=None)[0];r=f[j]-X@c;k=abs(r)<4*1.4826*np.median(abs(r[k]))
        z=1+r/np.median(f[j]);w=int(1.0/dt)|1;z=z/mf(z,w,mode='nearest');out[j]=z;e=(t[j]-t[j][0]<.25)|(t[j][-1]-t[j]<.12);o[j[e]]=False
    return t[o],out[o],q[o]
if __name__=='__main__':
    for s in(43,44,45,71,72):
        t,z,q=curve(s);dt=np.median(np.diff(t));k=max(1,int(round(1/24/dt)));sd=1.4826*np.median(abs(z-np.median(z)));n=int((t[-1]-t[0])*12);g=np.linspace(t[0],t[-1],n);b=np.array([np.mean(z[abs(t-u)<1/24.]) if (abs(t-u)<1/24.).sum()>=.6*2*k else np.nan for u in g]);sb=1.4826*np.nanmedian(abs(b-1));j=np.argsort(np.where(np.isfinite(b),b,2))[:6];print('sector %d: %d points, %.1f d used, scatter per point %.4f, per 2 h %.5f | lowest 2 h: %s'%(s,len(t),len(t)*dt,sd,sb,', '.join('%.2f: %.4f (%.0f)'%(g[a],b[a]-1,(b[a]-1)/sb) for a in j)));LC[s]=[t.tolist(),z.tolist()]
    json.dump({k:[[round(a,4) for a in v[0]],[round(a,5) for a in v[1]]] for k,v in LC.items()},open('lc.json','w'),separators=(',',':'))
