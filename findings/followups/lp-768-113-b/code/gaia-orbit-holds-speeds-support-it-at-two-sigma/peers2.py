# more peers: the record of another star may be moved in time as a whole to match the nights of LP 768-113, and its scatter is scaled to 8.74 m/s
from peers import *
def pick2(t):
    used=set(); out=[]
    for i,x in enumerate(t0):
        j=np.argmin(abs(t-x)+1e9*np.isin(np.arange(len(t)),list(used))) if len(used)<len(t) else None
        if j is not None and j not in used and abs(t[j]-x)<=(15 if i<23 else 200): used.add(j); out.append(j)
    return sorted(out)
def job2(n):
    if n not in O or O[n]['remarks'].strip() or n=='J01339-176': return []
    d=np.array(sorted(D[n])); 
    if len(d)<15: return []
    k=abs(d[:,1]-np.median(d[:,1]))<6*max(1.4826*np.median(abs(d[:,1]-np.median(d[:,1]))),1); d=d[k]; sc=d[:,1].std(ddof=1); intr=np.sqrt(max(sc**2-np.median(d[:,2])**2,0))
    if not 3<intr<20: return []
    c=[]
    for lag in np.arange(-1500,1501,15):
        p=pick2(d[:,0]+lag); a=d[p,0]+lag; m=(a<2457800).sum()
        if len(p)>=17 and m>=6: c.append((len(p),lag,p))
    c.sort(key=lambda x:-x[0]); keep=[]
    for x in c:
        if all(abs(x[1]-z[1])>=200 for z in keep): keep.append(x)
        if len(keep)==3: break
    r=[]
    for m,lag,p in keep:
        t,v,s=d[p,0]+lag,d[p,1],d[p,2]; v=(v-v.mean())*8.74/v.std(ddof=1); h=t<2457800; z=t<2458100
        for sg in(1,-1): a=test(t,sg*v,s); b=test(t,sg*v,s,red=.95); r.append((n,m,lag,sg,sc,np.median(d[:,3]),float(O[n]['p_rot'] or 'nan'),v[h].mean()-v[z&~h].mean(),a[0],a[1],b[0],b[1]))
    return r
if __name__=='__main__':
    with ProcessPoolExecutor(9) as ex: Z=[r for z in ex.map(job2,sorted(D)) for r in z]
    w=csv.writer(open('peers2.csv','w'),lineterminator='\n'); w.writerow('star,n,lag_days,sign,scatter,halpha,prot,season_change,odds,node,odds_corr,node_corr'.split(',')); w.writerows([[*z[:4],*[round(float(x),3) for x in z[4:]]] for z in Z])
    A=np.array([z[4:] for z in Z]); st=np.array([z[0] for z in Z]); me=test(t0,v0,s0); mc=test(t0,v0,s0,red=.95); print('LP 768-113: odds %.2f node %.2f; correlated %.2f %.2f'%(me[0],me[1],mc[0],mc[1]))
    for nm,k in(('all',A[:,0]>0),('H-alpha above 1.1 (active)',A[:,1]>1.1),('rotation under 40 d',A[:,2]<40),('unscaled scatter over 5 m/s',A[:,0]>5)):
        a=A[k]; n=len(a); u=len(set(st[k])); f=lambda c:'%d (%.1f%%)'%(c.sum(),100*c.mean()); print('%-28s stars %d, records %d | odds >= star %s | node >= star %s | both %s | correlated model: odds %s node %s | 95%% of odds %.1f'%(nm,u,n,f(a[:,4]>=me[0]),f(a[:,5]>=me[1]),f((a[:,4]>=me[0])&(a[:,5]>=me[1])),f(a[:,6]>=mc[0]),f(a[:,7]>=mc[1]),np.percentile(a[:,4],95)))
    # planted planet: other stars' records plus one of the Gaia orbits (right node)
    rng=np.random.default_rng(3); W=[]
