"""Extract a compact deterministic sample and audit the archived chains."""
from audit import R,f,np,pd,json

def extract(prefix,write=False):
    a=np.load(R/(prefix+'chain.npz'),allow_pickle=False)
    diag=json.loads((R/(prefix+'diagnostics.json')).read_text())
    c,l=a['chain'],a['logp']
    assert c.shape==(len(diag['modes']),diag['steps_per_node']//5,48,22)
    assert list(a['names'])==f.names+f.extra and int(a['thin'])==5
    c,l=c[:,c.shape[1]//3:],l[:,l.shape[1]//3:]
    for i,(x,y) in enumerate(zip(c,l)):
        d=diag['modes'][str(i)]
        assert abs(y.max()-d['MAP_logp'])<1e-7 and not d['converged']
        x=x.reshape(-1,22)
        np.testing.assert_allclose(x[y.argmax()],[d['MAP'][k] for k in a['names']])
        np.testing.assert_allclose(np.median(x,axis=0),[d['quantiles']['50'][k] for k in a['names']])
        ix=np.unique(np.r_[np.arange(0,len(x),79),y.argmax()])
        table=pd.DataFrame(x[ix],columns=a['names'])
        table['logp']=y.ravel()[ix]
        file=R/(prefix+'draws'+str(i)+'.csv')
        if write:table.to_csv(file,index=False,lineterminator='\n')
        else:np.testing.assert_allclose(table,pd.read_csv(file),atol=1e-10)
    if not prefix:
        x=c.reshape(2,-1,22)
        m=np.median(x,axis=1)
        delta=abs(m[0]-m[1])
        table=pd.DataFrame(dict(parameter=a['names'],low_start=m[0],high_start=m[1],
            pooled_sigma=delta/x.std((0,1)),combined_sigma=delta/np.linalg.norm(x.std(1),axis=0)))
        table[['q16','q50','q84']]=np.percentile(x,[16,50,84],axis=(0,1)).T
        file=R/'agreement.csv'
        if write:table.to_csv(file,index=False,lineterminator='\n')
        else:pd.testing.assert_frame_equal(table,pd.read_csv(file))
if __name__=='__main__':
    for prefix in ('','initial_'):extract(prefix,True)
