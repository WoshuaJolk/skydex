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
