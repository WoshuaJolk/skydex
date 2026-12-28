"""Light of the star, of its neighbours and of 14 empty places in every SPHEREx exposure. Star shape at known places (2MASS, VVV) and a sloping sky are fitted together"""
import glob,sys,numpy as np,pandas as pd
from multiprocessing import Pool
from scipy.ndimage import map_coordinates
C0=np.loadtxt('cat.txt');C=np.loadtxt('cat2.txt');Rj=7.5;rng=np.random.default_rng(2);P=[];G=(-.4,-.2,0,.2,.4);PX=(6.15/206265)**2*1e9
br=C[:,4]<15.6
while len(P)<14:
    a,b=rng.uniform(-40,40,2)
    if np.hypot(C[br,0]-a,C[br,1]-b).min()>8 and np.hypot(C[:,0]-a,C[:,1]-b).min()>5 and all(np.hypot(a-p,b-q)>6 for p,q in P):P.append((a,b))
B=sum(1<<b for b in(0,1,2,6,7,9,10,11,14,15,17,19))
def shape(p,xx,yy,x,y):return map_coordinates(p,[(yy-y)*5+16,(xx-x)*5+16],order=1,cval=0.)
def run(f):
    z=np.load(f);im=z['im'].astype(float);ny,nx=im.shape;yy,xx=np.mgrid[:ny,:nx];bad=~np.isfinite(im)|~(z['var']>0)|((z['fl']&B)>0);p=z['psf'];p=p/p.sum()*25;X=(C0[:,0]-92.5951059)*np.cos(np.radians(60.6686551))*3600;Y=(C0[:,1]+60.6686551)*3600
    M=np.linalg.lstsq(np.c_[X,Y,np.ones(len(X))],np.c_[z['x'],z['y']],rcond=None)[0];xy=np.c_[C[:,:2],np.ones(len(C))]@M;R=[]
    def fit(u,v,own,shift):
        if not(4<u<nx-5 and 4<v<ny-5):return None
        n=(np.hypot(xx-u,yy-v)<Rj)&~bad;core=bad[int(round(v))-1:int(round(v))+2,int(round(u))-1:int(round(u))+2].sum()
        if n.sum()<90 or core>1:return None
        j=[i for i in range(len(C)) if i!=own and np.hypot(xy[i,0]-u,xy[i,1]-v)<Rj+3];s=np.sqrt(z['var'][n]+(.02*np.clip(im[n]-np.median(im[n]),0,None))**2);best=None
        for dx in(G if shift else(0,)):
            for dy in(G if shift else(0,)):
                A=np.array([shape(p,xx[n],yy[n],u+dx,v+dy)]+[shape(p,xx[n],yy[n],*xy[i]) for i in j]+[np.ones(n.sum()),(xx[n]-u)/8,(yy[n]-v)/8]).T;q=np.linalg.lstsq(A/s[:,None],im[n]/s,rcond=1e-6)[0];c=(((im[n]-A@q)/s)**2).sum()
                if best is None or c<best[0]:best=(c,q[0]*PX,dx,dy)
        return best
    for i in range(10):
        b=fit(*xy[i],i,0)
        if b:R.append(('s%d'%i,b[1]))
    for k,(a,b_) in enumerate(P):
        b=fit(*(np.array([a,b_,1])@M),-1,0)
        if b:R.append(('e%d'%k,b[1]))
    b=fit(*xy[0],0,1);sh=np.linalg.solve(M[:2].T,[b[2],b[3]]) if b else(np.nan,np.nan)
    return [(f[3:-4],float(z['mjd']),float(z['lam']),k,v,*(sh if k=='s0' else(np.nan,np.nan))) for k,v in R]
if __name__=='__main__':
    with Pool(8) as pl:d=pd.DataFrame(sum(pl.map(run,sorted(glob.glob('pk/*.npz')),chunksize=8),[]),columns='exp mjd lam what f east north'.split());d.round(4).to_csv('spec_all.csv',index=False)
    E=[.7,.95,1.1,1.35,1.65,2.0,2.4,2.8,3.2,3.7,4.15,4.6,5.05];d['b']=pd.cut(d.lam,E);o=[]
    # clipped mean per band
    def cm(v):
        v=v.dropna().values
        for _ in range(5):k=abs(v-np.median(v))<3.5*1.48*np.median(abs(v-np.median(v)))+1e-9;v=v[k]
        return pd.Series(dict(f=v.mean(),e=v.std(ddof=1)/len(v)**.5,n=len(v)))
    a=d[d.what=='s0'].groupby('b',observed=True).f.apply(cm).unstack();a['lam']=d[d.what=='s0'].groupby('b',observed=True).lam.median();c=d[d.what=='s7'].groupby('b',observed=True).f.apply(cm).unstack();em=d[d.what.str[0]=='e'].groupby(['b','what'],observed=True).f.apply(cm).unstack().f.unstack();a['c']=c.f;a['ce']=c.e;a['empty']=em.mean(axis=1);a['empty_sd']=em.std(axis=1);a['ratio']=a.f/a.c;a['er']=a.ratio*np.hypot(a.e/a.f,a.ce/a.c);print(a.round(4).to_string());a.to_csv('spec.csv',index=False)
    q=d[d.what=='s0'];print(q.mjd.min(),q.mjd.max(),len(q))
