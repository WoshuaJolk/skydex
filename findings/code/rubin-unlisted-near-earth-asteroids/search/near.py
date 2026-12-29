from orb import *; import multiprocessing as mp; from astropy.time import Time
o=pd.read_pickle('final19.pkl').sort_values('H').reset_index(drop=True); t=pd.read_csv('near-earth-asteroids.csv')
def go(k):
    r=o.loc[k]; G=grid(r.t0-41,r.t0+41); tt=np.arange(r.t0-40,r.t0+40,.25); eS=G[0][1](tt); D=[];W=[]
    for y in r.Y[:50]: d=np.linalg.norm(prop(y,r.t0,tt,G)-eS,axis=1); D.append(d.min()*149.6); W.append(tt[d.argmin()])
    return k,np.quantile(D,[.05,.5,.95]),np.quantile(W,[.05,.95])
if __name__=='__main__':
    mp.set_start_method('fork')
    with mp.Pool(6) as p: R=p.map(go,range(len(o)),chunksize=1)
    t['closest_low']=[round(r[1][0],1) for r in R]; t['closest_high']=[round(r[1][2],1) for r in R]; t.to_csv('near-earth-asteroids.csv',index=False)
    for k,d,w in R: 
        if d[1]<12: print(t.label[k],'closest million km %.1f (%.1f to %.1f)'%(d[1],d[0],d[2]),Time(w,format='mjd').iso[0][:10],'to',Time(w,format='mjd').iso[1][:10])
