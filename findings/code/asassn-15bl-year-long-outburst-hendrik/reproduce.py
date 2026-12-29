"""Recomputes the numbers of this entry from the CSV files in this folder (numpy only)."""
import csv,os,math
import numpy as np
D=os.path.dirname(os.path.abspath(__file__))
def rd(f):
    return list(csv.DictReader(open(os.path.join(D,f))))
def num(r,k):
    return np.array([float(x[k]) if x[k] not in ("","nan") else np.nan for x in r])
g=rd("gaia.csv");t,G=num(g,"mjd_tcb"),num(g,"G");p=G<17.4;print("bright phase: %d Gaia visits over %.0f days, median G = %.2f, range %.2f-%.2f"%(p.sum(),t[p][-1]-t[p][0],np.median(G[p]),G[p].min(),G[p].max()))
q=(t>t[p][-1])&(t<57760);print("fading 2016 to January 2017: %.4f mag per day"%np.polyfit(t[q],G[q],1)[0])
s=rd("skymapper_decam.csv")
print("8 January 2015, 3-sigma limits:",[(r["filter"],round(float(r["limit_3sigma"]),2)) for r in s if r["instrument"]=="SkyMapper" and float(r["mjd"])<57031])
print("16-17 January 2015:",[(r["filter"],round(float(r["mag"]),2)) for r in s if r["mag"] and 57038<float(r["mjd"])<57040])
for r in s:
    if r["instrument"]=="DECam":print("DECam MJD %s %s: %s (3-sigma limit %s)"%(r["mjd"],r["filter"],r["mag"] or "not detected",r["limit_3sigma"]))
d=1000/.8511;DM=5*math.log10(d/10);last=[float(r["mag"]) for r in s if r["instrument"]=="DECam" and r["filter"]=="g" and r["mag"]][-1];print("Gaia DR3 parallax 0.851 +/- 0.108 mas: %.0f pc; absolute magnitude %.1f bright, %.1f faint; range %.1f mag"%(d,np.median(G[p])-DM,last-DM,last-np.median(G[p])))
