# transit durations measured in unbinned 120 s to 600 s data (SPOC, else TESS-SPOC, else QLP), box with short ramps, everything else free
import json,requests,os,re,glob,csv,warnings,numpy as np; warnings.filterwarnings('ignore')
from astropy.io import fits; from scipy.ndimage import median_filter; from concurrent.futures import ThreadPoolExecutor
from load import cat
A=cat(); C={c['object_name']:c for c in A}; by={C[n]['tic']:d for n,d in json.load(open('obsall.json')).items()}
N=['TOI-4172.01','TOI-7047.01','TOI-6459.01','TIC 262592239.01','TOI-6966.01','TIC 230065842.01','TIC 355828331.01','TOI-7378.01','TOI-2278.01']
LG={'TOI-4172.01':(.79,4.56),'TOI-7047.01':(.81,4.58)}
def files(n):
    d=by[C[n]['tic']]; best={}
    for x in d:
        k={'SPOC':0 if x['t_exptime']==120 else 9,'TESS-SPOC':1,'QLP':2}.get(x['provenance_name'],9)
        if k<9 and x['t_exptime']<=600 and 0<x['sequence_number']<1000 and (x['dataURL'] or '').endswith(('lc.fits','llc.fits')): 
            if k<best.get(x['sequence_number'],(9,))[0]: best[x['sequence_number']]=(k,x['dataURL'])
    return best
def get(u):
    f=('lc/' if 'qlp' in u else 'sp/')+u.split('/')[-1]
    if not os.path.exists(f): r=requests.get('https://mast.stsci.edu/api/v0.1/Download/file',params={'uri':u},timeout=60); r.raise_for_status(); open(f,'wb').write(r.content)
    return f
def data(n):
    c=C[n]; P,t0,du=float(c['period_days']),float(c['transit_bjd_tdb']),float(c['duration_hours'])/24; T,F,E=[],[],[]
    for sec,(k,u) in sorted(files(n).items()):
        d=fits.open(get(u))[1].data; col='SAP_FLUX' if k==2 else 'PDCSAP_FLUX'; t=d['TIME'].astype(float)+2457000; y=d[col].astype(float); q=d['QUALITY']; g=((q&~(1<<12|1<<14))==0 if k==2 else q==0)&np.isfinite(t)&np.isfinite(y)&(y>0); t,y=t[g],y[g]
        x=(t-t0+P/2)%P-P/2; seg=np.r_[0,np.cumsum(np.diff(t)>.4)]
        for j in np.unique(np.round((t-t0)/P)):
            m=abs(t-t0-j*P)<3*du
            if m.sum()<20 or len(set(seg[m]))>1: continue
            o=m&(abs(x)>.8*du)
            if (o&(x<0)).sum()<5 or (o&(x>0)).sum()<5: continue
            p=np.polyfit(x[o],y[o],1); r=y[m]/np.polyval(p,x[m])-1; e=1.4826*np.median(abs(r[abs(x[m])>.8*du]-np.median(r[abs(x[m])>.8*du])))
            if abs(np.median(r))>4*e: continue
            k_=abs(r)<5*e; T+=list(x[m][k_]*24); F+=list(r[k_]*1e6); E+=list(np.full(k_.sum(),e*1e6))
    return map(np.array,(T,F,E))
def fit(n):
    t,y,e=data(n); w=1/e**2; d0=float(C[n]['duration_hours']); L=[]
    for D in np.arange(.3*d0,2.0*d0,.05*d0):
        for tc in np.arange(-.4*d0,.41*d0,.05*d0):
            for ra in(.05,.2,.4): # share of the duration in each ramp
                s=np.clip((D/2-abs(t-tc))/(ra*D),0,1); X=np.c_[np.ones(len(t)),-s]; G=(X*w[:,None]).T@X
                if abs(np.linalg.det(G))<1e-20: continue
                b=np.linalg.solve(G,(X*w[:,None]).T@y); L.append((((y-X@b)**2*w).sum(),D,tc,ra,b[1]))
    L=np.array(L); f=len(t)/L[:,0].min(); c=(L[:,0]-L[:,0].min())*min(f,1); b=L[c.argmin()]; ok=L[(c<1)]; o2=L[c<4]; return n,len(t),d0,b[1],ok[:,1].min(),ok[:,1].max(),o2[:,1].min(),o2[:,1].max(),b[4],b[3]
if __name__=='__main__':
    U=[v[1] for n in N for v in files(n).values()]
    with ThreadPoolExecutor(12) as p: list(p.map(get,U))
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(8) as ex:
        for r in ex.map(fit,N): c=C[r[0]]; R=float(c['radius_earth'])/109.1/(float(c['depth_ppm'])*1e-6)**.5; print('%-18s points %6d | entry %.2f h, here %.2f h (1 sigma %.2f-%.2f, 2 sigma %.2f-%.2f), depth %.0f, ramp %.2f'%r)
