"""Light of the giant, of its neighbours and of 14 empty places in every SPHEREx exposure. Star shape at known places (2MASS, VVV) and a sloping sky are fitted together"""
import glob,sys,numpy as np,pandas as pd
from multiprocessing import Pool
from scipy.ndimage import map_coordinates
C0=np.loadtxt('cat.txt');C=np.loadtxt('cat2.txt');Rj=7.5;rng=np.random.default_rng(2);P=[];G=(-.4,-.2,0,.2,.4);PX=(6.15/206265)**2*1e9
br=C[:,4]<12.6
while len(P)<14:
    a,b=rng.uniform(-40,40,2)
    if np.hypot(C[br,0]-a,C[br,1]-b).min()>8 and np.hypot(C[:,0]-a,C[:,1]-b).min()>5 and all(np.hypot(a-p,b-q)>6 for p,q in P):P.append((a,b))
B=sum(1<<b for b in(0,1,2,6,7,9,10,11,14,15,17,19))
def shape(p,xx,yy,x,y):return map_coordinates(p,[(yy-y)*5+16,(xx-x)*5+16],order=1,cval=0.)
def run(f):
    z=np.load(f);im=z['im'].astype(float);ny,nx=im.shape;yy,xx=np.mgrid[:ny,:nx];bad=~np.isfinite(im)|~(z['var']>0)|((z['fl']&B)>0);p=z['psf'];p=p/p.sum()*25;X=(C0[:,0]-263.59529)*np.cos(np.radians(36.714))*3600;Y=(C0[:,1]+36.71401)*3600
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
    for i in range(16):
        b=fit(*xy[i],i,0)
        if b:R.append(('s%d'%i,b[1]))
    for k,(a,b_) in enumerate(P):
        b=fit(*(np.array([a,b_,1])@M),-1,0)
        if b:R.append(('e%d'%k,b[1]))
    b=fit(*xy[0],0,1);sh=np.linalg.solve(M[:2].T,[b[2],b[3]]) if b else(np.nan,np.nan)
    return [(f[3:-4],float(z['mjd']),float(z['lam']),k,v,*(sh if k=='s0' else(np.nan,np.nan))) for k,v in R]
if __name__=='__main__':
    with Pool(8) as pl:d=pd.DataFrame(sum(pl.map(run,sorted(glob.glob('pk/*.npz')),chunksize=8),[]),columns='exp mjd lam what f east north'.split());d.round(4).to_csv('spec_all.csv',index=False)
    E=[.7,.82,.95,1.1,1.35,1.52,1.8,2.0,2.4,2.8,3.2,3.7,4.15,4.6,5.1];d['b']=pd.cut(d.lam,E);s=d[d.what=='s0'];e=d[d.what.str[0]=='e'].groupby(['b','what'],observed=True).f.median().unstack()
    t=s.groupby('b',observed=True).agg(lam=('lam','median'),n=('f','size'),f=('f','median'),sd=('f','std'));t['empty_median']=e.median(axis=1);t['empty_sd']=1.48*(e.sub(e.median(axis=1),axis=0)).abs().median(axis=1);t['empty_std']=e.std(axis=1);print(len(s),'exposures of the star');print(t.round(2).to_string());t.to_csv('spec.csv',index=False)
    print('neighbours: SPHEREx / 2MASS at J, H, K')
    for i in range(1,16):
        k=d[d.what=='s%d'%i];r=[]
        for m,l,z0 in zip(C[i,2:5],(1.235,1.662,2.159),(1594,1024,666.7)):q=k[abs(k.lam-l)<.13].f;r.append(q.median()/(z0*1e3*10**(-.4*m)) if len(q)>2 else np.nan)
        if np.isfinite(r).any():print('  %d K %.1f, %.0f arcsec away:'%(i,C[i,4],np.hypot(*C[i,:2])),np.round(r,2))
    q=s[s.lam>2.4];print('place of the light, longer than 2.4 micron: east %.2f +- %.2f, north %.2f +- %.2f arcsec (n %d)'%(q.east.mean(),q.east.std()/len(q)**.5,q.north.mean(),q.north.std()/len(q)**.5,len(q)))
    s=s.assign(half=np.where(s.mjd<61000,'Aug-Dec 2025',np.where(s.mjd<61200,'Jan-May 2026','Jun-Sep 2026')));print(s.groupby(['b','half'],observed=True).f.agg(['median','size']).unstack().round(2).to_string());print(s.mjd.min(),s.mjd.max(),sorted(set((s.mjd//30*30).astype(int))))
