"""Both stars: size ratio of the sky and speed orbits, companion kinds, companion mass and planted orbits, for several parallax corrections."""
from lit import *
import lit
from multiprocessing import Pool
import warnings;warnings.filterwarnings('ignore')
ZM={'ben':.050,'tyc2':.050};HO={'ben':(1.71,.12),'tyc2':(1.19,.10)}
KIN=(('two equal normal stars','pair',0),('three equal normal stars','three',0),('one normal star','single',0),('normal star + .6 white dwarf','wdms',.6),('normal star + .8 white dwarf','wdms',.8),('normal star + 1.0 white dwarf','wdms',1.))
def get(k,z,pr,clip=3.):
    d,c,x=prep(k,pr);r=res(x,d,'dark',pr,full=True);bad=abs((d['v']-0)*0+r[1]*np.hypot(d['sv'],d['jv'])/np.hypot(d['sv'],.5))>clip*1.0
    for _ in range(3):          # speeds beyond 3 sigma of their own errors are dropped, then the extra noise is set again
        r=res(x,d,'dark',pr,full=True)[1]*np.hypot(d['sv'],d['jv'])/np.hypot(d['sv'],.5);m=abs(r)<clip
        for a in('tv','v','sv'):d[a]=d[a][m]
        clean(d,x,'dark',pr,9);c,x=fit(d,[x],'dark',pr)
    d['zp']=z;c,x=fit(d,[x],'dark',pr);d['plx']=res(x,d,'dark',pr,full=True)[2][4];return d,x
def ratio(d,x,pr):
    c0,x0=fit(d,[x],'dark',pr);B=np.arange(.6,1.361,.04);Z=[];y=x0
    for b in B:c,y=fit(d,[y],'free',pr,b=b);Z.append(c)
    Z=np.array(Z);j=int(np.clip(Z.argmin(),2,len(B)-3));s=slice(j-2,j+3);pc=np.polyfit(B[s]-B[j],Z[s],2);b=B[j]-pc[1]/2/pc[0];return b,pc[0]**-.5,c0-(pc[2]-pc[1]**2/4/pc[0]),x0,c0
def A(a):
    k,z,pr=a;d,x=get(k,z,pr);b,s,dc,x0,c0=ratio(d,x,pr);r=res(x0,d,'dark',pr,full=True);o='%s correction %.3f host %.2f speeds %d noise %.3f mas %.2f km/s: ratio %.3f +- %.3f, dark costs %.1f | dark: companion %.2f K %.2f P %.0f e %.2f'%(k,z,pr[0],len(d['v']),d['ja'],d['jv'],b,s,dc,x0[6],r[4],np.exp(x0[0])*365.25,x0[1])
    for lab,kd,W in KIN:c,y=alts(d,x0,kd,pr,W);o+='\n     %-30s against dark %+6.1f companion %.2f host %.2f ratio %.3f'%(lab,c-c0,y[6],y[7],res(y,d,kd,pr,W,full=True)[5])
    M=np.arange(.8,2.6,.05);C=[]
    for m in M:
        l,h=LO.copy(),HI.copy();l[6]=m-1e-4;h[6]=m+1e-4;C.append(2*least_squares(res,np.clip(np.r_[x0[:6],m,x0[7]],l+1e-6,h-1e-6),bounds=(l,h),x_scale=[.05,.05,.2,.2,.1,.05,.1,.1],args=(d,'dark',pr),max_nfev=60).cost)
    f=np.linspace(.8,2.55,1751);p=np.exp(-.5*(np.interp(f,M,C)-min(C)));p/=p.sum();q=np.cumsum(p);return o+'\n     dark companion %.2f (68%% %.2f-%.2f, 95%% %.2f-%.2f), above 1.38: %.0f%%'%(tuple(f[q.searchsorted(v)] for v in(.5,.16,.84,.025,.975))+(100*p[f>1.38].sum(),))
def plant(a):
    kind,seed,d,x,pr=a;r=res(x,d,kind,pr,full=True);g=np.random.default_rng(seed);sa,sv=np.hypot(d['s'],d['ja']),np.hypot(d['sv'],d['jv']);e=dict(d);e['y']=d['y']-r[0]*sa+g.normal(0,1,len(sa))*sa;e['v']=d['v']-r[1]*sv+g.normal(0,1,len(sv))*sv;b=ratio(e,x,pr);c=alts(e,b[3],'pair',pr)[0];return b[0],b[2],c-b[4]
if __name__=='__main__':
    with Pool(9) as p:
        for o in p.imap(A,[(k,z,q) for k,T_ in(('ben',.0677),('tyc2',.0638)) for q in((HO[k],lit.ME[k]) ) for z in(0.,ZM[k],T_)]):print(o,flush=True)
        for k in HO:
            pr=HO[k];d,x=get(k,ZM[k],pr);xp=alts(d,x,'pair',pr)[1];b=ratio(d,x,pr);obs=alts(d,b[3],'pair',pr)[0]-b[4]
            for kd,y in(('dark',x),('pair',xp)):D=np.array(p.map(plant,[(kd,s,d,y,pr) for s in range(60)],chunksize=2));print('planted',k,kd,'ratio %.3f scatter %.3f | two normal stars against dark: median %+.1f (16-84%% %+.1f to %+.1f); real data %+.1f'%(D[:,0].mean(),D[:,0].std(),*np.percentile(D[:,2],[50,16,84]),obs),flush=True)
