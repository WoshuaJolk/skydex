"""Closest straight-line approach of J1621's past path to possible source galaxies, each moving at its own known velocity; distance of the star free, motion errors from transit bootstrap."""
import numpy as np, astropy.units as u
from astropy.coordinates import SkyCoord, Galactocentric, galactocentric_frame_defaults
galactocentric_frame_defaults.set('v4.0'); rng=np.random.default_rng(5); N=3000
S=np.array([[.114**2,.54*.114*.171],[.54*.114*.171,.171**2]])*1.04**2
# name: ra dec d_kpc pmra pmdec(mas/yr) vhel
G={'LMC':(80.9,-69.75,49.6,1.91,.23,262),'SMC':(13.16,-72.8,62.4,.80,-1.22,146),'Sgr dwarf':(283.8,-30.5,26.5,-2.69,-1.36,140),'M31':(10.685,41.269,776,.049,-.038,-301),'M33':(23.462,30.66,859,.045,.021,-180),'M32':(10.674,40.865,776,.049,-.038,-200),'NGC 205':(10.09,41.685,806,.049,-.038,-246),'NGC 6822':(296.24,-14.80,500,-.06,-.07,-55),'IC 1613':(16.2,2.12,755,.03,0,-234),'NGC 55':(3.72,-39.2,1930,0,0,129),'NGC 300':(13.72,-37.68,2000,0,0,144),'NGC 253':(11.89,-25.29,3500,0,0,243),'M81':(148.9,69.07,3600,0,0,-34),'Cen A':(201.37,-43.02,3800,0,0,547),'M77':(40.67,-.01,10100,0,0,1137),'NGC 1399 (Fornax)':(54.62,-35.45,19900,0,0,1425),'M87 (Virgo)':(187.7,12.39,16500,0,0,1284)}
def xv(ra,de,d,a,b,v):
    c=SkyCoord(ra=ra*u.deg,dec=de*u.deg,distance=d*u.kpc,pm_ra_cosdec=a*u.mas/u.yr,pm_dec=b*u.mas/u.yr,radial_velocity=v*u.km/u.s).transform_to(Galactocentric()); return c.cartesian.xyz.to_value(u.kpc),c.velocity.d_xyz.to_value(u.km/u.s)
Ds=np.array([30,50,75,100,150,200,250,300,350,400,450,600.]); pm=rng.multivariate_normal([-.510,-.770],S,N); rv=rng.normal(1600,15,N)
P=[]
for D in Ds:
    x,v=xv(np.full(N,245.28999663),np.full(N,39.77571934),np.full(N,D),pm[:,0],pm[:,1],rv); P.append((x.T,v.T))
print('median miss in kpc (2.5th percentile), and needed time in Myr at the best distance')
print('%-18s'%'source'+''.join('%12d'%d for d in Ds))
for n,g in G.items():
    gx,gv=xv(*g); o='%-18s'%n; T=[]
    if g[3]==0 and g[4]==0: gv=gx/np.linalg.norm(gx)*(gv@gx/np.linalg.norm(gx))
    for x,v in P:
        dx=x-gx; dv=v-gv; t=-(dx*dv).sum(1)/(dv**2).sum(1); t=np.minimum(t,0); m=np.linalg.norm(dx+dv*t[:,None],axis=1); o+='%6.0f(%4.0f)'%(np.median(m),np.percentile(m,2.5)); T.append(np.median(-t)*977.8)
    print(o,' t %.0f'%T[int(np.argmin([float(z.split('(')[0]) for z in o[18:].split(')')[:-1]]))])
# flight times and what is within reach
for D in (200,300,400): s=np.median(np.linalg.norm(P[list(Ds).index(D)][1],axis=1)); print('D',D,'speed %.0f km/s, %.1f Mpc per Gyr'%(s,s/977.8))
# companion needed if 1600 km/s were orbital: giant of R must fit its Roche lobe
for R in (40,80,120): print('R=%d Rsun: companion at least %.1e Msun'%(R,(1770**2*R/(437**2)/.462/1)**1.5/1.0**.5))
# close passage at the Milky Way: Hills speed limit for a giant binary (separation > R/0.4)
for R in (.5,1,10,50): a=R/.38; vb=437*np.sqrt(2/a)*np.sqrt(1); print('binary of 1+1 Msun, star radius %g: ejection about %.0f km/s from a 4.3e6 Msun black hole'%(R,np.sqrt(2)*437*np.sqrt(1/a)*(4.3e6/2)**(1/6)))
