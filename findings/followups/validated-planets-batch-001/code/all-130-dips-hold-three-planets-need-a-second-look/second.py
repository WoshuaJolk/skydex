# the 17 least certain periods in the light curves of the SPOC and TESS-SPOC pipelines
from alias2 import *
from scipy.ndimage import median_filter
def spoc(c,dur):
    T,F,E,S=[],[],[],[]
    for f in sorted(glob.glob('sp/*%016d*'%int(c['tic']))):
        d=fits.open(f)[1].data; t=d['TIME'].astype(float)+2457000; y=d['PDCSAP_FLUX'].astype(float); k=(d['QUALITY']==0)&np.isfinite(t)&np.isfinite(y)&(y>0); t,y=t[k],y[k]
        if len(t)<200: continue
        b=np.floor(t*48).astype(int); u,i=np.unique(b,return_inverse=True); n=np.bincount(i); tb=np.bincount(i,t)/n; yb=np.bincount(i,y)/n; g=n>=max(1,.5*np.median(n)); tb,yb=tb[g],yb[g]; seg=np.r_[0,np.cumsum(np.diff(tb)>.4)]; sec=int(__import__('re').search(r's0*(\d+)',f.split('/')[-1])[1])
        for q in range(seg.max()+1):
            m=seg==q
            if m.sum()<40: continue
            a,z=tb[m],yb[m]; r=z/median_filter(z,int(max(1.,4*dur)*48)|1,mode='nearest')-1; e=1.4826*np.median(abs(r-np.median(r))); ok=(r<4.5*e)&(r>-.03); ok[:6]=False; ok[-6:]=False; T+=list(a[ok]); F+=list(r[ok]*1e6); E+=list(np.full(ok.sum(),e*1e6)); S+=[sec]*ok.sum()
    t,y,e,s=[np.array(v) for v in(T,F,E,S)]; o=np.argsort(t); t,y,e,s=t[o],y[o],e[o],s[o]; k=~((t>2458346)&(t<2458350)); P=float(c['period_days'])
    for a,p,h in [(float(b['transit_bjd_tdb']),float(b['period_days']),float(b['duration_hours'])) for b in A if b['tic']==c['tic'] and b['object_name']!=c['object_name']]+[(a,p,h) for i,a,p,h in X if i==c['tic'] and abs(p/P-1)>.01]:
        if p>0: k&=abs((t-a+p/2)%p-p/2)>h/48+.03
    return t[k],y[k],e[k],s[k]
def job(n): c=[c for c in A if c['object_name']==n][0]; return alias(c,spoc),len(set(spoc(c,.1)[3].tolist()))
if __name__=='__main__':
    N=open('n3.txt').read().split('\n'); q={r['planet']:r for r in csv.DictReader(open('alias2.csv'))}
    with ProcessPoolExecutor(8) as ex:
        for r,ns in ex.map(job,N): print('%-18s SPOC z %.1f, sectors %d, runs %s | alias %.5f gain %.1f || QLP gain %.1f'%(r[0],r[3],ns,r[7],r[5],r[6],float(q[r[0]]['dchi2'])))
