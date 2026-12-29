"""Recomputes the numbers of this entry from the CSV files in this folder (numpy only and scipy)."""
import csv,os,math
import numpy as np
D=os.path.dirname(os.path.abspath(__file__))
def rd(f):
    return list(csv.DictReader(open(os.path.join(D,f))))
def num(r,k):
    return np.array([float(x[k]) if x[k] not in ("","nan") else np.nan for x in r])
from scipy.optimize import least_squares
g=rd("gaia.csv");t,m=num(g,"mjd_tcb"),num(g,"G");G=10**(-.4*(m-20));print("Gaia: faintest %.2f, brightest %.2f on MJD %.0f"%(m.max(),m.min(),t[np.argmin(m)]))
s=[r for r in rd("skymapper.csv") if r["filter"] in "gr" and float(r["mjd"])>57100];P=[]
for b in "gr":
    r=[x for x in s if x["filter"]==b];T=num(r,"mjd");f=num(r,"quasar_flux_zp20");e=num(r,"quasar_flux_err");Q=[]
    for k in np.unique(T//30):
        j=T//30==k;Q.append((T[j].mean(),np.median(f[j]),max(math.sqrt((e[j]**2).mean()/j.sum()),.02*np.median(f[j]))))
    Q=np.array(Q);j=Q[:,0]<57900;c=np.median(np.interp(Q[j,0],t,G)/Q[j,1]);Q[:,1:]*=c;P.append(Q)
P=np.vstack(P);T=np.r_[t,P[:,0]];F=np.r_[G,P[:,1]];E=np.r_[np.hypot(.02*G,.08*G),np.hypot(P[:,2],.08*P[:,1])];N=len(T)
u=[float(r["mag"]) for r in s if r["mag"] and float(r["mjd"])>59400];print("SkyMapper September 2021:",u)
def lin(M):
    c=np.linalg.lstsq(M/E[:,None],F/E,rcond=None)[0];return M@c,c
def lens(p):
    x=np.hypot((T-p[0])/np.exp(p[1]),np.exp(p[2]));return lin(((x*x+2)/(x*np.sqrt(x*x+4)))[:,None])
def skew(p):
    return lin(np.c_[np.exp(-abs(T-p[0])/np.exp(np.where(T<p[0],p[1],p[2]))),np.ones(N)])
for name,fn,st,k in(("single-star lens",lens,[[58240,np.log(w),np.log(v)] for w in(200,600,2000) for v in(.05,.2)],4),("lopsided flare",skew,[[58225,5,5],[58225,6,6]],5)):
    o=min((least_squares(lambda p:(fn(p)[0]-F)/E,x,bounds=([58100,3,-6],[58350,12,9]),max_nfev=300) for x in st),key=lambda q:q.cost);q=o.x;print("%s: chi-squared %.0f for %d points, BIC %.0f, parameters %s"%(name,2*o.cost,N,2*o.cost+k*np.log(N),np.r_[q[0],np.exp(q[1:])].round(3).tolist()))
