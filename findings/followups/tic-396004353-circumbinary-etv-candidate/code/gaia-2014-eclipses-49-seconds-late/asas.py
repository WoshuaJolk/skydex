"""ASAS-SN eclipse times by years: TESS shape, stretched in depth per filter, one shift per group of years. Clock stars AA Dor (too bright?) are done by the same code if their files exist."""
from etv import *
import pandas as pd,etv
from scipy.optimize import least_squares
def load_as(f):
    d=pd.read_csv(f,comment='#',low_memory=False);d=d[(d.aperture==d.aperture.min())&(d.flux_err>0)].dropna(subset=['flux']) if 'aperture' in d else d;return d
def go(f,s,P,T0,edges,smear=90.):
    d=load_as(f);t=d.bjd.values-2457000;y=d.flux.values.astype(float);e=d.flux_err.values.astype(float);c=d.camera.astype(str).values;fl=d.band.astype(str).values
    for k in np.unique(c+fl):
        q=(c+fl)==k;m=np.median(y[q]);sc=1.48*np.median(abs(np.diff(y[q])))/m;y[q]/=m;e[q]/=m
    k=(y>.3)&(y<1.6)&(e<.08);t,y,e,c,fl=t[k],y[k],e[k],(c+fl)[k],fl[k];p=((t-T0)/P+.25)%1-.25;G=np.digitize(t,edges);n=len(edges)+1;F=np.unique(fl);C=np.unique(c);ci=np.searchsorted(C,c);fi=np.searchsorted(F,fl)
    print(f,len(t),'points; filters',{x:(int((fl==x).sum()),round(t[fl==x].min()),round(t[fl==x].max())) for x in F})
    def mod(q):u=p-q[G]/P/86400;z=(s(u-smear/2/P/86400)+s(u)+s(u+smear/2/P/86400))/3;cc=np.cos(2*np.pi*u);a=q[n+3*fi];return q[n+3*len(F)+ci]*np.clip(z,.01,9)**a*(1+q[n+3*fi+1]*cc+q[n+3*fi+2]*np.cos(4*np.pi*u))
    E=np.hypot(e,.01)
    for _ in range(3):
        x0=np.r_[np.zeros(n),np.tile([1,0,0.],len(F)),np.ones(len(C))];r=least_squares(lambda q:(y-mod(q))/E,x0,x_scale=np.r_[np.full(n,10.),np.tile([.1,.01,.01],len(F)),np.full(len(C),.01)],loss='soft_l1');z=y-mod(r.x)
        for j in range(len(C)):q=ci==j;E[q]=np.maximum(np.hypot(e[q],0),1.48*np.median(abs(z[q])))
    V=np.linalg.pinv(r.jac.T@r.jac);print('  depth power',np.round(r.x[n:n+3*len(F)],3))
    return [(t[G==j].mean(),r.x[j],np.sqrt(V[j,j])*max(1,np.sqrt(2*r.cost/len(t))),((G==j)&(abs(p)<.05)).sum()) for j in range(n) if (G==j).any()]
if __name__=='__main__':
    L,s,o=run()
    for a,b,e,n in go('v3.csv',s,P,T0,[-300,0,365,730,1095,1460,1825,2190,2555,2920,3285,3650,4015]):print('  day %.0f (%.1f) shift %.1f +- %.1f s, points in the eclipse %d'%(a,2014.94+a/365.25,b,e,n))
