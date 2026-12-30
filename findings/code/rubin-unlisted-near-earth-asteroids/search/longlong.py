from falselink import *
if __name__=='__main__':
    rng=np.random.default_rng(11); L=lambda r:r.span>=20
    P=[(i,k) for i,a in f.iterrows() for k,b in f.iterrows() if gate(a,b) and L(a) and L(b)]; E=np.array([off(f.loc[i],f.loc[k]) for i,k in P]); tot=np.mean([(np.hypot(*(E[:,:2]+rng.uniform(-1.5,1.5,(len(P),2))).T)<E[:,2]).sum() for _ in range(400)]); J=[]
    for m in rng.choice(len(P),110,replace=False): i,k=P[m]; r=E[m,2]*np.sqrt(rng.random()); t=rng.uniform(0,2*np.pi); J.append((i,k,(-E[m,0]+r*np.cos(t)),(-E[m,1]+r*np.sin(t))))
    mp.set_start_method('fork')
    with mp.Pool(5) as p: R=p.map(fit,J,chunksize=1)
    g=pd.DataFrame([r for r in R if r]); a=pd.read_pickle('falselink.pkl'); a=a[(a.spa>=20)&(a.spb>=20)]; print('long+long wrong pairs',len(P),'| in circle per search',round(tot,2),'| fitted',len(g),'passing',int(g.ok.sum()),'smallest med',g.med.min().round(2),'| first run long+long',len(a),'passing',int(a.ok.sum()),a.med.min())
    g.to_pickle('long.pkl'); w=pd.read_pickle('weak1.pkl'); print(len(w),int(w.ok.sum()))
