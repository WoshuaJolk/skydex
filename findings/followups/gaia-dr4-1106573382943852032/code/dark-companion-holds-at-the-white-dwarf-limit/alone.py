"""Sky alone and speeds alone: does each give the same orbit? Then the raw spectra with the orbit shape taken from many orbits that fit the sky."""
from joint import *
from scipy.stats import chi2 as C2
def skyfit(a):       # sky passes only (redrawn noise when seed is given): mass if dark, K expected
    s,x,d=a;e=dict(d);e['sv']=d['sv']*1e4
    if s is not None:r=res(x,d,'dark',PR,full=True);e['y']=d['y']-r[0]*d['s']+np.random.default_rng(s).normal(0,1,len(d['s']))*d['s']
    c,y=fitl(e,[x]);return np.r_[y,res(y,e,'dark',PR,full=True)[4],c]
def rvfit(a):        # speeds only: P, e, T, w, K, mean
    s,x,d,K0=a;v,sv=d['v'],np.hypot(d['sv'],d['jv'])
    from orbit import kepler
    def m(z):P=np.exp(z[0]);E=kepler(2*np.pi*((d['tv']-z[2])/P%1),z[1]);nu=2*np.arctan2(np.sqrt(1+z[1])*np.sin(E/2),np.sqrt(1-z[1])*np.cos(E/2));return z[4]*(np.cos(nu+z[3])+z[1]*np.cos(z[3]))+z[5]
    z0=np.r_[x[:4],K0,-.7]
    if s is not None:v=m(z0)+np.random.default_rng(s).normal(0,1,len(v))*sv
    r=min((least_squares(lambda z:(v-m(z))/sv,np.r_[x[0],e0,x[2:4],K0,-.7],bounds=([x[0]-.02,0,-99,-99,1,-99],[x[0]+.02,.95,99,99,200,99]),x_scale=[.0005,.03,.003,.1,1,1],loss='soft_l1' if s is None and d.get('soft') else 'linear') for e0 in(.55,.65,.7,.75)),key=lambda r:r.cost);return np.r_[r.x,2*r.cost]
if __name__=='__main__':
    d=getd();x=np.load('x.npy');d['jv']=2.38;pc=lambda v:'%.3f (68%% %.3f to %.3f)'%tuple(np.percentile(v,[50,16,84]))
    with Pool(9) as p:
        b=skyfit((None,x,d));B=np.array(p.map(skyfit,[(s,b[:8],d) for s in range(108)],chunksize=3));np.save('sky.npy',B);print('sky alone: companion %.3f K expected %.2f e %.3f tilt %.1f chi2 %.1f | redrawn: companion'%(b[6],b[8],b[1],np.degrees(np.arccos(b[5])),b[9]),pc(B[:,6]),'K',pc(B[:,8]),'e',pc(B[:,1]))
        for lab,cut in(('all',99),('without the 4 sigma visit',3.5)):
            r=res(x,d,'dark',PR,full=True)[1];k=abs(r)<cut;e=dict(d)
            for q in('tv','v','sv'):e[q]=d[q][k]
            z=rvfit((None,x,e,49.4));R=np.array(p.map(rvfit,[(s,np.r_[z[:4]],e,z[4]) for s in range(200)],chunksize=5));T=np.array(p.map(rvfit,[(s,x,e,49.4) for s in range(200)],chunksize=5))
            print('speeds alone, %s: K %.2f e %.3f chi2 %.1f of %d | redrawn from this orbit: K'%(lab,z[4],z[1],z[6],k.sum()),pc(R[:,4]),'e',pc(R[:,1]),'| if the joint orbit is true, speeds alone would give K',pc(T[:,4]),'as low as seen in %.0f%%'%(100*np.mean(T[:,4]<=z[4])))
