# same pieces, but with very long periods instead of 287.5 years: does the push, the map or the split date change?
from strip import *; import fit2; from fit2 import *
def solveP(P):
    ia=(P*365.25/(2*np.pi)*np.sqrt(MUB))**(-2/3) if np.isfinite(P) else 0.
    def f(s,E0,T=None,tol=None):
        # speed scale so that the barycentric energy, taken at 45 au on the way in, is right
        c=sun(E0); y=s-c; rr=np.linalg.norm(y[:3]); d=y[3:]/np.linalg.norm(y[3:]); mk=lambda x:np.r_[s[:3],d*np.sqrt(GMS*(2/rr-x))+c[3:]]
        def g(x): b=back(mk(x),E0,E0-26000.); return bel(b,E0-26000.)['ia']-ia
        a=getattr(f,'last',ia); h=1e-5/AU; ga=g(a)
        for _ in range(8):
            k=(g(a+h)-ga)/h; a=a-ga/k; ga=g(a)
            if abs(ga)*AU<1e-8: break
        f.last=a; return mk(a)
    return f
def road(s,E0):
    t=E0-300
    while True:
        b0=back(s,E0,t)
        if np.linalg.norm(b0[:3])>40*AU: return bel(b0,t),np.linalg.norm(b0[:3])
        t-=1000
if __name__=='__main__':
    P0=paths(); t=jd(2026,12,28); tps=t+np.array([90,365,730,1460.]); ref=sky(pos(*P0['X2_0'],tps,t),t); t2=jd(2027,5,15); ref2=sky(pos(*P0['X2_0'],tps[1:],t2),t2)
    for o,fn in ((W,'obs_W1.json'),(X,'obs_X2.json')):
        t0,x0=nominal(o); s=h2s(x0[0],t0); E0=np.floor(float(o['elements']['tp'])-120)+.5; sE=back(s,t0,E0); keep=fit(fn,sE,E0,(False,)*3,tie=False,verb=False)['good']
        for Py in (287.5,1200.,5000.,30000.):
            fit2.solve_speed=solveP(Py)
            for fr in ((False,)*3,(True,False,False)):
                try:
                    r=fit5(fn,sE,E0,fr,keep=keep,verb=False); b,R=road(r['s'],E0); a=sky(pos(b,R,tps,t),t); a2=sky(pos(b,R,tps[1:],t2),t2); c=np.cos(np.radians(ref[1])); c2=np.cos(np.radians(ref2[1]))
                    print(fn[4:6],'P %6.0f'%Py,'push' if fr[0] else 'none','chi2 %.0f/%d A1 %.0fe-8'%(r['chi2'],r['nd'],r['A'][0]*1e8),'| shift of map now:',' '.join('%+.2f%+.2f'%((x-y)*z,p-q) for x,y,z,p,q in zip(a[0],ref[0],c,a[1],ref[1])),'| in May 2027:',' '.join('%+.2f%+.2f'%((x-y)*z,p-q) for x,y,z,p,q in zip(a2[0],ref2[0],c2,a2[1],ref2[1])),flush=True)
                    np.savez('alt_%s_%d_%d.npz'%(fn[4:6],Py,fr[0]),s=r['s'],A=r['A'],E0=E0)
                except Exception as e: print(fn[4:6],Py,fr[0],'failed',repr(e)[:120],flush=True)
