# error of the duration from resampling whole transits (box, 2-minute bins)
from dur2 import *; import dur2
def ev(n):
    c=C[n]; P,t0,du=float(c['period_days']),float(c['transit_bjd_tdb']),float(c['duration_hours'])/24; O=[]
    for sec,(k,u) in sorted(files(n).items()):
        d=fits.open(get(u))[1].data; t=d['TIME'].astype(float)+2457000; y=d['SAP_FLUX' if k==2 else 'PDCSAP_FLUX'].astype(float); q=d['QUALITY']; g=((q&~(1<<12|1<<14))==0 if k==2 else q==0)&np.isfinite(t)&np.isfinite(y)&(y>0); t,y=t[g],y[g]; x=(t-t0+P/2)%P-P/2; seg=np.r_[0,np.cumsum(np.diff(t)>.4)]
        for j in np.unique(np.round((t-t0)/P)):
            m=abs(t-t0-j*P)<3*du
            if m.sum()<20 or len(set(seg[m]))>1: continue
            o=m&(abs(x)>.8*du)
            if (o&(x<0)).sum()<5 or (o&(x>0)).sum()<5: continue
            r=y[m]/np.polyval(np.polyfit(x[o],y[o],1),x[m])-1; z=abs(x[m])>.8*du; e=1.4826*np.median(abs(r[z]-np.median(r[z])))
            if abs(np.median(r))>4*e: continue
            k_=abs(r)<5*e; O.append((x[m][k_]*24,r[k_]*1e6,np.full(k_.sum(),e*1e6)))
    return O
def run(n):
    O=ev(n); d0=float(C[n]['duration_hours']); DD=np.arange(.4*d0,1.7*d0,.04*d0); TC=np.arange(-.24*d0,.25*d0,.06*d0); S=np.zeros((len(O),len(DD),len(TC),5))
    for i,(t,y,e) in enumerate(O):
        w=1/e**2
        for a,D in enumerate(DD):
            for b,tc in enumerate(TC): m=abs(t-tc)<D/2; S[i,a,b]=(w.sum(),w[m].sum(),(w*y).sum(),(w*y)[m].sum(),0)
    def best(Q): W,A_,Y,B,_=np.moveaxis(Q,-1,0); g=(B-A_*Y/W)**2/(A_-A_**2/W); return DD[np.unravel_index(np.nanargmax(np.where(B/A_<Y/W,g,np.nan)),g.shape)[0]]
    rng=np.random.default_rng(1); return n,len(O),best(S.sum(0)),np.percentile([best(S[rng.integers(0,len(O),len(O))].sum(0)) for _ in range(500)],[2.5,16,50,84,97.5])
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    LM={'TOI-4172.01':2.54,'TOI-7047.01':2.74,'TOI-6459.01':3.81,'TIC 262592239.01':3.49}
    with ProcessPoolExecutor(8) as ex:
        for n,k,b,p in ex.map(run,N): print('%-18s transits %3d duration %.2f h, resampled 2.5/16/50/84/97.5%%: %s'%(n,k,b,np.round(p,2).tolist()),'| longest possible %.2f h, share below it %s'%(LM[n],'%.3f'%0) if False else ('| longest possible %.2f h'%LM[n] if n in LM else ''))
