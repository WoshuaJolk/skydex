"""Gaia clock (delay size from Gaia brightness alone) for the systems of the BD+38 3383 entry, on their fixed Gaia outer orbits"""
from clock import *
import clock
S.clear();S.update({'bd38 3383':'2100093047575452032','tyc4288':'2209124232664176640','hd66647':'5597548349098533632','ato252':'4332553826118822912','tyc3926':'2153210286812636544','kic5039441 (control)':'2073575717651114752'})
PIN={'2100093047575452032':1.04946,'2209124232664176640':2.14535,'5597548349098533632':3.07528,'4332553826118822912':.5977,'2153210286812636544':1.05498,'2073575717651114752':2.15138}
def orb(k):
    o=N[S[k],'Orbital'];g=lambda x:float(o[x]);return dict(P=g('period'),e=g('eccentricity'),w=np.radians(g('arg_periastron')),T=g('t_periastron')+936.875,K=np.nan,i=np.radians(g('inclination')),O=0,a=g('semi_major_axis'),plx=g('parallax'),Pin=PIN[S[k]])
clock.orb=orb
G=np.arange(-20,20.1,1.)
def bst(t,f,e,k,n,z,A):
    P0=orb(k)['Pin'];dp=P0**2/np.ptp(t)*np.linspace(-.25,.25,81);c=[(chi(t,f,e,P0+x,A*z,n)**2).sum() for x in dp];j=int(np.argmin(c));return c[j],P0+dp[j]
for k in S:
    o=orb(k);a=o['a']/o['plx']*np.sin(o['i'])*8.317
    t,f,e=phot(k);z=z1(t,o);print('==',k,'n',len(t),'photocentre path %.2f light min'%a,'G range',np.quantile(f,[0,.03,.5,1]).round(3),flush=True)
    for n in(6,10):
        r=chi(t,f,e,bst(t,f,e,k,n,z,0)[1],0*z,n);q=abs(r-np.median(r))<6*1.4826*np.median(abs(r));tt,ff,ee=t[q],f[q],e[q]
        c=np.array([bst(tt,ff,ee,k,n,z[q],A)[0] for A in G]);j=c.argmin();s2=c[j]/(len(tt)-2*n-3);l,h=max(0,j-3),min(len(G),j+4);p=np.polyfit(G[l:h]-G[j],c[l:h]/s2,2);print('  harmonics %d: size %.1f +- %.1f min chi2/dof %.1f gain over none %.0f reversed %.0f'%(n,G[j]-p[1]/2/p[0],1/np.sqrt(max(p[0],1e-9)),s2,(c[20]-c[j])/s2,(np.interp(-G[j],G,c)-c[j])/s2),flush=True)
