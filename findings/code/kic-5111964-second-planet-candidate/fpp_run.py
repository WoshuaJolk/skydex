"""False-positive odds with TRICERATOPS. Usage: fpp_run.py new|known gaia|trilegal none|limit"""
import sys,types,os,pickle,time,glob,warnings; sys.path.insert(0,"./scripts"); from trload import tr; warnings.filterwarnings("ignore")
import numpy as np,pandas as pd
os.chdir("./fpp")
sig,bg,lim=sys.argv[1:4]; T=pickle.load(open("target.pkl","rb")); L=np.load(f"fold_{sig}.npz"); S=T.stars; S["fluxratio"]=0.; S["tdepth"]=0.; S.loc[0,"fluxratio"]=1.; S.loc[0,"tdepth"]=6.4e-4 if sig=="new" else 8.3e-4
tri=glob.glob("*extended_background.csv")
if bg=="extended":
    assert tri
    T.trilegal_fname=tri[0]
# limit: Gaia sees no star beyond about 1 arcsec down to 4-5 mag fainter; the pixel test excludes everything beyond 2 arcsec at any brightness
open("limit.txt","w").write("0.0,0.0\n0.5,0.0\n0.8,1.5\n1.0,3.0\n1.5,4.5\n1.99,5.0\n2.0,20\n5.0,20\n"); r=[]
for seed in range(3):
    np.random.seed(seed); t0=time.time(); T.calc_probs(time=L["x"],flux_0=L["y"],flux_err_0=float(L["s"]),P_orb=float(L["P"]),contrast_curve_file="limit.txt" if lim=="limit" else None,filt="TESS",N=200000,parallel=True,verbose=0,exptime=.0204335,nsamples=7); p=T.probs.groupby("scenario").prob.sum(); r.append((T.FPP,p)); print(sig,bg,lim,"seed",seed,"FPP %.4f"%T.FPP,"%.0f s"%(time.time()-t0),"| planet radius if on the star %.2f"%T.probs.R_p[0],flush=True)
m=pd.concat([x[1] for x in r],axis=1).mean(axis=1).sort_values(ascending=False); print("RESULT",sig,bg,lim,"mean FPP %.4f, spread %.4f |"%(np.mean([x[0] for x in r]),np.std([x[0] for x in r]))," ".join("%s %.4f"%(k,v) for k,v in m.items() if v>5e-5),flush=True)
