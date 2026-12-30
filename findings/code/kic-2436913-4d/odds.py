"""Stable odds: average the evidence of many runs, not the odds. fppconv91.py KIC star_radius runs firstseed depth_factor. Simulated background stars: own set if there, else the NGC 6819 set as a stand-in (denser field, so cautious)."""
import sys,os,pickle,time,glob,shutil,warnings; sys.path.append("ngc6819/scripts"); from trload import tr; warnings.filterwarnings("ignore"); import numpy as np
kic,R,n,s0,fac=int(sys.argv[1]),float(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),float(sys.argv[5]); os.chdir(f"ngc6791/fpp_{kic}"); L=np.load("fold_raw2.npz"); x,P,s=L["x"],float(L["P"]),float(L["s"])*fac; y=1+(L["y"]-1)*fac
own=[f for f in glob.glob("*extended_background.csv") if "standin" not in f]; f="standin_extended_background.csv"
if not own and not os.path.exists(f): shutil.copy("ngc6819/fpp/5111964_extended_background.csv",f)
T=pickle.load(open("target.pkl","rb")); S=T.stars; S["fluxratio"]=0.; S["tdepth"]=0.; S.loc[0,"fluxratio"]=1.; S.loc[0,"tdepth"]=float(1-np.sort(y)[:4].mean()); S.loc[0,["mass","rad"]]=[1.0 if R>1.1 else .95,R]; T.trilegal_fname=(own or [f])[0]
open("limit2.txt","a").close(); Z=[]; t0=time.time()
for seed in range(s0,s0+n): np.random.seed(seed); T.calc_probs(time=x,flux_0=y,flux_err_0=s,P_orb=P,contrast_curve_file="limit2.txt",filt="TESS",N=200000,parallel=True,verbose=0,exptime=.0204335,nsamples=7); Z.append(T.lnZ.copy())
np.savez(f"conv_{R}_{fac}_{s0}.npz",Z=np.array(Z),names=T.probs.scenario.values.astype(str)); print("runs",n,"background",T.trilegal_fname,round(time.time()-t0),"s",flush=True)
