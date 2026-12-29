import sys; from falselink import *
if __name__=='__main__':
    o=pd.read_pickle('final19.pkl').reset_index(drop=True); lab={r.obj:f'NE{k+1:02d}' for k,r in o.iterrows()}
    rng=np.random.default_rng(int(sys.argv[1])); short=lambda r:(r.span<20)
    P=[(i,k) for i,a in f.iterrows() for k,b in f.iterrows() if gate(a,b) and (short(a)!=short(b))]
    E=np.array([off(f.loc[i],f.loc[k]) for i,k in P]); tot=np.mean([(np.hypot(*(E[:,:2]+rng.uniform(-1.5,1.5,(len(P),2))).T)<E[:,2]).sum() for _ in range(400)])
    J=[]
    for m in rng.choice(len(P),110,replace=len(P)<110): i,k=P[m]; r=E[m,2]*np.sqrt(rng.random()); t=rng.uniform(0,2*np.pi); J.append((i,k,(-E[m,0]+r*np.cos(t)),(-E[m,1]+r*np.sin(t))))
    C=[]
    for ob in o.obj:
        s=f[f.obj==ob].sort_values('t'); 
        for x in range(len(s)-1): C.append((s.index[x],s.index[x+1],0.,0.))
    mp.set_start_method('fork')
    with mp.Pool(6) as p: R=p.map(fit,C+J,chunksize=1)
    print('REAL'); 
    for r in R[:len(C)]:
        if r: print(lab[f.obj[r['i']]],{k:(round(float(v),3)) for k,v in r.items()})
    g=pd.DataFrame([r for r in R[len(C):] if r]); print('short+long wrong pairs available',len(P),'| in circle by chance per search',round(tot,2),'| fitted',len(g),'passing',int(g.ok.sum())); print(g.sort_values('med').head(10).round(3).to_string()); g.to_pickle(f'weak{sys.argv[1]}.pkl')
