"""The same period search (box of 25% of the period) on the star and 30 neighbours. ZTF DR24."""
import pandas as pd,numpy as np,glob,json
from multiprocessing import Pool
sc=dict(g=1.,r=.62,i=.42)
def load(f):
    d=pd.read_csv(f);d=d[d.catflags==0];d['f']=d.filtercode.str[1];d=d[d.groupby('oid').oid.transform('size')>25];d['m']=d.mag-d.groupby('oid').mag.transform('median')
    n=d.groupby(['f',d.mjd.round()]).agg(t=('mjd','mean'),m=('m','median')).reset_index(level=0);n['g']=n.m/n.f.map(sc);y=n.groupby(n.t.round()).agg(t=('t','mean'),g=('g','median'));return y.t.values,y.g.values
Fq=np.arange(1/120,1/10,1/2700/8)
def bls(t,g,F=Fq):
    o=[]
    for f in F:
        ph=(t*f)%1;b=np.bincount((ph*20).astype(int),g,20);n=np.bincount((ph*20).astype(int),None,20);b2=sum(np.roll(b,-k) for k in range(5));n2=sum(np.roll(n,-k) for k in range(5));S,N=b.sum(),n.sum();s=(b2/np.maximum(n2,1)-(S-b2)/np.maximum(N-n2,1))*np.sqrt(n2*(N-n2)/N);s[n2<8]=0;o.append(s.max())
    return np.array(o)
def one(f):
    t,g=load(f);s=bls(t,g);a=abs(Fq-1/41.15)<.0002;return f[3:-4],len(t),g.std(),1/Fq[s.argmax()],s.max()/g.std(),s[a].max()/g.std(),s.max()
if __name__=='__main__':
    fs=['zc/star.csv']+sorted(f for f in glob.glob('zc/*.csv') if 'star' not in f)
    with Pool(6) as p:R=p.map(one,fs)
    D=pd.DataFrame(R,columns='id nights sd bestP signif signif_41.15 strength'.split()).sort_values('signif',ascending=False).round(3);print(D.to_string(index=False));D.to_csv('controls.csv',index=False)
    # is it the calendar? shuffle whole nights inside each year
    t,g=load(fs[0]);yr=((t-58119)/365.25).astype(int);rng=np.random.default_rng(1);F=Fq[::4];best=bls(t,g,F).max();h=[]
    for _ in range(60):
        G=g.copy()
        for y in np.unique(yr):   # shift the light of each year by a random time (keeps the length of the dips)
            k=np.where(yr==y)[0];G[k]=np.roll(g[k],rng.integers(len(k)))
        h.append(bls(t,G,F).max())
    print('star %.2f; same dips moved by a random time in each year, 60 times: median %.2f, highest %.2f'%(best,np.median(h),max(h)))
