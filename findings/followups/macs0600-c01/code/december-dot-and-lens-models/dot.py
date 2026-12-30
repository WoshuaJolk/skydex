"""dot.py: is the dot of 3 December 2026 the explosion or the older dot? Own measurement in the same filter (F210M, 29 November 2025 and 3 December 2026). Run cut.py first (it loads the pieces of the public pictures into data/). Pictures laid on each other by compact objects; place of the dot; direct difference; two star images at fixed places."""
import numpy as np,math,warnings; warnings.filterwarnings('ignore')
from astropy.io import fits; from astropy.wcs import WCS
C0=(90.0340448,-20.1358); cd=math.cos(math.radians(C0[1])); SN=((C0[0]-90.035729)*3600*cd,(-20.149158-C0[1])*3600)   # the page's place, in arcsec west and north of the main galaxy
def load(b,d):
    a=np.load(f'data/{b}_{d}.npy').astype(float); w=WCS(fits.Header.fromtextfile(f'data/{b}_{d}.hdr')); a[a==0]=np.nan; return a,w,math.sqrt(abs(np.linalg.det(w.pixel_scale_matrix)))*3600
def pix(w,x,y): return [np.atleast_1d(v) for v in w.all_world2pix(C0[0]-np.asarray(x)/3600/cd,C0[1]+np.asarray(y)/3600,0)]
from scipy.optimize import least_squares; from scipy.ndimage import map_coordinates,maximum_filter,gaussian_filter
S=.02                                                       # step of the common grid in arcsec
def cut(b,d,x,y,h=.5,dx=0,dy=0):
    "brightness per square arcsec on a grid around (x,y); axes: x to the west, y to the north; nan where there is no data"
    a,w,s=P[b,d]; g=np.arange(-h,h+S/2,S); X,Y=np.meshgrid(x+dx+g,y+dy+g); q0=pix(w,[x+dx,x+dx+.1,x+dx],[y+dy,y+dy,y+dy+.1]); A=[[(q0[k][1]-q0[k][0])/.1,(q0[k][2]-q0[k][0])/.1] for k in(0,1)]; DX,DY=(X-x-dx).ravel(),(Y-y-dy).ravel(); u=q0[0][0]+A[0][0]*DX+A[0][1]*DY; v=q0[1][0]+A[1][0]*DX+A[1][1]*DY; i,j=np.round(u).astype(int),np.round(v).astype(int); ok=(i>1)&(j>1)&(i<a.shape[1]-2)&(j<a.shape[0]-2); z=np.full(u.shape,np.nan); z[ok]=local(a,v[ok],u[ok]) if ok.any() else 0; q=np.zeros(u.shape,bool); q[ok]=np.isfinite(a[j[ok],i[ok]]); z[~q]=np.nan; return z.reshape(X.shape)/s/s
def local(a,v,u):
    "cubic interpolation in a small window only"
    j0,i0=max(int(v.min())-12,0),max(int(u.min())-12,0); c=np.nan_to_num(a[j0:int(v.max())+13,i0:int(u.max())+13]); return map_coordinates(c,[v-j0,u-i0],order=3)
def centroid(z,g,r=.12):
    "Gaussian fit on a flat ground; returns dx, dy, flux, width"
    X,Y=np.meshgrid(g,g); k=np.isfinite(z)&(np.hypot(X,Y)<r*2); f=lambda p:(p[0]*np.exp(-((X-p[1])**2+(Y-p[2])**2)/2/p[3]**2)+p[4]-z)[k]; Q=gaussian_filter(np.where(k,z,np.nanmedian(z)),2); Q[np.hypot(X,Y)>r]=-1e9; j,i=np.unravel_index(Q.argmax(),Q.shape); p=least_squares(f,[np.nanmax(z[np.hypot(X,Y)<r]),X[j,i],Y[j,i],.04,np.nanmedian(z)],x_scale=[abs(np.nanmax(z))+1e-9,.02,.02,.01,abs(np.nanmax(z))/10+1e-9]).x; return p[1],p[2],p[0]*2*np.pi*p[3]**2,abs(p[3])
E=[('f200w','2024-01'),('f200w','2025-11'),('f200w','2026-01'),('f210m','2025-11'),('f210m','2026-12')]; P={e:load(*e) for e in E}; g=np.arange(-.5,.5+S/2,S)
if __name__=='__main__':
    # 1. compact objects within 12 arcsec that every picture holds
    a,w,sc=P['f200w','2026-01']; u0,v0=pix(w,*SN); z=gaussian_filter(np.nan_to_num(a),1.2); m=(z==maximum_filter(z,9)); jj,ii=np.nonzero(m); k=np.hypot(ii-u0,jj-v0)*sc<14; jj,ii=jj[k],ii[k]; q=np.argsort(-z[jj,ii])[:260]; ra,de=w.all_pix2world(ii[q],jj[q],0)
    X=(C0[0]-ra)*3600*cd; Y=(de-C0[1])*3600; T=[]
    for x,y in zip(X,Y):
        if np.hypot(x-SN[0],y-SN[1])<.4: continue
        r=[]
        for e in E:
            c=cut(*e,x,y,h=.3); gg=np.arange(-.3,.3+S/2,S)
            if not np.isfinite(c).all(): break
            dx,dy,f,wd=centroid(c-np.nanmedian(c),gg); r.append((dx,dy,f,wd))
        else:
            r=np.array(r)
            if (r[:,2]>15).all() and (r[:,3]<.075).all() and (np.hypot(r[:,0],r[:,1])<.12).all(): T.append((x,y,r))
    print('compact objects in all pictures:',len(T)); R=np.array([t[2] for t in T]); OFF={}
    for n,e in enumerate(E):
        d=R[:,n,:2]-R[:,2,:2]; md=np.median(d,0); sg=1.48*np.median(abs(d-md),0); OFF[e]=md; print(e,'offset west %.4f north %.4f scatter %.4f %.4f | flux against F200W Jan 2026: %.2f'%(*md,*sg,np.median(R[:,n,2]/R[:,2,2])))
    # 2. the explosion itself: F200W January 2026 minus the two older pictures
    C={e:cut(*e,*SN,dx=OFF[e][0],dy=OFF[e][1]) for e in E}
    for o in('2024-01','2025-11'): dx,dy,f,wd=centroid(C['f200w','2026-01']-C['f200w',o],g); print('explosion, against',o,': west %.3f north %.3f of the page place, %.0f nJy, width %.3f'%(dx,dy,f,wd)); sn=(dx,dy) if o=='2024-01' else sn
    old=centroid(C['f200w','2024-01'],g); print('older dot, F200W January 2024: west %.3f north %.3f of the explosion, %.0f nJy, width %.3f'%(old[0]-sn[0],old[1]-sn[1],old[2],old[3]))
    for e in(('f200w','2025-11'),('f210m','2025-11'),('f210m','2026-12')): c=centroid(C[e],g); print('dot in',e,': west %.3f north %.3f of the explosion, %.0f nJy, width %.3f'%(c[0]-sn[0],c[1]-sn[1],c[2],c[3]))
    np.savez('dot.npz',sn=sn,old=old[:2],g=g,**{'_'.join(e):C[e] for e in E},**{'off_'+'_'.join(e):OFF[e] for e in E},stars=np.array([(t[0],t[1]) for t in T]))
