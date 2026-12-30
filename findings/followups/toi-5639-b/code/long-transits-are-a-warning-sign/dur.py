# TOI-5639.01: transit duration from three reductions, box and trapezoid, errors from resampling whole transits; planted transits as a check
import json,os,requests,numpy as np,warnings,sys; warnings.filterwarnings('ignore')
from astropy.io import fits; from concurrent.futures import ThreadPoolExecutor
P,T0=3.3957181,2459658.16387; D=json.load(open('obs.json'))['TOI-5639.01']; ALT={'KSPSAP_FLUX_SML':'DET_FLUX_SML','KSPSAP_FLUX_LAG':'DET_FLUX_LAG'}
def pick(kind):
    o={}
    for x in D:
        u=x['dataURL'] or ''; s=x['sequence_number']
        if kind=='qlp' and x['provenance_name']=='QLP': o[s]=u
        if kind=='spoc' and x['provenance_name']=='TESS-SPOC' and u.endswith('lc.fits'): o.setdefault(s,u)
        if kind=='spoc' and x['provenance_name']=='SPOC' and x['t_exptime']==120 and u.endswith('lc.fits'): o[s]=u
    return o
def get(u):
    f=('lc/' if 'qlp' in u else 'sp/')+u.split('/')[-1]
    if not os.path.exists(f): r=requests.get('https://mast.stsci.edu/api/v0.1/Download/file',params={'uri':u},timeout=60); r.raise_for_status(); open(f,'wb').write(r.content)
    return f
def load(kind,col):
    O=[]
    for s,u in sorted(pick(kind).items()):
        d=fits.open(get(u))[1].data; t=d['TIME'].astype(float)+2457000; y=d[col if col in d.names else ALT[col]].astype(float); q=d['QUALITY']; g=((q&~(1<<12|1<<14))==0 if kind=='qlp' else q==0)&np.isfinite(t)&np.isfinite(y)&(y>0); t,y=t[g],y[g]
        if np.median(np.diff(t))<.005: b=np.floor(t*240).astype(int); u_,i=np.unique(b,return_inverse=True); n=np.bincount(i); t,y=np.bincount(i,t)/n,np.bincount(i,y)/n   # 6-minute bins
        O.append((s,t,y))
    return O
def cut(O,t0=T0,mask=False):
    E=[]
    for s,t,y in O:
        x=(t-t0+P/2)%P-P/2; dt=np.median(np.diff(t))
        if mask: k=abs((t-T0+P/2)%P-P/2)>.12; t,y,x=t[k],y[k],x[k]
        for j in np.unique(np.round((t-t0)/P)):
            m=abs(t-t0-j*P)<.42
            if m.sum()<.75*.84/dt: continue
            o=m&(abs(x)>.09); p=np.polyfit(x[o],y[o],2); r=y[m]/np.polyval(p,x[m])-1; z=abs(x[m])>.09; e=1.4826*np.median(abs(r[z]-np.median(r[z]))); k=abs(r)<5*e
            E.append((x[m][k]*24,r[k]*1e6,np.full(k.sum(),e*1e6),dt*24,s))
    return E
DD=np.arange(1.2,6.01,.1); TC=np.arange(-.8,.81,.1); RA=(.02,.1,.2,.35,.5) # full duration, centre, share of the duration in each ramp
def suff(E):
    S=np.zeros((len(E),len(DD),len(TC),len(RA),5))
    for i,(t,y,e,dt,s) in enumerate(E):
        w=1/e**2; sub=np.linspace(-.5,.5,5)*dt
        for b,tc in enumerate(TC):
            a=abs(t[:,None]+sub-tc)
            for d,F in enumerate(DD):
                for r,ra in enumerate(RA): m=np.clip((F/2-a)/(ra*F),0,1).mean(1); S[i,d,b,r]=(w.sum(),(w*m).sum(),(w*m*m).sum(),(w*y).sum(),(w*m*y).sum())
    return S
def best(Q):
    W,A,B,Y,C=np.moveaxis(Q,-1,0); n=C-A*Y/W; g=np.where(n<0,n**2/(B-A*A/W),0); i=np.unravel_index(g.argmax(),g.shape); return DD[i[0]],TC[i[1]],RA[i[2]],-(n/(B-A*A/W))[i],g
J=(('QLP SAP','qlp','SAP_FLUX'),('QLP small aperture','qlp','KSPSAP_FLUX_SML'),('QLP large aperture','qlp','KSPSAP_FLUX_LAG'),('SPOC PDCSAP','spoc','PDCSAP_FLUX'),('SPOC SAP','spoc','SAP_FLUX'))
def one(j):
    nm,k,c=j; rng=np.random.default_rng(2); E=cut(load(k,c)); S=suff(E); b=best(S.sum(0)); g=b[4]; pr=g.max((1,2)); ok2=DD[pr>g.max()-4]; B=np.array([best(S[rng.integers(0,len(E),len(E))].sum(0))[0] for _ in range(300)])
    return '%-19s transits %d | full duration %.1f h (2 sigma %.1f-%.1f), depth %.0f, ramp %.2f, gain %.0f | resampled 2.5/16/50/84/97.5%%: %s, below 2.5 h: %.3f'%(nm,len(E),b[0],ok2.min(),ok2.max(),b[3],b[2],g.max(),np.round(np.percentile(B,[2.5,16,50,84,97.5]),1),(B<2.5).mean())
def plant(i):
    # true transits masked, a central transit of 2.38 h (longest for a circular orbit) and 1307 ppm put elsewhere in the same data
    rng=np.random.default_rng(100+i); t0=T0+P*rng.uniform(.12,.88); N=[]
    for s_,t,y in load('spoc','PDCSAP_FLUX'):
        k=abs((t-T0+P/2)%P-P/2)>.12; t,y=t[k],y[k].copy(); dt=np.median(np.diff(t))*24; x=abs((t-t0+P/2)%P-P/2)*24; m=np.clip((1.19-x[:,None]-np.linspace(-.5,.5,5)*dt)/(.05*2.38),0,1).mean(1); N.append((s_,t,y*(1-1307e-6*m)))
    return best(suff(cut(N,t0)).sum(0))[0]
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    U=[*pick('qlp').values(),*pick('spoc').values()]
    with ThreadPoolExecutor(8) as p: list(p.map(get,U))
    with ProcessPoolExecutor(9) as ex:
        a=ex.map(one,J); G=np.array(list(ex.map(plant,range(60)))); print('\n'.join(a)); print('planted 2.38 h transits: found median %.1f h, 16-84%% %.1f-%.1f, longest %.1f; 3.2 h or longer: %d of %d'%(np.median(G),*np.percentile(G,[16,84]),G.max(),(G>=3.2).sum(),len(G)))
