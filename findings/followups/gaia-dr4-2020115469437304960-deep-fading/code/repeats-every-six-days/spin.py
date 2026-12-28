"""Does the quiet star repeat with a period? Same test on 24 neighbours. ZTF DR24 light curves, corrected with the neighbours themselves."""
import pandas as pd,numpy as np,glob
from astropy.timeseries import LombScargle
T=2020115469437304960;S={}
for f in glob.glob('zc/*.csv'):
    d=pd.read_csv(f);d=d[(d.catflags==0)&d.filtercode.isin(['zg','zr'])];d['b']=d.filtercode.str[1];d=d[d.groupby('oid').oid.transform('size')>60]
    q=(d.mjd<59470)|(d.mjd>59900);d['m']=d.mag-d.oid.map(d[q].groupby('oid').mag.median());d['e']=(d.mjd*1000).round();S[int(f[3:-4])]=d
C=pd.concat([d.assign(i=i) for i,d in S.items() if i!=T]);C=C[abs(C.m)<.4];Z=C.groupby(['b','field','e']).m.agg(['median','size']);Z=Z[Z['size']>=10]['median']
def nights(i,b):
    d=S[i];d=d[d.b==b].join(Z.rename('z'),on=['b','field','e'],how='inner');d['m']=d.m-d.z;n=d.groupby(d.mjd.round()).agg(t=('mjd','mean'),m=('m','median'));n=n[(n.t<59470)|(n.t>59900)];n=n[abs(n.m-n.m.median())<.2];n['v']=n.m-n.m.rolling(31,center=True,min_periods=8).median();return n.dropna()
F=np.arange(1/40,.5,1/2800/6);R=[];N={}
for i in S:
    o=[i]
    for b in'gr':
        n=nights(i,b);p=LombScargle(n.t,n.v).power(F);k=p.argmax();o+=[len(n),n.v.std(),1/F[k],p[k]];N[i,b]=(n,p)
    pp=N[i,'g'][1]*0+N[i,'g'][1]*N[i,'r'][1];o+=[1/F[pp.argmax()],pp.max()];R.append(o)
R=pd.DataFrame(R,columns='id ng sg Pg pg nr sr Pr pr Pgr pgr'.split()).sort_values('pgr',ascending=False);print(R.round(4).to_string());R.to_csv('spin_controls.csv',index=False)
fo=lambda P,n:np.linalg.lstsq(np.c_[np.sin(2*np.pi*n.t/P),np.cos(2*np.pi*n.t/P),np.ones(len(n))],n.v,rcond=None)[0]
P0=R[R.id==T].Pgr.iloc[0];g,r=N[T,'g'][0],N[T,'r'][0]
for nm,n in(('g',g),('r',r)):
    rng=np.random.default_rng(1);B=[]
    for _ in range(300):
        c=fo(P0,n.iloc[rng.integers(0,len(n),len(n))]);B.append(np.hypot(*c[:2]))
    c=fo(P0,n);print(nm,'P %.4f half-amplitude %.4f +- %.4f phase %.3f'%(P0,np.hypot(*c[:2]),np.std(B),np.arctan2(c[0],c[1])/2/np.pi%1))
    for a,b in((58100,58600),(58600,58970),(58970,59240),(59240,59470),(59900,60120),(60120,60450),(60450,60800),(60800,61400)):
        k=n[(n.t>a)&(n.t<b)]
        if len(k)>25:c=fo(P0,k);p=LombScargle(k.t,k.v).power(F);print('  %d-%d n%d half-amp %.4f+-%.4f phase %.2f best period %.2f'%(a,b,len(k),np.hypot(*c[:2]),k.v.std()*(2/len(k))**.5,np.arctan2(c[0],c[1])/2/np.pi%1,1/F[p.argmax()]))
pd.concat([g.assign(b='g'),r.assign(b='r')]).round(5).to_csv('quiet_nights.csv',index=False)
