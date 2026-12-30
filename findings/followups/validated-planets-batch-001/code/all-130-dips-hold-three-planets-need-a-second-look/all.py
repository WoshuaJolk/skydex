# all 130 validated planets in QLP light curves: strength, without the deepest transit, odd against even, every wrong period
import csv,sys,warnings,numpy as np; warnings.filterwarnings('ignore')
from lc import *; from load import cat
from concurrent.futures import ProcessPoolExecutor
A=cat(); X=[(r['TIC ID'],float(r['Epoch (BJD)']),float(r['Period (days)']),float(r['Duration (hours)'] or 4)) for r in csv.DictReader(open('toi.csv')) if r['Epoch (BJD)'] and r['Period (days)']]
def clean(c):
    P,t0,dur=float(c['period_days']),float(c['transit_bjd_tdb']),float(c['duration_hours'])/24; t,y,e,s=star(c['tic'],dur); k=~((t>2458346)&(t<2458350))
    for a,p,h in [(float(b['transit_bjd_tdb']),float(b['period_days']),float(b['duration_hours'])) for b in A if b['tic']==c['tic'] and b['object_name']!=c['object_name']]+[(a,p,h) for i,a,p,h in X if i==c['tic'] and abs(p/P-1)>.01]:
        if p>0: k&=abs((t-a+p/2)%p-p/2)>h/48+.03
    return P,t0,dur,t[k],y[k],e[k],s[k]
def events(t,y,w,P,t0,dur):
    n=np.round((t-t0)/P); m=abs(t-t0-n*P)<dur*.45; u,i=np.unique(n[m],return_inverse=True); W=np.bincount(i,w[m]); D=-np.bincount(i,(y*w)[m])/W; g=np.bincount(i)>=max(2,.4*dur*48); return u[g],D[g],W[g]
def job(c):
    P,t0,dur,t,y,e,s=clean(c); w=1/e**2; u,D,W=events(t,y,w,P,t0,dur)
    if len(u)<1: return None
    _,Q,Er=scan(t,y,w,P,dur); r=Q/Er; sc=max(1.4826*np.nanmedian(abs(r-np.nanmedian(r))),1); d=(D*W).sum()/W.sum(); er=W.sum()**-.5*sc
    j=np.argmax(D*W**.5); k=np.arange(len(u))!=j; d2=(D*W)[k].sum()/W[k].sum() if k.any() else np.nan; er2=W[k].sum()**-.5*sc if k.any() else np.nan
    f=lambda g:((D*W)[g].sum()/W[g].sum(),W[g].sum()**-.5*sc) if g.any() else (np.nan,np.nan); o,v=f(u%2==1),f(u%2==0); chi=((D-d)**2*W).sum()/sc**2
    rng=np.random.default_rng(4); G=[]
    for p in P*np.exp(rng.uniform(-.2,.2,1000)):
        if abs(p/P-1)>.01: _,q,E=scan(t,y,w,p,dur); G.append(np.nanmax(q/E)/sc)
    zb=np.nanmax(r)/sc; return [c['object_name'],c['batch'],P,float(c['depth_ppm']),float(c['fpp']),len(u),d,er,d/er,d2/er2,(o[0]-v[0])/np.hypot(o[1],v[1]),o[0],v[0],chi,max(G),np.mean(np.array(G)>=zb),dur*24,len(set(s.tolist()))]
if __name__=='__main__':
    with ProcessPoolExecutor(9) as ex: R=list(ex.map(job,A))
    H='planet,batch,period,entry_depth,entry_fpp,transits,depth,err,sigma,sigma_without_deepest,odd_even_sigma,odd,even,chi2,wrong_max,wrong_share,dur_h,sectors'.split(','); w=csv.writer(open('all.csv','w'),lineterminator='\n'); w.writerow(H); w.writerows([[x if isinstance(x,(str,int)) else round(float(x),5) for x in r] for r in R if r]); print('no data',[A[i]['object_name'] for i,r in enumerate(R) if not r])
    R=[r for r in R if r]; z=np.array([r[8] for r in R]); q=np.array([r[9] for r in R]); print(len(R),'above 5 sigma',(z>5).sum(),'3-5',((z>3)&(z<=5)).sum(),'below 3',(z<=3).sum(),'median depth ratio %.2f'%np.median([r[6]/r[3] for r in R]))
    print('weak or odd:'); [print('%-18s P %.4f entry %.0f here %.0f+-%.0f z %.1f, w/o deepest %.1f, n %d, odd-even %.1f (%.0f/%.0f), chi2 %.0f, wrong max %.1f share %.3f sectors %d'%(r[0],r[2],r[3],r[6],r[7],r[8],r[9],r[5],r[10],r[11],r[12],r[13],r[14],r[15],r[17])) for r in sorted(R,key=lambda r:r[8]) if r[8]<5 or r[9]<3 or abs(r[10])>3 or r[13]>3*r[5]+10]
