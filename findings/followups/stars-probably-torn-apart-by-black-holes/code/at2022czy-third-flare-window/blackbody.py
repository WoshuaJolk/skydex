"""Blackbody fits to host-subtracted, dereddened photometry of both flares (rest-frame L, T, R)."""
import numpy as np
from scipy.optimize import curve_fit
z=.1079;DL=500.*3.0857e24;h,c,k,s=6.626e-27,2.998e10,1.381e-16,5.67e-5
LAM=dict(uw2=2055,um2=2246,uw1=2580,u=3467,g=4810,o=6790,c=5330,r=6420,i=7820,z=9260);RL=dict(uw2=8.05,um2=8.6,uw1=6.2,u=4.9,g=3.6,o=2.4,c=3.1,r=2.5,i=1.9,z=1.45) # A/E(B-V)
def m(l,lT,lL):
    T=10**lT;nu=c/(l*1e-8)*(1+z);B=2*h*nu**3/c**2/np.expm1(np.clip(h*nu/k/T,0,500));return 10**lL*np.pi*B/(s*T**4)*(1+z)/(4*np.pi*DL**2)*1e29
E={ 'flare 1, 14 Mar 2022 (MJD 59652.6) Swift':dict(uw2=(71.2,5),um2=(84.6,6.4),uw1=(115.3,8.6),u=(140.2,12)),
 'flare 1, 24 Mar 2022 (59662.6) Swift':dict(uw2=(53.3,5),um2=(70.9,6.5),uw1=(106.4,10),u=(153.6,16.6)),
 'flare 1, 30 Mar 2022 (59669.0) Swift':dict(uw2=(33.2,4.2),um2=(56.8,5.8),uw1=(63.5,7.7),u=(122.5,16)),
 'flare 1, 12-23 May 2022 DECam+Swift':dict(uw2=(90.2,7),um2=(98.9,7.7),uw1=(135,11.2),u=(109.8,13.3),g=(107,7),r=(84,6),i=(87,7),z=(58,9)),
 'flare 2, 28-30 May 2024 (60458.5-60460)':dict(um2=(67.2,4.7),o=(39,6),c=(49,10)),
 'flare 2, 11-12 Jun 2024 (60472)':dict(u=(93.6,6.3),o=(64.,4)),
 'flare 2, 25-27 Jun 2024 (60487-90)':dict(um2=(36.2,2.9),o=(43,8)),
 'flare 2, 9 Jul 2024 (60499-501)':dict(u=(33.8,4.1),o=(38,6)),
 'flare 2, 31 Jul 2024 (60523)':dict(uw2=(14.4,4.6),um2=(16.9,9),uw1=(31.5,11.2),u=(7.4,17.5))}
if __name__=='__main__':
    for n,v in E.items():
        L=np.array([LAM[b] for b in v],float);A=np.array([10**(.4*RL[b]*.0221) for b in v]);f=np.array([x[0] for x in v.values()])*A;e=np.array([x[1] for x in v.values()])*A;best=None
        for T0 in (4.,4.2,4.4,4.7):
            try:
                p,C=curve_fit(m,L,f,[T0,43.5],e,absolute_sigma=True,bounds=([3.7,41],[5.3,47]));x=(((f-m(L,*p))/e)**2).sum()
                if best is None or x<best[0]: best=(x,p,C)
            except Exception: pass
        x,p,C=best;nu=c/(L*1e-8);print('%-48s T=%5.1f kK (+-%.0f%%) L=%.1e (+-%.2f dex) R=%.1e cm chi2 %.1f/%d'%(n,10**p[0]/1e3,230*C[0,0]**.5,10**p[1],C[1,1]**.5,np.sqrt(10**p[1]/(4*np.pi*s*10**(4*p[0]))),x,len(L)-2),'uv nuLnu %.1e'%(nu[0]*f[0]*1e-29*4*np.pi*DL**2))
