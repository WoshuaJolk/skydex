"""Star's own variation and any second signal in each TESS sector"""
from dip import *
def bls(t,f,ex,Ps,d):
    out=[]
    for p in Ps:
        n=int(p/(d/24)*3);b=((t/p%1)*n).astype(int);s=np.bincount(b,f-1,n);c=np.bincount(b,None,n);s3=s+np.roll(s,1)+np.roll(s,2);c3=c+np.roll(c,1)+np.roll(c,2);v=np.where(c3>5,-s3/np.sqrt(np.maximum(c3,1)),0);out.append(v.max())
    return np.array(out)
for s in EX:
    t,f,b=light(s);ex=max(EX[s],10);h=(((t-T0)/P+.5)%1-.5)*P*24;off=abs(h)>.65
    # sine periods with offsets per orbit
    seg=np.r_[0,np.cumsum(np.diff(t)>1.)];F=np.arange(.05,12,.004);O=(seg[:,None]==np.unique(seg)).astype(float)
    def amp(fr,m):
        A=np.c_[O,O*(t-t.mean())[:,None],np.cos(2*np.pi*fr*t),np.sin(2*np.pi*fr*t)][m];return A
    B=np.c_[O,O*(t-t.mean())[:,None]][off];c0=np.linalg.lstsq(B,f[off],rcond=None)[0];r=f[off]-B@c0;w=abs(r)<5*1.48*np.median(abs(r));T_=t[off][w];r=r[w];z=np.exp(-2j*np.pi*np.outer(F,T_))@r*2/len(r);a=abs(z)*100;i=np.argsort(-a);u=[]
    for j in i:
        if all(abs(F[j]-F[k])>.06 for k in u):u.append(j)
        if len(u)==5:break
    k1=abs(np.exp(-2j*np.pi*T_/P)@r*2/len(r))*100
    # after smoothing: point scatter and box search with the known dips removed
    n=int(8*60/ex);from scipy.ndimage import median_filter;q=np.full(len(f),np.nan)
    for g in np.unique(seg):m=seg==g;q[m]=f[m]/median_filter(f[m],min(n|1,m.sum()//2*2-1))
    ok=abs(q-1)<6*1.48*np.nanmedian(abs(q-1));Ps=1/np.linspace(1/6,1/.12,14000)
    A=bls(t[ok],q[ok],ex,Ps,.8);k2=ok&off;C=bls(t[k2],q[k2],ex,Ps,.8);sd=q[ok].std();j=np.argsort(-C)[:1];print('S%d sine periods (d: %%): %s | at dip period %.3f%% | box search best %.4f d snr %.1f; dips masked best %.4f d snr %.1f (median %.1f)'%(s,' '.join('%.3f:%.3f'%(1/F[x],a[x]) for x in u),k1,Ps[A.argmax()],A.max()/sd,Ps[j[0]],C.max()/sd,np.median(C)/sd))
