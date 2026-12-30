"""Final transit fit of KIC 2436913 on the raw-image light curve (src2_2436913.npz, all 17 quarters, not folded): period, mid-time, radius ratio, impact, star density. Star radius 1.16 +- 0.07, density prior 0.90 +- 0.20 g/cc (cluster member just below the turn-off). Errors widened so that the depths per quarter scatter as expected."""
import sys,time; sys.path.append("ngc6819/scripts"); import numpy as np; from trload import _Q; import emcee
H=""; P0,T0=4.35908,131.368; d=np.load("../data/src2_2436913.npz"); Q=sorted(int(k[1:]) for k in d.files if k[0]=="t"); T=[];Y=[];E=[];K=[]
for q in Q:
    t,y=d[f"t{q}"],d[f"y{q}"]; s=1.4826*np.median(np.abs(y)); g=np.abs(y)<5*s; T.append(t[g]); Y.append(y[g]); E.append(np.full(g.sum(),s)); K.append(np.full(g.sum(),q))
T,Y,E,K=map(np.concatenate,(T,Y,E,K)); np.savetxt(H+"data/lightcurve_raw_images.csv",np.c_[T+2454833,1+Y,E,K],delimiter=",",header="bjd_tdb,relative_flux,error,quarter",comments="",fmt=["%.6f","%.6f","%.6f","%d"])
ph=(T-T0+P0/2)%P0-P0/2; w=np.abs(ph)<.3; o=w&(np.abs(ph)>.09); 
for q in Q: j=K==q; Y[j]-=np.average(Y[j&o])
rows=[]
for q in Q: i=(K==q)&(np.abs(ph)<.040); rows.append((q,-1e6*Y[i].mean(),1e6*E[i][0]/i.sum()**.5,len(np.unique(np.round((T[i]-T0)/P0)))))
r=np.array(rows); W=r[:,2]**-2; m=(W*r[:,1]).sum()/W.sum(); chi=(W*(r[:,1]-m)**2).sum(); f=max(1,(chi/(len(Q)-1))**.5); print("central dip %.0f +- %.0f ppm, chi2 %.1f for %d, errors widened by %.2f, dips with data %d"%(m,f*W.sum()**-.5,chi,len(Q)-1,f,r[:,3].sum())); np.savetxt(H+"data/depth_per_quarter.csv",r,delimiter=",",header="quarter,dip_ppm,error_ppm,dips_with_data",comments="",fmt=["%d","%.0f","%.0f","%d"])
N=np.round((T-T0)/P0); od=[(lambda j:(-1e6*Y[j].mean(),f*1e6*np.sqrt((E[j]**2).sum())/j.sum()))(w&(np.abs(ph)<.04)&(N%2==v)) for v in (1,0)]; h=np.abs((T-T0)%P0-P0/2)<.04; print("odd %.0f+-%.0f even %.0f+-%.0f half phase %.0f+-%.0f ppm"%(*od[0],*od[1],-1e6*Y[h].mean(),f*1e6*np.sqrt((E[h]**2).sum())/h.sum()))
t,y,e=T[w],Y[w],E[w]*f; Nm=int(round((np.average(t)-T0)/P0)); Tm=T0+Nm*P0; tm=_Q(); tm.set_data(t,exptimes=.0204335,nsamples=5); LD=np.array([.45,.2]); G=6.674e-8
def ln(p):
    k,b,rho,dT,dP,c=p
    if not(.005<k<.3 and 0<=b<1+k and .05<rho<5 and abs(dT)<.05 and abs(dP)<2e-3): return -np.inf
    a=(G*rho*((P0+dP)*86400)**2/(3*np.pi))**(1/3); v=(y-tm.evaluate_ps(k,LD,Tm+dT,P0+dP,a,np.arccos(min(b/a,1)))+1-c)/e; return -.5*(v@v)-.5*((rho-.90)/.20)**2
rng=np.random.default_rng(2); n=16; s0=time.time(); S=emcee.EnsembleSampler(n,6,ln); p0=np.c_[rng.normal(.055,.002,n),rng.uniform(.1,.6,n),rng.normal(.9,.1,n),rng.normal(0,.002,n),rng.normal(0,3e-5,n),rng.normal(0,3e-5,n)]; p0=S.run_mcmc(p0,150); NS=0
while time.time()-s0<float(sys.argv[1]): p0=S.run_mcmc(p0,100); NS+=100
c=S.get_chain(discard=400,flat=True); L=S.get_log_prob(discard=400,flat=True); q_=lambda v,u="%.4g":(u+" (+"+u+" -"+u+")")%((lambda a:(a[1],a[2]-a[1],a[1]-a[0]))(np.percentile(v,[16,50,84]))); a=(G*c[:,2]*(P0*86400)**2/(3*np.pi))**(1/3); R=rng.normal(1.16,.07,len(c)); T14=24*P0/np.pi*np.arcsin(np.clip(np.sqrt(np.clip((1+c[:,0])**2-c[:,1]**2,0,None))/a,0,1))
print("steps",NS,"autocorr",np.round(S.get_autocorr_time(tol=0),0)); print("period %.6f +- %.6f d | mid-time BJD_TDB %.4f +- %.4f"%(P0+c[:,4].mean(),c[:,4].std(),Tm+2454833+c[:,3].mean(),c[:,3].std())); print("radius ratio",q_(c[:,0]),"| impact",q_(c[:,1],"%.2f"),"| density",q_(c[:,2],"%.2f"),"| duration h",q_(T14,"%.2f"),"| a/R*",q_(a,"%.1f")); print("radius (Earth, star 1.16+-0.07):",q_(c[:,0]*R*109.08,"%.1f"),"| for star 0.95: %.1f"%(np.median(c[:,0])*.95*109.08)); aAU=(1.0*(P0/365.25)**2)**(1/3); print("orbit %.4f AU for 1.0 solar mass, light %.0f x Earth for 5,500 K, balance temperature %.0f K"%(aAU,1.16**2*(5500/5772)**4/aAU**2,278.6*(1.16**2*(5500/5772)**4/aAU**2)**.25)); b=c[L.argmax()]; print("best",np.round(b,5).tolist()); np.savez("../data/final_2436913.npz",best=b,Tm=Tm,f=f,t=t,y=y,e=e)
