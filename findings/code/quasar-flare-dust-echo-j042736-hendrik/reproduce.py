"""Recomputes the numbers of this entry from the CSV files in this folder (numpy only)."""
import csv,os,math
import numpy as np
D=os.path.dirname(os.path.abspath(__file__))
def rd(f):
    return list(csv.DictReader(open(os.path.join(D,f))))
def num(r,k):
    return np.array([float(x[k]) if x[k] not in ("","nan") else np.nan for x in r])
g=rd("gaia.csv");t,G=num(g,"mjd_tcb"),num(g,"G");base=np.median(G[t>58300]);F=10**(-.4*(G-base));i=int(np.argmax(F))
print("normal brightness (median after April 2018): G = %.2f"%base);print("peak: G = %.2f on MJD %.0f, %.1f times normal"%(G[i],t[i],F[i]));print("longest gap before the peak visit: %.0f days"%(t[i]-t[i-1]))
n=rd("neowise.csv");m=num(n,"mjd")
for b in("w1","w2"):
    f,e=num(n,b+"_flux_dn"),num(n,b+"_err_dn");q=np.median(f[:3]);k=int(np.argmax(f));print("%s: peak %.2f times normal on MJD %.0f, %.0f days after the optical peak; last epoch %.2f"%(b.upper(),f[k]/q,m[k],m[k]-t[i],f[-1]/q))
z=.577;H=70.;x=np.linspace(0,z,2001);dc=299792.458/H*np.trapezoid(1/np.sqrt(.3*(1+x)**3+.7),x);dl=dc*(1+z);DM=5*math.log10(dl)+25
print("distance modulus at z = 0.577 (H0 70, Om 0.3): %.2f; peak absolute magnitude (no K correction) %.1f"%(DM,G[i]-DM))
fl=3631e-23*10**(-.4*base)*(F-1)*3e18/6200;L=fl*4*math.pi*(dl*3.0857e24)**2;j=t>57030;E=np.trapezoid(np.clip(L[j],0,None),t[j]*86400)/(1+z)
print("extra light at peak (nu L_nu, G band): %.1e erg/s; energy in this band: %.1e erg"%(L.max(),E))
