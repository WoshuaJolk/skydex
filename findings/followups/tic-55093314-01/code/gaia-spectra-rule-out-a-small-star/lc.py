"""One TESS sector per star: box depth and mid time, corrected to the star's own barycentric time"""
import numpy as np,glob,json
from astropy.io import fits
from astropy.wcs import WCS
from scipy.optimize import least_squares
from multiprocessing import Pool
from bary import shift
def one(a):
    n,ra,de,P,T0,dep,dur=a;f=fits.open(glob.glob(f'tc/{n}/*.fits')[0]);h=f[1].data;b,k=shift(f,ra,de);t=np.array(h['TIME'],float)+b;F=np.array(h['FLUX'],float);g=k&(h['QUALITY']==0)&np.isfinite(F).all((1,2));t,F=t[g],F[g]
    x,y=WCS(f[2].header).all_world2pix(ra,de,0);yy,xx=np.indices(F.shape[1:]);r=np.hypot(xx-x,yy-y);o=[]
    m=np.median(F,0);sk=(m<=np.percentile(m,25));fl=(F*np.clip(1.5+.5-r,0,1)).sum((1,2))-np.median(F[:,sk],1)*np.clip(1.5+.5-r,0,1).sum()
    fl/=np.median(fl);c=np.round((t-T0)/P);hr=(t-T0-c*P)*24;Q=[];s=1.48*np.median(abs(np.diff(fl)))/2**.5
    for e in np.unique(c):
        i=(c==e)&(abs(hr)<8)
        if (i&(abs(hr)<dur/2)).sum()<.6*dur*18 or (i&(hr<-dur/2-1)).sum()<25 or (i&(hr>dur/2+1)).sum()<25:continue
        Q.append((e,hr[i],fl[i]))
    def mod(h,p,d,D):   # trapezoid, 0.45 h edges
        return -D*np.clip((d/2-abs(h-p)+.22)/.45,0,1)
    def res(q,use):
        R=[]
        for e,h,y in use:
            z=y-mod(h,q[0],q[1],q[2]);A=np.vander(h/8,3);R.append((z-A@np.linalg.lstsq(A,z,rcond=None)[0])/s)
        return np.concatenate(R)
    def ft(U):
        G=least_squares(res,[0,dur,dep],args=(U,),diff_step=.01,x_scale=[.1,.3,.003],loss='soft_l1',f_scale=2.5);C=np.linalg.inv(G.jac.T@G.jac);return G.x,C.diagonal()**.5
    q,e=ft(Q);out=['TIC %s: %d dips, scatter %.4f per 200 s image; depth in this 1.5-pixel aperture %.1f +- %.1f ppt, length %.2f h, mid time off the entry clock by %.1f +- %.1f min'%(n,len(Q),s,q[2]*1000,e[2]*1000,q[1],q[0]*60,e[0]*60)]
    for u in Q:
        w,v=ft([u]);out.append('   dip %d: depth %.1f +- %.1f, %.1f +- %.1f min'%(u[0],w[2]*1000,v[2]*1000,w[0]*60,v[0]*60))
    H=np.concatenate([u[1] for u in Q]);Y=np.concatenate([u[2]-(np.vander(u[1]/8,3)@np.linalg.lstsq(np.vander(u[1]/8,3),u[2]-mod(u[1],*q),rcond=None)[0])+1 for u in Q]);B=np.arange(-6,6.01,.25);bb=[(round(float(z+.125),3),round(float(np.median(Y[(H>=z)&(H<z+.25)])),5)) for z in B if ((H>=z)&(H<z+.25)).sum()>3];return out,n,bb
if __name__=='__main__':
    with Pool(3) as p:R=p.map(one,[('55093314',161.650137,-11.159125,6.758549,3726.7374,.026,2.4),('339908175',279.92551,-47.236126,6.174752,3227.0604,.0177,2.8),('405406938',329.100954,1.411139,4.095993,3538.6377,.0131,2.4)],1)
    for r in R:print('\n'.join(r[0]))
    json.dump({r[1]:r[2] for r in R},open('fold.json','w'))
