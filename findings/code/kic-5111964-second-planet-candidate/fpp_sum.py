import glob,numpy as np; from scipy.special import logsumexp
for sig in ("new","known"):
    F=sorted(glob.glob(f"./fpp/conv_{sig}_*.npz"))
    if not F: continue
    D=[np.load(f,allow_pickle=True) for f in F]; Z=np.concatenate([d["Z"] for d in D]); nm=D[0]["names"]; Z=np.where(np.isfinite(Z),Z,-1e9)
    def odds(Z): l=logsumexp(Z,axis=0)-np.log(len(Z)); return np.exp(l-logsumexp(l))
    p=odds(Z); on=np.isin(nm,["TP","PTP","DTP"]); pl=np.isin(nm,["TP","PTP","DTP","STP","BTP"]); rng=np.random.default_rng(0); B=np.array([odds(Z[rng.integers(0,len(Z),len(Z))]) for _ in range(400)]); a,b=1-B[:,on].sum(1),1-B[:,pl].sum(1); print(sig,"runs",len(Z),"| not a planet around this star: %.2f%% (%.2f-%.2f)"%(100*(1-p[on].sum()),*np.percentile(100*a,[5,95])),"| not a planet at all: %.2f%% (%.2f-%.2f)"%(100*(1-p[pl].sum()),*np.percentile(100*b,[5,95])),"|"," ".join("%s %.3f"%(k,v) for k,v in sorted(zip(nm,p),key=lambda x:-x[1]) if v>5e-4))
