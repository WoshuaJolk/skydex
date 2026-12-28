"""Place of the lost light with the official TESS star shapes and image movements removed. Errors: made-up dips placed on each candidate star at quiet times, same steps"""
import numpy as np,json
from scipy.optimize import least_squares
from scipy.ndimage import map_coordinates
from multiprocessing import Pool
from astropy.io import fits
from cen import G,RA,DE,cd,E
F={39:('2-1-0001-0045','2-1-0001-0557'),65:('2-2-0513-0045','2-2-0513-0557'),101:('3-2-1025-0557','3-2-1536-0557'),102:('2-1-1025-0045','2-1-1536-0045')};H=json.load(open('hdr.json'))
dxs=(G[:,1].astype(float)-RA)*cd*3600;dys=(G[:,2].astype(float)-DE)*3600;g=G[:,5].astype(float);c=np.array([np.nan if v=='null' else float(v) for v in G[:,6]]);c=np.where(np.isfinite(c),c,1.2);T=g-.00522555*c**3+.0891337*c**2-.633923*c+.0324473;k0=np.where(T<18)[0];tg=int(np.argmin(np.hypot(dxs,dys)))
yy,xx=np.mgrid[:13,:13].astype(float)
def run(a):
    s,jit=a;tc,du=E[s];z=np.load(f'tc/{s}.npz');t=z['t']-56999.5;x=z['x'].astype(float);px,py=float(z['px']),float(z['py']);med=np.median(x,0);h_=H[str(s)]
    A=np.array([[h_['PC1_1'],h_['PC1_2']],[h_['PC2_1'],h_['PC2_2']]])*3600;M=np.linalg.inv(A);P=np.mean([fits.getdata('prf/'+f+'.fits').astype(float) for f in F[s]],0);P=P/P.sum()*81;C0=(P.shape[0]-1)/2
    sh=lambda X,Y,f=1:map_coordinates(P,[(yy-Y)*9*f+C0,(xx-X)*9*f+C0],order=1,cval=0.)
    fl=10**(-.4*(T-10))*15000;ex=(M@np.c_[dxs,dys].T).T
    def fitmed(f):
        def res(q,full=False):
            S=sum(fl[i]*sh(px+q[0]+ex[i,0],py+q[1]+ex[i,1],f) for i in k0 if i!=tg);B=sh(px+q[0]+ex[tg,0]+q[2],py+q[1]+ex[tg,1]+q[3],f)*fl[tg];D=np.c_[S.ravel(),B.ravel(),np.ones(169),xx.ravel()-6,yy.ravel()-6];w=1/(20+.03*med.ravel());c=np.linalg.lstsq(D*w[:,None],med.ravel()*w,rcond=None)[0]
            return c if full else (D@c-med.ravel())*w
        r=least_squares(res,[0,0,0,0],diff_step=.02);return r,res(r.x,True)
    r,cc=fitmed(1);rf,_=fitmed(-1);x0,y0=px+r.x[0],py+r.x[1];own=A@r.x[2:4]   # own: where the target itself comes out against the other stars
    if jit:
        gy,gx=np.gradient(med);far=(np.hypot(xx-x0,yy-y0)>3.2);D=np.c_[gx[far],gy[far],np.ones(far.sum()),xx[far]-6,yy[far]-6,med[far]];q=np.linalg.lstsq(D,(x-med)[:,far].T,rcond=None)[0];x=x-(q[0][:,None,None]*gx+q[1][:,None,None]*gy)
    def diff(im,t0):
        h=(t-t0)*24;w=abs(h)<20;o=w&(abs(h)>du/2+.5);i=abs(h)<du/2-1
        if i.sum()<9 or (o&(h<0)).sum()<15 or (o&(h>0)).sum()<15:return None
        X=np.vander(h/20,3);cc=np.linalg.lstsq(X[o],im[o].reshape(o.sum(),-1),rcond=None)[0];return (X[i]@cc-im[i].reshape(i.sum(),-1)).mean(0).reshape(13,13)
    n=(abs(xx-x0)<3.6)&(abs(yy-y0)<3.6)
    def fit(d):
        def rs(v,full=False):
            D=np.c_[sh(x0+v[0],y0+v[1])[n],np.ones(n.sum())];c=np.linalg.lstsq(D,d[n],rcond=None)[0];return c[0] if full else D@c-d[n]
        r=min((least_squares(rs,[i,j],diff_step=.05,x_scale=.3) for i in(-.35,.35) for j in(-.35,.35)),key=lambda r:r.cost);return A@r.x,rs(r.x,True)
    d=diff(x,tc);v,am=fit(d);cand=[i for i in range(len(G)) if np.hypot(dxs[i],dys[i])<12 and g[i]<18.5];Q=[]
    for t0 in np.arange(t[0],t[-1],.4):
        if abs(t0-tc)<.9:continue
        e=diff(x,t0)
        if e is not None and np.std(e[n])<3*np.std(d[n]):Q.append(e)
    out={i:[(fit(e+am*sh(x0+ex[i,0],y0+ex[i,1]))[0]).tolist() for e in Q] for i in cand}
    return s,jit,v.tolist(),float(am),dict(cost=round(2*r.cost),mirrored=round(2*rf.cost),scale_neighbours=round(cc[0],2),scale_star=round(cc[1],2),own=own.round(2).tolist(),shift=r.x[:2].round(3).tolist()),out
if __name__=='__main__':
    with Pool(8) as p:R=p.map(run,[(s,j) for j in(0,1) for s in E],chunksize=1)
    for j in(0,1):
        print('=== image movements removed' if j else '=== plain');W=[r for r in R if r[1]==j]
        for s,_,v,am,i,o in W:print(s,'lost light at east %.1f north %.1f arcsec, %.1f e/s'%(*v,am),i,'error %.1f %.1f from %d tests'%(*[1.48*np.median(abs(np.array(o[tg])[:,k]-np.median(np.array(o[tg])[:,k]))) for k in(0,1)],len(o[tg])))
        rng=np.random.default_rng(1)
        for k in W[0][5]:
            # share of made-up sets (one test per sector) farther from this star than the real set
            C=[np.cov((lambda e:e[np.hypot(*(e-np.median(e,0)).T)<4*np.median(np.hypot(*(e-np.median(e,0)).T))])(np.array(r[5][k])).T) for r in W];I=[np.linalg.inv(c) for c in C];S=np.linalg.inv(sum(I));mean=lambda V:S@sum(i@v for i,v in zip(I,V));m=mean([np.array(r[2]) for r in W]);base=mean([np.median(r[5][k],0) for r in W])
            sim=np.array([mean([np.array(r[5][k][rng.integers(len(r[5][k]))]) for r in W]) for _ in range(4000)]);q=lambda d:d@np.linalg.inv(np.cov(sim.T))@d;D=np.array([q(u-sim.mean(0)) for u in sim]);print('  if star G %.1f (%.1f, %.1f) dims: average should be %.1f %.1f, is %.1f %.1f, error %.1f %.1f; made-up sets this far off or more: %.4f; chi2 %.1f'%(g[k],dxs[k],dys[k],*base,*m,*sim.std(0),(D>=q(m-sim.mean(0))).mean(),q(m-sim.mean(0))))
    json.dump(R,open('pos2.json','w'))
