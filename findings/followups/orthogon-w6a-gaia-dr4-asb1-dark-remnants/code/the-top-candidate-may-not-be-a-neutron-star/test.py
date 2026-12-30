"""Controls for lit.py: parallax correction, host mass, dropped visits. (Planted orbits: plant.py)"""
from lit import *
from multiprocessing import Pool
def cmp(d,x,pr,Ws=(.8,1.)):
    c0,x0=fit(d,[x],'dark',pr);B=np.arange(.7,1.21,.02);Z=[];y=x0
    for b in B:c,y=fit(d,[y],'free',pr,b=b);Z.append(c)
    Z=np.array(Z);j=Z.argmin();pc=np.polyfit(B[max(j-3,0):j+4],Z[max(j-3,0):j+4],2);b=-pc[1]/2/pc[0];s=pc[0]**-.5
    w=min(alts(d,x0,'wdms',pr,W)[0] for W in Ws);p=alts(d,x0,'pair',pr)[0];return b,s,c0-(pc[2]-pc[1]**2/4/pc[0]),w-c0,p-c0,x0[6]
def drop(a):
    k,i=a;d,c,x=prep(k);e=dict(d);m=np.arange(len(d['v']))!=i;e.update({q:d[q][m] for q in('tv','v','sv')});return cmp(e,x,MH[k])
def zp(a):
    k,z,pr=a;d,c,x=prep(k,pr);d['zp']=z*d['zp'];return (k,z,pr)+cmp(d,x,pr)
def plant(a):
    k,kind,seed=a;d,c,x=prep(k);pr=MH[k];W=.8
    if kind!='dark':c,x=alts(d,x,kind,pr,W)
    r=res(x,d,kind,pr,W,full=True);g=np.random.default_rng(seed);e=dict(d);e['y']=d['y']-r[0]*np.hypot(d['s'],d['ja'])+g.normal(0,1,len(d['y']))*np.hypot(d['s'],d['ja']);e['v']=d['v']-r[1]*np.hypot(d['sv'],d['jv'])+g.normal(0,1,len(d['v']))*np.hypot(d['sv'],d['jv']);return cmp(e,x,pr)
if __name__=='__main__':
    with Pool(8) as p:
        print('star, share of Gaia parallax correction, host prior: ratio +- | dark costs | star+white dwarf against dark | two normal stars against dark | dark companion mass')
        for r in p.map(zp,[(k,z,q[k]) for k in ID for z in(0,.5,1.,1.5) for q in(MH,ME)]):print(r[0],r[1],r[2],'%.3f +- %.3f | %.1f | %+.1f | %+.1f | %.2f'%r[3:],flush=True)
        for k in sys.argv[1:] or ID:
            n=len(prep(k)[0]['v']);D=np.array(p.map(drop,[(k,i) for i in range(n)]));L=len(D);print('drop one speed',k,'leave-out error of the ratio %.3f | ratio %.3f..%.3f dark costs %.1f..%.1f star+white dwarf %+.1f..%+.1f'%(np.sqrt((L-1)/L*np.sum((D[:,0]-D[:,0].mean())**2)),D[:,0].min(),D[:,0].max(),D[:,2].min(),D[:,2].max(),D[:,3].min(),D[:,3].max()),flush=True)
