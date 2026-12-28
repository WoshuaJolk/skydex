"""Light of other stars inside the aperture: the light lost in the main eclipse has the star's own profile; scale it to the star's core"""
from lc import *
def prof(s,n):
    f=fits.open(glob.glob(f'tcm/s{s}/*.fits')[0]);h=f[1].data;x,y=WCS(f[2].header).all_world2pix(RA,DE,0);t=np.array(h['TIME'],float);F=np.array(h['FLUX'],float);g=(h['QUALITY']==0)&np.isfinite(F).all((1,2));t,F=t[g],F[g];d=(t-TM-n*P)*24;yy,xx=np.indices(F.shape[1:]);r=np.hypot(xx-x,yy-y)
    o=np.median(F[(abs(d)>5)&(abs(d)<14)],0);D=o-np.median(F[abs(d)<.6],0);D-=np.median(D[r>4]);m=o[r>3.5];sky=np.median(m[m<np.percentile(m,35)]);return o-sky,D,r,xx-x,yy-y
def frac(s,n,rad):
    o,D,r,X,Y=prof(s,n);R=[]
    for core in(1.3,1.7,2.1):
        for tilt in(0,1):
            k=r<core;A=[D[k],np.ones(k.sum())]+([X[k],Y[k]] if tilt and k.sum()>7 else []);c=np.linalg.lstsq(np.array(A).T,o[k],rcond=None)[0];a=np.clip(rad+.5-r,0,1);R.append((1/c[0],1-c[0]*(D*a).sum()/(o*a).sum()))
    return np.array(R)
if __name__=='__main__':
    for s,n in((47,0),(56,1),(74,3),(83,4)):
        for rad in(1.,1.6,2.6):R=frac(s,n,rad);print('S%d'%s,'ap',rad,'true depth',R[:,0].round(4),'other light',R[:,1].round(3))
