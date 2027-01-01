"""Forced PSF photometry of J1621 and like stars in SPHEREx cutouts; neighbours from Legacy Surveys positions are fitted together."""
import glob,os,sys,numpy as np,pandas as pd,warnings; warnings.simplefilter('ignore')
import psutil; psutil.Process().nice(psutil.BELOW_NORMAL_PRIORITY_CLASS)
from astropy.io import fits
from astropy.wcs import WCS
from astropy import log; log.setLevel('ERROR')
from scipy.ndimage import map_coordinates
from scipy.interpolate import RegularGridInterpolator as RGI
from concurrent.futures import ProcessPoolExecutor
O=os.environ.get('DATA','data')+'/'; RA,DE=245.28999663,39.77571934; cd=np.cos(np.radians(DE))
BAD=sum(1<<b for b in(0,1,2,6,7,9,10,11,15,17,19,20,22,23,24,25,26,27,28))
C=pd.read_csv(O+'legacy/nb.csv'); C['sep']=np.hypot((C.ra-RA)*cd,C.dec-DE)*3600; C['dx']=(C.ra-RA)*cd*3600; C['dy']=(C.dec-DE)*3600; C['b']=C[['mag_z','mag_w1']].min(axis=1)
C=C[C.b<20.3].sort_values('sep').reset_index(drop=True)
iso=lambda i:(10**(-.4*C.b[np.hypot(C.dx-C.dx[i],C.dy-C.dy[i])<14])).sum()/10**(-.4*C.b[i])
T=[0]+[i for i in range(1,len(C)) if C.type[i]=='PSF' and abs(C.dx[i])<95 and abs(C.dy[i])<95 and 16.5<C.mag_w1[i]<19.3 and iso(i)<1.5]
def psf(e,o,x0,y0,n):
    c=(e.shape[0]-1)/2; yy,xx=np.mgrid[0:n,0:n]; return map_coordinates(e,[(c+o*(yy-y0)).ravel(),(c+o*(xx-x0)).ravel()],order=3,mode='constant').reshape(n,n)*o*o
def do(fn):
    out=[]
    try:
        h=fits.open(fn); hd=h['IMAGE'].header; I=h['IMAGE'].data.astype(float); V=h['VARIANCE'].data.astype(float); G=h['FLAGS'].data; w=WCS(hd); X,Y=w.all_world2pix(C.ra,C.dec,0); W=h['WCS-WAVE'].data; ax=(W['Y'][0].astype(float),W['X'][0].astype(float)); lam=RGI(ax,W['VALUES'][0][...,0],bounds_error=False); dl=RGI(ax,W['VALUES'][0][...,1],bounds_error=False); e=h['EPSF'].data; o=h['EPSF'].header['OVSMPX']
        for t in T:
            x,y=X[t],Y[t]; i,j=int(round(x)),int(round(y)); r=3
            if i-r<0 or j-r<0 or i+r>=I.shape[1] or j+r>=I.shape[0]: continue
            xa,ya=x+1-hd['CRPIX1A'],y+1-hd['CRPIX2A']; E=e['EPSF'][np.argmin((e['XCENTER']-xa)**2+(e['YCENTER']-ya)**2)]; n=2*r+1
            s=(slice(j-r,j+r+1),slice(i-r,i+r+1)); im,v=I[s],V[s]; g=((G[s]&BAD)==0)&np.isfinite(im)&(v>0); yy,xx=np.mgrid[0:n,0:n]
            if (g&(np.hypot(xx-x+i-r,yy-y+j-r)<1.5)).sum()<6: continue
            K=[k for k in np.where((abs(X-i)<r+2.5)&(abs(Y-j)<r+2.5))[0] if k!=t]
            M=[psf(E,o,x-i+r,y-j+r,n)]; B=[]
            for k in K:
                q=psf(E,o,X[k]-i+r,Y[k]-j+r,n)
                if q[g].sum()<.15: continue
                # neighbours >1 pixel away and bright enough: free; the rest: tied to z/W1 flux through one common scale
                if C.b[k]<19.6 and np.hypot(X[k]-x,Y[k]-y)>1: M.append(q)
                else: B.append(q*10**(-.4*(C.b[k]-19)))
            if B: M.append(sum(B))
            M+=[np.ones((n,n)),(xx-r)/n,(yy-r)/n]
            A=np.array([m[g] for m in M]).T/np.sqrt(v[g])[:,None]; b=im[g]/np.sqrt(v[g]); cov=np.linalg.pinv(A.T@A); p=cov@(A.T@b)
            q=w.all_pix2world([[x,y],[x+1,y],[x,y+1]],0); cc=np.cos(np.radians(q[0,1])); om=abs((q[1,0]-q[0,0])*cc*(q[2,1]-q[0,1])-(q[2,0]-q[0,0])*cc*(q[1,1]-q[0,1]))*(np.pi/180)**2*1e12
            out.append((os.path.basename(fn),hd['MJD-AVG'],hd['DETECTOR'],t,float(lam((ya+1,xa+1))),float(dl((ya+1,xa+1))),p[0]*om,cov[0,0]**.5*om,((b-A@p)**2).sum()/max(1,len(b)-A.shape[1])))
    except Exception as x: print(fn,repr(x)[:120])
    return out
if __name__=='__main__':
    print(C.loc[T,['ra','dec','sep','type','mag_g','mag_r','mag_z','mag_w1','mag_w2']].to_string()); print('neighbours',C[C.sep<20][['sep','type','mag_r','mag_z','mag_w1','b']].to_string())
    f=sorted(glob.glob(O+'spx/cut/*_cut.fits'))
    k,n=int(sys.argv[1]),int(sys.argv[2]); R=[r for x in map(do,f[k::n]) for r in x]
    d=pd.DataFrame(R,columns='file mjd det star lam dlam f e chi'.split()); d.to_csv(O+'spx/phot_%d.csv'%k,index=False); print(len(f),d.groupby('star').size().to_dict())
    q=d[d.star==0]; q=q[np.isfinite(q.f)]; q=q.assign(snr=q.f/q.e); print(q.groupby('det').agg(n=('f','size'),snr=('snr','median'),chi=('chi','median'),f=('f','median')))
