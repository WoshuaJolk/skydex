"""thr.txt from the controls only. A: .9995 quantile of the sum over all controls (the larger of simulated and Quaoar), not below 0.
B: .9995 quantile of the strongest moonless peak per data set, from a Gumbel fit to the independent simulated data sets; not below the highest peak of any control."""
import glob,json,numpy as np
sets=[];x=[]
for f in sorted(glob.glob("sim_*.json")):
    d=np.array(json.load(open(f))["null"],float); k=180
    for i in range(len(d)//k): sets.append(d[i*k:(i+1)*k,2].max())
    x.append(d)
x=np.concatenate(x); q=np.concatenate([np.load(f) for f in sorted(glob.glob("null_quaoar_*.npy"))]); sets=np.maximum(np.array(sets),3.)                # no peak above 3 counts as 3
TA=max(0.,np.quantile(np.where(x[:,1]>=3,x[:,0],-9),.9995),np.quantile(np.where(q[:,1]>=3,q[:,0],-9),.9995))
b=sets.std(ddof=1)*6**.5/np.pi; m=sets.mean()-.5772*b; TB=max(m-b*np.log(-np.log(.9995)),sets.max(),q[:,2].max())
open("thr.txt","w").write("%.2f %.2f\n"%(np.ceil(TA*100)/100,np.ceil(TB*100)/100))
print("simulated data sets",len(sets),"controls",len(x),"Quaoar controls",len(q)); print("strongest moonless peak per set: mean %.2f max %.2f; Gumbel .9995 %.2f; Quaoar max %.2f"%(sets.mean(),sets.max(),m-b*np.log(-np.log(.9995)),q[:,2].max())); print("TA TB",open("thr.txt").read())
