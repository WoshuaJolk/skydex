"""TYC 3669-1329-1: size of the eclipse delay on Gaia's 169.8-day orbit, from Gaia photometry, from TESS eclipse times, and both on one clock"""
from clock import *
import clock
S.clear();S['tyc']='404926870968499072'
def orb(k):
    o=N[S[k],'AstroSpectroSB1'];g=lambda x:float(o[x]);return dict(P=g('period'),e=g('eccentricity'),w=np.radians(g('arg_periastron')),T=g('t_periastron')+936.875,K=g('semi_amplitude_primary'),i=np.radians(g('inclination')),O=np.radians(g('pos_ascending_node')),a=g('semi_major_axis'),plx=g('parallax'),Pin=.5726115)
clock.orb=orb
G=np.arange(-20,20.1,.5)
def prep(b,n,z0=-3.5):
    t,f,e=phot('tyc',b);o=orb('tyc');bb=best(t,f,e,'tyc',n,z1(t,o),z0)[1];r=chi(t,f,e,bb,z0*z1(t,o),n);k=abs(r-np.median(r))<5*1.4826*np.median(abs(r));return t[k],f[k],e[k]
def curve(t,f,e,n,o,P):   # chi2[size, period]
    z=z1(t,o);return np.array([[(chi(t,f,e,p,A*z,n)**2).sum() for p in P] for A in G])
def par(c):
    j=int(c.argmin());l,h=max(0,j-4),min(len(G),j+5);q=np.polyfit(G[l:h]-G[j],c[l:h],2);return G[j]-q[1]/2/q[0],1/np.sqrt(max(q[0],1e-9))
if __name__=='__main__':
    o=orb('tyc');print('bright star path a1 sin i %.2f light minutes; Gaia mass ratio .958'%a1sini(o));P=.5726115+.572**2/1950*np.linspace(-.1,.1,81)
    f0=phot('tyc')[1];print('G range',np.quantile(f0,[0,.02,.1,.5,.98,1]).round(4))
    for b in('g','bp','rp'):
        for n in((4,6,8,10) if b=='g' else (6,)):
            t,f,e=prep(b,n);c=curve(t,f,e,n,o,P);m=c.min(1);s2=m.min()/(len(t)-2*n-3);A,s=par(m/s2);print(b,'harmonics',n,'n %d chi2/dof %.1f size %.2f +- %.2f gain over none %.0f over reversed %.0f  P %.6f'%(len(t),s2,A,s,(m[40]-m.min())/s2,(np.interp(-A,G,m)-m.min())/s2,P[c[m.argmin()].argmin()]))
