"""Line patterns of solved binaries (their own Gaia spectra, both stars moving), as templates -> templ.npz.txt"""
import numpy as np,spec2
def load(f,P,T0):
    Z=np.load(f);spec2.P,spec2.T0=P,T0;spec2.T=Z['T'];F,E=Z['F']-1,Z['E'];spec2.OK=np.isfinite(F)&np.isfinite(E)&(E>0)&spec2.m;spec2.W=np.where(spec2.OK,1/np.where(spec2.OK,E,1)**2,0);spec2.Y=np.where(spec2.OK,F,0)
out={}
for nm,f,P,T0,Z0 in(('g','g/spec.npz',30.092025,3656.94389,[49.52,55.84,.5435,102.01,33.95,.28]),('d','d/spec.npz',12.3304462,3196.10163,[67.7,67.2,.424,31.3,7.,.5]),('e','e/spec.npz',8.1443231,3382.25149,[66.,60.2,.152,5.,-61.9,.45])):
    load(f,P,T0);b=None
    for SG in(1,-1):
        for sw in(0,1):
            for dw in(0,180):
                p=np.array(Z0);p[3]=np.radians(p[3]+dw)
                if sw:p[5]=1-p[5]
                spec2.SG=SG;c,s,S=spec2.like(p,out=True)
                if b is None or c<b[0]:b=(c,s,SG,sw,dw)
    n=spec2.OK.sum();print(nm,'cost %.0f points %d'%(b[0],n),b[2:],'depth',b[1].min().round(2));out[nm]=b[1]
np.savetxt('templ.npz.txt',np.c_[spec2.gx,out['g'],out['d'],out['e']],fmt='%.9f %.4f %.4f %.4f',header='ln(wavelength in nm)  TIC 33065877  TIC 358108126  TIC 298165601')
