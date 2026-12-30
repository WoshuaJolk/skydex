"""Converged odds: average the evidence of many independent runs (instead of the odds). Usage: fpp_conv.py new|known runs firstseed"""
import sys,os,pickle,time,warnings; sys.path.insert(0,"./scripts"); from trload import tr; warnings.filterwarnings("ignore")
import numpy as np,glob
from scipy.special import logsumexp
os.chdir("./fpp"); sig,n,s0=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); T=pickle.load(open("target.pkl","rb")); L=np.load(f"fold_{sig}.npz"); S=T.stars; S["fluxratio"]=0.; S["tdepth"]=0.; S.loc[0,"fluxratio"]=1.; S.loc[0,"tdepth"]=6.4e-4 if sig=="new" else 8.3e-4; T.trilegal_fname=glob.glob("*extended_background.csv")[0]; Z=[]; t0=time.time()
for seed in range(s0,s0+n):
    np.random.seed(seed); T.calc_probs(time=L["x"],flux_0=L["y"],flux_err_0=float(L["s"]),P_orb=float(L["P"]),N=200000,parallel=True,verbose=0,exptime=.0204335,nsamples=7); Z.append(T.lnZ.copy())
Z=np.array(Z); np.savez(f"conv_{sig}_{s0}.npz",Z=Z,names=T.probs.scenario.values); print(sig,"runs",n,round(time.time()-t0),"s",flush=True)
