"""Why a wide pair defeats the simple fit: the third analysis separated WR 86 and WR 146 into two spectra at two places (npz files, not attached).
This builds noise-free visits from those two spectra at the real scan angles, shrinks the separation, and runs the fourth analysis on them.
Result: WR 86 at its real 241 mas gives 158 +- 7 deg where 299 was put in; at half that separation 291, at a quarter 297. WR 146 (151 mas, line star at 194) gives 178, then 185 and 190."""
import sys; from measure import *
for i,n in((5978698590355238912,'WR 86'),(2067867362498337152,'WR 146')):
    z=np.load(f'geo2_{i}.npz'); p=z['p']; th=np.radians(z['th']); x=z['x']; A,B=z['A'],z['B']; print(n,'A->B pa %.0f sep %.0f'%(np.degrees(np.arctan2(p[2]-p[0],p[3]-p[1]))%360,58.93*np.hypot(p[2]-p[0],p[3]-p[1])),'light share of B %.2f'%(B.sum()/(A.sum()+B.sum())))
    for scale in(1,.5,.25,.1):   # shrink the separation: does the simple fit become right?
        V=[]
        for X,t,g in zip(z['X'],th,z['G']):
            sa=(p[0]*np.sin(t)+p[1]*np.cos(t))*scale; sb=(p[2]*np.sin(t)+p[3]*np.cos(t))*scale; o=np.isfinite(X); u=np.sort(X[o]); u=u[(u>6.5)&(u<55)]; V.append((u,np.interp(u-sa,x,A)+np.interp(u-sb,x,B)))
        try: r=slope(i,0,1.,V=(V,th),nb=200)
        except Exception as e: print(repr(e)); continue
        print('   separation x%.2f: simple fit gives PA %.0f +- %.0f (chi2 %.0f)'%(scale,r['pa'],r['pa_err'],r['chi2']))
