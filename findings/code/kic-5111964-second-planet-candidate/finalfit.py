"""Final numbers for KIC 5111964: limb-darkened transit fit of each signal, with the other one hidden. Usage: finalfit.py outer|inner"""
import sys,glob,numpy as np,pandas as pd; from trload import tr,_Q; import emcee; from astropy.io import fits; from kclean import join
w=sys.argv[1]; H=""; P0,T00,P2,T2=(10.10355,6.316,4.88677,.962) if w=="outer" else (4.88677,.962,10.10355,6.316); RAW=[]
for f in sorted(glob.glob("data/iris/hlsp*005111964-q*_lc.fits")):
    d=fits.getdata(f,1); t=np.asarray(d["TIME"],float); y=np.asarray(d["FLUX"],float); g=np.isfinite(t)&np.isfinite(y)&(y!=0); RAW.append((int(f.split("-q")[1][:2]),t[g],y[g]))
t,z,e,q=join(RAW,1.5)
if w=="outer": pd.DataFrame(dict(time_bjd_minus_2454833=t.round(6),flux_minus_1=z.round(7),error=e.round(7),quarter=q.astype(int))).to_csv(H+"lightcurve_cleaned.csv",index=False); pd.concat([pd.DataFrame(dict(quarter=a,time_bjd_minus_2454833=b.round(6),iris_flux=c.round(3))) for a,b,c in RAW]).to_csv(H+"lightcurve_iris_uncleaned.csv",index=False)
N0=round((t.mean()-T00)/P0); Tm=T00+N0*P0; ph=(t-T00+P0/2)%P0-P0/2; g=(np.abs(ph)<.3)&(np.abs((t-T2+P2/2)%P2-P2/2)>.09); t,z,e,q=t[g],z[g],e[g],q[g].astype(int); m=_Q(); m.set_data(t-Tm,exptimes=.0204335,nsamples=7); LD=np.array([.50,.18]); W=e**-2.; Q=[q==u for u in np.unique(q)]; RHO=(1.41*.88/.88**3,.25)
def model(p): k,b,r,dT,dP=p; P=P0+dP; a=(6.674e-8*r*(P*86400)**2/(3*np.pi))**(1/3); return m.evaluate_ps(k,LD,dT,P,a,np.arccos(b/a))-1
def ln(p):
    k,b,r,dT,dP=p
    if not(.002<k<.2 and 0<=b<1+k and .1<r<10 and abs(dT)<.1 and abs(dP)<.004): return -np.inf
    x=z-model(p); c=0
    for i in Q: v=x[i]; wi=W[i]; c+=(wi*v*v).sum()-(wi*v).sum()**2/wi.sum()
    return -.5*c-.5*((r-RHO[0])/RHO[1])**2
rng=np.random.default_rng(1); n=24; p0=np.c_[rng.normal(.026,.002,n),rng.uniform(.1,.6,n),rng.normal(RHO[0],.1,n),rng.normal(0,.004,n),rng.normal(0,2e-4,n)]; s=emcee.EnsembleSampler(n,5,ln); s.run_mcmc(p0,int(sys.argv[2])); c=s.get_chain(discard=int(sys.argv[2])//3,flat=True); R=rng.normal(.88,.05,len(c)); f=lambda x:"%.6g +%.2g -%.2g"%(np.median(x),np.percentile(x,84.1)-np.median(x),np.median(x)-np.percentile(x,15.9))
P=P0+c[:,4]; a=(6.674e-8*c[:,2]*(P*86400)**2/(3*np.pi))**(1/3); T14=24*P/np.pi*np.arcsin(np.sqrt(np.clip((1+c[:,0])**2-c[:,1]**2,0,None))/a); best=c[np.argmax(s.get_log_prob(discard=int(sys.argv[2])//3,flat=True))]; x=z-model(best); print("==",w,"points",len(t),"acceptance %.2f"%s.acceptance_fraction.mean(),"chain length/autocorrelation %.0f"%(int(sys.argv[2])*.67/np.nanmax(s.get_autocorr_time(tol=0))))
for nm,v in (("period_d",P),("mid_time_bjd_tdb",2454833+Tm+c[:,3]),("radius_ratio",c[:,0]),("impact",c[:,1]),("radius_earth",109.1*c[:,0]*R),("depth_ppm_k2",1e6*c[:,0]**2),("duration_h",T14),("a_over_R",a)): print("  ",nm,("%.5f +- %.5f"%(np.median(v),v.std())) if "bjd" in nm else f(v))
print("   chi2 per point %.3f"%((W*x*x).sum()/len(x)))
