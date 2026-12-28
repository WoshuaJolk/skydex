from refine import *
def fit(root,sign):
    v=pd.read_csv(root/'visits.csv')
    d=pd.read_parquet(root/'input.parquet')
    q=pd.read_parquet(root/('tri%d.parquet'%sign))
    pp=np.load(root/('quad%d.npy'%sign))
    print(root,sign,'proposals',len(pp),flush=True)
    fits=[];of=OrbitFit(v,d,sign)
    rs={i:r for i,r in zip(np.unique(pp[:,4]),q.iloc[np.unique(pp[:,4])].itertuples(index=False))}
    t0=time.monotonic()
    remembered=defaultdict(list)
    order=sorted(pp,key=lambda x:(-x[5],-(of.t[of.ep[x[3]]]-of.t[of.ep[x[0]]])))
    for j,z in enumerate(order):
        ix=tuple(z[:4]);k=z[4]
        if any(all(h in r for h in ix) for r in remembered[ix[0]]):continue
        f=of.test(ix,k,rs[k],z[5])
        fits.append(f)
        if f[-2]:
            p=set(map(int,f[0].split()))
            for u in p:remembered[u].append(p)
        if j%5000==0:print(j,len(fits),round(time.monotonic()-t0,1),flush=True)
    df=pd.DataFrame(fits,columns=cols).sort_values(['n','rms'],ascending=[False,True])
    hit=df[df['pass']==True].drop_duplicates('ids')
    df.to_parquet(root/('assessed%d.parquet'%sign),index=False,compression='zstd')
    hit.to_csv(root/('accepted%d.csv'%sign),index=False)
    print('tested',len(df),'accepted',len(hit),hit.n.value_counts().to_dict(),'injected',hit[hit.truth>=0].truth.nunique(),'elapsed',round(time.monotonic()-t0,1),flush=True)
    if len(hit):print(hit[hit.truth<0]['ids span n R q inc fesc rms mag dmag'.split()].head(8).round(3).to_string(index=False))
    return hit
if __name__=='__main__':
 root=Path(sys.argv[1])
 for s in [1,-1]:
    fit(root,s)
    if 'raw' in str(root):
        from confirm import projections
        projections(root,s)
