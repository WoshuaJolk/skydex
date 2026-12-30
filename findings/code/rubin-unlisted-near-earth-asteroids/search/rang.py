import warnings; warnings.filterwarnings('ignore')
from orb import *; from linkall import loadn; import multiprocessing as mp,sys
f=pd.read_pickle('fast3.pkl'); N=pd.read_parquet('neo.parquet').set_index('pdes')
KM=1/1731.456837
def run(i):
    r=f.loc[i]; d=loadn(r.night); d=d[d.measurement_id.isin(r.ids)].drop_duplicates('visit').sort_values('mjd')
    if len(d)>60: d=d.iloc[np.linspace(0,len(d)-1,60).astype(int)]
    F=Fit(d.mjd.values,d.ra.values,d.dec.values,.12); rows=[]
    lz=np.log(np.geomspace(.01,2.2,30)); rv=np.arange(-36,37,6.)*KM
    def solve(l,v,p4):
        for _ in range(3):
            p=np.r_[p4,l,v/np.exp(l)]; r0=F.res(p); J=np.empty((len(r0),4)); h=[1e-6,1e-6,1e-5,1e-5]
            for k in range(4): q=p.copy(); q[k]+=h[k]; J[:,k]=(F.res(q)-r0)/h[k]
            dp=np.linalg.lstsq(J,-r0,rcond=None)[0]; p4=p4+dp
            if np.all(np.abs(dp)<np.array(h)*.3): break
        p=np.r_[p4,l,v/np.exp(l)]; r0=F.res(p); return p,np.sum(np.minimum(r0**2,16))
    p4=F.p0.copy()
    for l in lz:
        for v in rv:
            try: p,c=solve(l,v,np.array([F.p0[0],F.p0[2],F.p0[1],F.p0[3]]))
            except Exception: continue
            el=elements(F.state(p)); rows.append((np.exp(l),v/KM,c,el['a'],el['e'],el['i'],el['q']))
    g=pd.DataFrame(rows,columns='z v c a e i q'.split()); g=g[(g.e<.99)&(g.a<6)&(g.a>0.4)]
    if not len(g): return i,None
    dof=2*len(d)-6; s=max(1,g.c.min()/dof); w=np.exp(-(g.c-g.c.min())/2/s); w=w*np.where(g.e<.95,1,.2); w/=w.sum()
    def qt(c,p): k=np.argsort(g[c].values); return g[c].values[k][min(len(k)-1,np.searchsorted(np.cumsum(w.values[k]),p))]
    return i,dict(night=r.night,n=int(r.n),span=r.span,rate=r.rate,pa=r.pa,mag=r.mag,ra=r.ra,dec=r.dec,chi=g.c.min()/dof,z5=qt('z',.05),z50=qt('z',.5),z95=qt('z',.95),q5=qt('q',.05),q95=qt('q',.95),pneo=float(w[g.q<1.3].sum()),known=r.known[:22],mpc=r.mpc[:22])
if __name__=='__main__':
    mp.set_start_method('fork'); nn=f.groupby('grp').night.transform('nunique'); ctl=f[(f.known.str.contains(r'0\.\d\dd/0\.0[01]'))].index.tolist()
    unk=f[(nn==1)&(~f.index.isin(ctl))&(~f.mpc.str.contains(r'\(0\.\d'))&(f.n>=9)].index.tolist(); J=ctl[:14] if sys.argv[1]=='ctl' else unk
    with mp.Pool(6) as p: O={i:r for i,r in p.imap_unordered(run,J) if r}
    o=pd.DataFrame(O).T.sort_index()
    if sys.argv[1]=='ctl':
        from kep import radec; o['true']=[float(radec(N.loc[[k.split(' ')[0]+(' '+k.split(' ')[1] if not k.split(' ')[1][0]=='0' or '.' not in k.split(' ')[1] else '')]],f.t[i])[2][0]) for i,k in f.known.loc[o.index].items()]
    o.to_pickle(f'rang_{sys.argv[1]}.pkl'); print(o.to_string(float_format=lambda x:f'{x:.3f}'))
