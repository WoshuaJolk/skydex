"""Vectorised source fit for many galaxies incl. M87, and the chance rate for random directions of the sideways motion."""
import numpy as np, astropy.units as u
from astropy.coordinates import SkyCoord, Galactocentric, galactocentric_frame_defaults
galactocentric_frame_defaults.set('v4.0')
S=np.array([[.114**2,.54*.114*.171],[.54*.114*.171,.171**2]])*1.04**2; iS=np.linalg.inv(S); m=np.array([-.510,-.770])
def xv(ra,de,d,a,b,v):
    c=SkyCoord(ra=ra*u.deg,dec=de*u.deg,distance=d*u.kpc,pm_ra_cosdec=a*u.mas/u.yr,pm_dec=b*u.mas/u.yr,radial_velocity=v*u.km/u.s).transform_to(Galactocentric()); return c.cartesian.xyz.to_value(u.kpc),c.velocity.d_xyz.to_value(u.km/u.s)
# unit vectors at the star: velocity (galactocentric) = Vsun part + vr*r + k*D*(pmra*e + pmdec*n); linear, so solve directly
x0,v0=xv(245.29,39.7757194,1.,0,0,0.); _,v1=xv(245.29,39.7757194,1.,0,0,1.); _,va=xv(245.29,39.7757194,1.,1,0,0.); _,vd=xv(245.29,39.7757194,1.,0,1,0.)
r=v1-v0; e=va-v0; n=vd-v0; X0=x0-r  # position = X0 + D*r
G={'Galactic Centre':(0,0,0,0,0,0),'LMC':(80.9,-69.75,49.6,1.91,.23,262),'SMC':(13.16,-72.8,62.4,.80,-1.22,146),'Sgr dwarf':(283.8,-30.5,26.5,-2.69,-1.36,140),'Fornax dwarf':(39.96,-34.45,147,.38,-.36,55),'M31':(10.685,41.269,776,.049,-.038,-301),'M33':(23.462,30.66,859,.045,.021,-180),'M32':(10.674,40.865,776,.049,-.038,-200),'NGC 205':(10.09,41.685,806,.049,-.038,-246),'IC 1613':(16.2,2.12,755,.03,0,-234),'NGC 6822':(296.24,-14.80,500,-.06,-.07,-55),'IC 10':(5.07,59.3,790,0,0,-348),'NGC 55':(3.72,-39.2,1930,0,0,129),'NGC 300':(13.72,-37.68,2000,0,0,144),'NGC 253':(11.89,-25.29,3500,0,0,243),'IC 342':(56.7,68.1,3300,0,0,31),'M81':(148.9,69.07,3600,0,0,-34),'Cen A':(201.37,-43.02,3800,0,0,547),'M74':(24.17,15.78,9800,0,0,657),'M77':(40.67,-.01,10100,0,0,1137),'NGC 1399 Fornax':(54.62,-35.45,19900,0,0,1425),'NGC 1275 Perseus':(49.95,41.51,72000,0,0,5264),'M87 Virgo':(187.7,12.39,16500,0,0,1284)}
D=np.arange(20,1001,5.); T=np.geomspace(.003,13,1500)
def pred(g,D=D):
    """all (D, time, pm, speed) for which the radial velocity is 1600"""
    if g[2]==0: gx=gv=np.zeros(3)
    else:
        gx,gv=xv(*g)
        if g[3]==0 and g[4]==0: # unknown proper motion: take motion along the line of sight only
            q=gx/np.linalg.norm(gx); gv=q*(gv@q)
    out=[]; top=-1e9
    for d in D:
        x=X0+d*r; w=(x-gx)[None]/T[:,None]/1.02271+gv[None]-v0; vr=w@r; top=max(top,vr.max()); f=vr-1600
        for i in np.where(np.sign(f[1:])!=np.sign(f[:-1]))[0]:
            t=T[i]-f[i]*(T[i+1]-T[i])/(f[i+1]-f[i]); ww=(x-gx)/t/1.02271; w1=ww+gv-v0; out.append((d,t*1000,w1@e/d/(e@e),w1@n/d/(n@n),np.linalg.norm(ww)))
    return np.array(out).reshape(-1,5),top
sel=lambda R:(R[:,0]>=235)&(R[:,0]<=730); K={}
print('best over 20-1000 kpc | best within 235-730 kpc (95% range of the page)')
for nme,g in G.items():
    R,top=pred(g)
    if not len(R): print('%-18s no path: 1,600 km/s away from us cannot be reached, highest possible %.0f km/s'%(nme,top)); continue
    d=R[:,2:4]-m; c=np.einsum('ij,jk,ik->i',d,iS,d); i=c.argmin(); k=sel(R); o='%-18s chi2 %7.1f D %4.0f t %5.0f Myr pm %+.2f %+.2f speed %5.0f'%(nme,c[i],*R[i]); K[nme]=R[k]
    if k.any(): j=np.where(k)[0][c[k].argmin()]; o+=' | chi2 %7.1f D %4.0f t %5.0f pm %+.2f %+.2f speed %5.0f'%(c[j],*R[j])
    print(o); 
    if nme in('M31','M33'): q=c<4; print('      D range with chi2<4: %.0f-%.0f kpc, speeds %.0f-%.0f km/s'%(R[q,0].min(),R[q,0].max(),R[q,4].min(),R[q,4].max()))
pa=np.radians(np.arange(0,360,1.)); refl=-(v0@e/(e@e)),-(v0@n/(n@n))
LG=['LMC','SMC','Sgr dwarf','Fornax dwarf','M31','M33','M32','NGC 205','IC 1613','NGC 6822','IC 10']
def rate(names,lim,rng=np.random.default_rng(2)):
    h=0; N=0
    for a in pa:
        for _ in range(6):
            p=.924*np.array([np.sin(a),np.cos(a)])+rng.multivariate_normal([0,0],S); b=min((np.einsum('ij,jk,ik->i',K[k][:,2:4]-p,iS,K[k][:,2:4]-p).min() for k in names if k in K and len(K[k])),default=99); h+=b<=lim; N+=1
    return h/N
print('chance for a random direction of the same motion, chi2 as good as 1.8: M31 %.3f, M31 or M33 %.3f, any of %d Local Group galaxies or the centre %.3f'%(rate(['M31'],1.8),rate(['M31','M33'],1.8),len(LG),rate(LG+['Galactic Centre'],1.8)))
