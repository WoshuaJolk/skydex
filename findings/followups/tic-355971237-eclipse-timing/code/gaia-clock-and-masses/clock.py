"""Do the eclipses seen by Gaia itself follow Gaia's wide orbit? Free folded shape, inner period, and size of the delay (minutes)."""
import csv,sys,numpy as np,pandas as pd
csv.field_size_limit(10**9)
S={'355971237':'5311887291108314496','66955501':'194303667638420992','83624200':'429610017964782976'}
N={(r['source_id'],r['solution_type']):r for r in csv.DictReader(open('nss_two_body_orbit.csv'))}
def orb(k):
    o=N[S[k],'AstroSpectroSB1'];g=lambda x:float(o[x]);return dict(P=g('period'),e=g('eccentricity'),w=np.radians(g('arg_periastron')),T=g('t_periastron')+936.875,K=g('semi_amplitude_primary'),i=np.radians(g('inclination')),O=np.radians(g('pos_ascending_node')),a=g('semi_major_axis'),plx=g('parallax'),Pin=float(N[S[k],'EclipsingBinary']['period']))
def kep(M,e):
    M=(M+np.pi)%(2*np.pi)-np.pi;E=M+e*np.sin(M)
    for _ in range(25):E=E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    return E
def z1(t,o):  # path of the velocity star along the line of sight, in units of a1 sin i (away = +); t BTJD
    E=kep(2*np.pi*(t-o['T'])/o['P'],o['e']);return (np.cos(E)-o['e'])*np.sin(o['w'])+np.sqrt(1-o['e']**2)*np.sin(E)*np.cos(o['w'])
def a1sini(o):return o['K']*o['P']*86400*np.sqrt(1-o['e']**2)/2/np.pi/299792.458/60   # light minutes
def phot(k,b='g'):
    d=pd.read_csv(f'ep/{S[k]}.csv');t=d.mjd.values-56999.5-19.5/86400;f=d[f'{b}_flux'].values.astype(float);e=d[f'{b}_flux_error'].values.astype(float);ok=np.isfinite(f)&(f>0)&np.isfinite(e);m=np.median(f[ok]);return t[ok],f[ok]/m,np.hypot(e[ok]/m,.0015)
def H(ph,n):a=2*np.pi*np.outer(ph,np.arange(1,n+1));return np.c_[np.ones(len(ph)),np.cos(a),np.sin(a)]
def chi(t,f,e,P,d,n,keep=None):
    A=H((t-d/1440-2900)/P,n)/e[:,None];c=np.linalg.lstsq(A,f/e,rcond=None)[0];r=f/e-A@c;return r
def best(t,f,e,k,n,z,A):   # minimum over the inner period for one delay size
    o=orb(k);P0=o['Pin'];dp=P0**2/np.ptp(t)*np.linspace(-.12,.12,61);c=[(chi(t,f,e,P0+x,A*z,n)**2).sum() for x in dp];j=int(np.argmin(c));return c[j],P0+dp[j]
if __name__=='__main__':
    G=np.arange(-40,40.1,1.)
    for k in S:
        o=orb(k);U=a1sini(o);print('==',k,'velocity star path a1 sin i = %.1f light minutes'%U)
        for b in('g','rp','bp'):
            t,f,e=phot(k,b);z=z1(t,o)
            for n in((4,6,8) if b=='g' else (6,)):
                r=chi(t,f,e,o['Pin'],-U*z,n);k_=abs(r-np.median(r))<5*1.4826*np.median(abs(r));tt,ff,ee=t[k_],f[k_],e[k_]
                c=np.array([best(tt,ff,ee,k,n,z[k_],A)[0] for A in G]);j=c.argmin();s2=c[j]/(len(tt)-2*n-3);l,h=max(0,j-3),min(len(G),j+4);q=np.polyfit(G[l:h]-G[j],c[l:h]/s2,2);print(b,'harmonics',n,'n %d chi2/dof %.1f | delay size %.1f +- %.1f min | relative chi2: none +%.0f, reversed +%.0f'%(len(tt),s2,G[j]-q[1]/2/q[0],1/np.sqrt(max(q[0],1e-9)),(c[40]-c[j])/s2,(np.interp(-G[j],G,c)-c[j])/s2),flush=True)
