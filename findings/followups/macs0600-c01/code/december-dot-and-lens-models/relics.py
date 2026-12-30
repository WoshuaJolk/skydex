"""relics.py: the two public RELICS models of this cluster (lenstool v1, glafic v3). Put their psi, x-arcsec-deflect and y-arcsec-deflect maps from archive.stsci.edu/missions/hlsp/relics/ into maps/ beside this file. M=load(name); images(M,ra,de,z) -> list of (dx,dy,mu,delay_years), x to the west in arcsec from the model's middle."""
import numpy as np
from astropy.io import fits
from astropy.cosmology import FlatLambdaCDM
C=FlatLambdaCDM(H0=70,Om0=.3); ZL=.43; AS=np.pi/180/3600
import os; D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'maps/hlsp_relics_model_model_rxc0600m20_')
def ratio(z): return float(C.angular_diameter_distance_z1z2(ZL,z)/C.angular_diameter_distance(z))
def load(n):
    f={'lenstool':'lenstool_v1_','glafic':'glafic_v3_'}[n]; g=lambda k:fits.getdata(D+f+k+'.fits').astype(float); h=fits.getheader(D+f+'psi.fits'); s=h['CDELT2']*3600
    psi=g('psi'); gy,gx=np.gradient(psi,s)   # x along columns = to the west
    ax,ay=g('x-arcsec-deflect'),g('y-arcsec-deflect')
    q=slice(200,-200); print(n,'pixel',round(s,3),'psi slope against x map',np.round(np.polyfit(ax[q,q].ravel()[::97],gx[q,q].ravel()[::97],1),3),'y',np.round(np.polyfit(ay[q,q].ravel()[::97],gy[q,q].ravel()[::97],1),3))
    n1=psi.shape[0]; x=(np.arange(n1)+1-h['CRPIX1'])*s; y=(np.arange(n1)+1-h['CRPIX2'])*s
    return dict(psi=psi,ax=gx,ay=gy,x=x,y=y,s=s,ra=h['CRVAL1'],de=h['CRVAL2'],name=n)
def xy(M,ra,de): return -(ra-M['ra'])*np.cos(np.radians(M['de']))*3600,(de-M['de'])*3600
def rade(M,x,y): return M['ra']-x/3600/np.cos(np.radians(M['de'])),M['de']+y/3600
def at(M,k,x,y):
    from scipy.ndimage import map_coordinates
    return map_coordinates(M[k],[np.atleast_1d((np.asarray(y)-M['y'][0])/M['s']),np.atleast_1d((np.asarray(x)-M['x'][0])/M['s'])],order=1)
def source(M,x,y,z): f=ratio(z); return x-f*at(M,'ax',x,y),y-f*at(M,'ay',x,y)
def jac(M,z):
    f=ratio(z); axy,axx=np.gradient(M['ax'],M['s']); ayy,ayx=np.gradient(M['ay'],M['s']); return (1-f*axx)*(1-f*ayy)-f*f*axy*ayx
def solve(M,bx,by,z):
    "all image places of a source place: triangles of the grid that hold it"
    f=ratio(z); X,Y=np.meshgrid(M['x'],M['y']); U=X-f*M['ax']-bx; V=Y-f*M['ay']-by; out=[]
    a=(U[:-1,:-1],V[:-1,:-1]); b=(U[:-1,1:],V[:-1,1:]); c=(U[1:,:-1],V[1:,:-1]); d=(U[1:,1:],V[1:,1:])
    cr=lambda p,q:p[0]*q[1]-p[1]*q[0]
    for t,(p,q,r) in enumerate(((a,b,c),(d,c,b))):
        s1,s2,s3=cr(p,q),cr(q,r),cr(r,p); T=s1+s2+s3; ok=((s1>=0)&(s2>=0)&(s3>=0))|((s1<=0)&(s2<=0)&(s3<=0)); j,i=np.nonzero(ok&(T!=0))
        for jj,ii in zip(j,i):
            w=np.array([s2[jj,ii],s3[jj,ii],s1[jj,ii]])/T[jj,ii]
            P=[(0,0),(1,0),(0,1)] if t==0 else [(1,1),(0,1),(1,0)]
            out.append((M['x'][ii]+M['s']*sum(w[k]*P[k][0] for k in range(3)),M['y'][jj]+M['s']*sum(w[k]*P[k][1] for k in range(3))))
    return out
def years(M,x,y,bx,by,z):
    f=ratio(z); T=.5*((x-bx)**2+(y-by)**2)-f*at(M,'psi',x,y); Dd=C.angular_diameter_distance(ZL).to('m').value; return float(T[0]*AS**2*(1+ZL)*Dd/f/2.99792458e8/3.15576e7)
def images(M,ra,de,z):
    x,y=xy(M,ra,de); bx,by=[float(v[0]) for v in source(M,x,y,z)]; J=dict(j=jac(M,z),x=M['x'],y=M['y'],s=M['s']); t0=years(M,x,y,bx,by,z); R=[]
    for u,v in solve(M,bx,by,z): R.append((u,v,1/float(at(J,'j',u,v)[0]),years(M,u,v,bx,by,z)-t0))
    return (x,y,bx,by),sorted(R,key=lambda r:r[3])
if __name__=='__main__':
    for n in('glafic','lenstool'):
        M=load(n)
        for z in(2.0,2.4,2.9,3.1): (x,y,bx,by),I=images(M,90.035729,-20.149158,z); print(n,'z',z,len(I),'images:',' ; '.join('west %.1f north %.1f from the place, times %.1f, %.2f years'%(a-x,b-y,mu,t) for a,b,mu,t in I if abs(mu)>.05),flush=True)
