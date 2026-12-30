"""Conditional timing and proxy-depth spread across two compact samples."""
from audit import f,np,pd,R,predict

def spread():
    f.setup(R)
    ids=np.arange(150,270)
    a=pd.read_csv(R/'forecast.csv')
    ix=a.halfcycle.values-ids[0]+len(f.obs)
    t,d=[],[]
    for i in range(2):
        c=pd.read_csv(R/f'draws{i}.csv',float_precision='round_trip')
        for p in c[f.names].values[np.linspace(0,len(c)-1,64,dtype=int)]:
            m,_,dep,_=predict(p,ids)
            t.append(m[ix])
            d.append(dep[ix])
    tab=a[['halfcycle']].copy()
    for key,y in [('btjd',t),('depth',d)]:
        for q in [16,50,84]:tab[key+str(q)]=np.percentile(y,q,axis=0)
    return tab

if __name__=='__main__':
    spread().to_csv(R/'spread.csv',index=False,lineterminator='\n')
