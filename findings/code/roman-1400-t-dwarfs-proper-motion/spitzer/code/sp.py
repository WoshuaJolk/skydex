"""Forced photometry on the DeepDrill 3.6 and 4.5 micron mosaics, colors and verdicts. Rules: ../RULES.md"""
import os, numpy as np, pandas as pd
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import shift as ndshift, spline_filter
from scipy.spatial import cKDTree
HERE=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(HERE,'..','tables')
RAW=os.environ.get('SPITZER_RAW','raw')                 # folder with the mosaics and the VIDEO table (01_fetch.py)
PIX=0.600012; UJY=23.504431*PIX**2                      # MJy/sr per pixel -> microJy per pixel
F0={1:280.9e6,2:179.7e6}                                # Vega zero points, microJy
JOFF=1.192-0.916; JAV=0.916
LOCAL=os.environ.get('SPITZER_NOISE','local')=='local'   # amendment A1; 'region' repeats the first control run
E_MID=2013.4; HW=15; R_AP=12.2/PIX; R_IN=14.6/PIX; R_OUT=24.4/PIX; PH=42
CJ=[3.6779e-7,-2.7663e-5,8.1335e-4,-1.1351e-2,7.2989e-2,-1.7678e-1,1.8527e-1,1.8153e0]   # J-[4.5], type L0=0, T0=10
CC=[3.2520e-4,8.1897e-4,-2.6015e-2,2.6662e-2]                                         # [3.6]-[4.5]
SJ,SC=0.44,0.19
def track(t): return np.polyval(CJ,np.asarray(t)+10.),np.polyval(CC,np.asarray(t)+10.)
def ab2ujy(m): return 10**(-0.4*(m-23.9))
def flux_of(jab,t,dj=0.,dc=0.):
    "microJy at 3.6 and 4.5 of a T dwarf of type t and total J(AB); dj, dc: offsets from the average colors"
    a,c=track(t); m2=jab-JAV-(a+dj); m1=m2+c+dc
    return F0[1]*10**(-0.4*m1),F0[2]*10**(-0.4*m2)

def targets():
    "all sources, with the place in 2013.4"
    d=[]
    for f,k in (('candidates.csv','list'),('extra.csv','extra')):
        q=pd.read_csv(os.path.join(OUT,f)); q['kind']=k; d.append(q)
    q=pd.concat(d,ignore_index=True); dt=2026.95-E_MID
    q['ra']=q.ra_deg_2026_95-q.pm_ra_mas_yr*dt/3.6e6/np.cos(np.radians(q.dec_deg_2026_95)); q['dec']=q.dec_deg_2026_95-q.pm_dec_mas_yr*dt/3.6e6
    q=q[['name','kind','ra','dec','ra_deg_video','dec_deg_video','J_eso']]
    q.loc[len(q)]=['VIDEO 581947','slow',35.339238,-4.888534,35.339238,-4.888534,22.1763]
    q['j_ab']=q.J_eso-JOFF
    test=['J021738.26','J021837.24','J021952.33','J022138.82','J022415.78','J022505.71','J022730.12','VIDEO 5819']
    q['test']=q.name.str[:10].isin(test); assert q.test.sum()==8 and len(q)==30
    return q
T2=dict(name='SHELLQs J022144.40-053008.6',ra=35.435,dec=-5.502389)

class Mosaic:
    def __init__(s,ch):
        p=os.path.join(RAW,f'deepdrill_xmm_20may17_ch{ch}_mosaic')
        s.h=fits.open(p+'.fits',memmap=True); s.u=fits.open(p+'_unc.fits',memmap=True); s.w=WCS(s.h[0].header); s.ch=ch
    def cut(s,ra,dec,half):
        x,y=[int(round(float(v))) for v in s.w.all_world2pix(ra,dec,0)]
        ny,nx=s.h[0].shape; x0,x1,y0,y1=max(0,x-half),min(nx,x+half+1),max(0,y-half),min(ny,y+half+1)
        im=np.array(s.h[0].data[y0:y1,x0:x1],float)*UJY; un=np.array(s.u[0].data[y0:y1,x0:x1],float)*UJY
        bad=~np.isfinite(im)|~np.isfinite(un)|(un<=0); im[bad]=0; un[bad]=np.inf
        return im,un,x0,y0

def load_video(): return pd.read_pickle(os.path.join(RAW,'video.pkl'))

class Region:
    "12 x 12 arcmin around one place, both bands"
    def __init__(s,ra,dec,cat,mos,half=600):
        s.ra,s.dec=ra,dec
        q=cat[(abs(cat.RA2000-ra)<0.115)&(abs(cat.DEC2000-dec)<0.115)].reset_index(drop=True)
        # neighbor list; J position if it has one, otherwise the Ks-based one
        q=q[(q.KS_MAG_APER_2<24.5)|(q.J_MAG_APER_2<25)].reset_index(drop=True); s.cat=q
        s.b={}
        for ch in (1,2):
            im,un,x0,y0=mos[ch].cut(ra,dec,half); X,Y=mos[ch].w.all_world2pix(q.RA2000.values,q.DEC2000.values,0)
            b=dict(im=im,un=un,x0=x0,y0=y0,w=mos[ch].w,x=X-x0,y=Y-y0,dx=0.,dy=0.); s.b[ch]=b
        for ch in (1,2): s._psf(ch)
    def _psf(s,ch):
        b=s.b[ch]; q=s.cat; ny,nx=b['im'].shape
        jt=q.J_MAG_APER_2-JOFF
        c=(q.J_CLASS_STAR>0.95)&(q.J_FLAGS==0)&(jt>15.5)&(jt<19.0)&(b['x']>PH+3)&(b['x']<nx-PH-4)&(b['y']>PH+3)&(b['y']<ny-PH-4)
        idx=np.where(c)[0]; tr=cKDTree(np.c_[b['x'],b['y']]); keep=[]
        for i in idx:                                     # isolated: nothing within 8 arcsec brighter than star + 3 mag
            n=[k for k in tr.query_ball_point([b['x'][i],b['y'][i]],8/PIX) if k!=i]
            if len(n)==0 or np.nanmin(np.fmin(q.KS_MAG_APER_2.values[n],q.J_MAG_APER_2.values[n]))>jt[i]+3: keep.append(i)
        yy,xx=np.mgrid[-PH:PH+1,-PH:PH+1]; r=np.hypot(xx,yy); off=[]; st=[]
        for it in (0,1):
            for i in keep:
                xi,yi=b['x'][i]+b['dx']*it,b['y'][i]+b['dy']*it; ix,iy=int(round(xi)),int(round(yi))
                cu=b['im'][iy-PH:iy+PH+1,ix-PH:ix+PH+1]; sk=np.median(cu[(r>R_IN)&(r<R_OUT)]); cu=cu-sk
                if it==0:
                    w=(r<4); f=cu[w].sum(); 
                    if f>0: off.append(((cu*xx)[w].sum()/f+ix-xi,(cu*yy)[w].sum()/f+iy-yi))
                else:
                    p=ndshift(cu,(iy-yi,ix-xi),order=3); st.append(p/p[r<5].sum())
            if it==0: o=np.array(off); b['dx'],b['dy']=np.median(o,0); b['n_star']=len(o); b['frame_scatter']=float(np.median(np.abs(o-np.median(o,0)))*1.4826*PIX)
        st=np.array(st); good=np.isfinite(st).all((1,2)); st=st[good]; med=np.median(st,0)
        dev=np.array([np.abs(p-med)[r<8].sum() for p in st]); st=st[dev<np.median(dev)+3*1.4826*np.median(abs(dev-np.median(dev)))]
        p=np.median(st,0); p-=np.median(p[(r>R_IN)&(r<R_OUT)]); p/=p[r<=R_AP].sum(); b['psf']=p; b['pf']=spline_filter(p,order=3); b['n_psf']=len(st)
        b['fwhm']=2*PIX*np.sqrt((p>p.max()/2).sum()/np.pi)
    def xy(s,ch,ra,dec):
        b=s.b[ch]; x,y=b['w'].all_world2pix(ra,dec,0); return float(x)-b['x0'],float(y)-b['y0']
    def stamp(s,ch,x,y,ix,iy,h=HW):
        "PSF centered at x,y (frame shift added) on the stamp around ix,iy"
        b=s.b[ch]; x=x+b['dx']; y=y+b['dy']; jx,jy=int(round(x)),int(round(y))
        p=ndshift(b['pf'],(y-jy,x-jx),order=3,prefilter=False); o=np.zeros((2*h+1,2*h+1)); a,c=iy-h-(jy-PH),ix-h-(jx-PH)
        y0,x0=max(0,-a),max(0,-c); y1,x1=min(2*h+1,2*PH+1-a),min(2*h+1,2*PH+1-c)
        if y1>y0 and x1>x0: o[y0:y1,x0:x1]=p[y0+a:y1+a,x0+c:x1+c]
        return o
    def add(s,ch,ra,dec,flux):
        "returns a function that undoes the planting"
        b=s.b[ch]; x,y=s.xy(ch,ra,dec); ix,iy=int(round(x)),int(round(y)); h=PH-2
        sl=(slice(iy-h,iy+h+1),slice(ix-h,ix+h+1)); old=b['im'][sl].copy(); b['im'][sl]+=flux*s.stamp(ch,x,y,ix,iy,h)
        def undo(): b['im'][sl]=old
        return undo
    def measure(s,ch,ra,dec,self_id=None,own=0.8,skip=(),model=False):
        """flux at a place, microJy. VIDEO sources within own arcsec count as the source itself, the others are fitted as neighbors.
        returns fit flux, formal error, aperture flux"""
        b=s.b[ch]; x,y=s.xy(ch,ra,dec); ny,nx=b['im'].shape; ix,iy=int(round(x)),int(round(y))
        if not(PH<ix<nx-PH-1 and PH<iy<ny-PH-1): return np.nan,np.nan,np.nan
        d=np.hypot(b['x']-x,b['y']-y)*PIX; n=np.where((d<12)&(d>=own))[0]
        if self_id is not None: n=n[s.cat.ID.values[n]!=self_id]
        n=n[~np.isin(s.cat.ID.values[n],skip)] if len(skip) else n
        n=n[np.argsort(np.fmin(s.cat.KS_MAG_APER_2.values[n],s.cat.J_MAG_APER_2.values[n]))]; use=[]
        for k in n:                                       # neighbors closer than 0.8 arcsec to each other: keep the brighter
            if all(np.hypot(b['x'][k]-b['x'][m],b['y'][k]-b['y'][m])*PIX>0.8 for m in use): use.append(k)
        A=[s.stamp(ch,x,y,ix,iy).ravel()]+[s.stamp(ch,b['x'][k],b['y'][k],ix,iy).ravel() for k in use]+[np.ones((2*HW+1)**2)]
        A=np.array(A).T; sl=(slice(iy-HW,iy+HW+1),slice(ix-HW,ix+HW+1)); im=b['im'][sl]; w=1/b['un'][sl].ravel(); w=np.where(np.isfinite(w),w,0)
        w=np.minimum(w,np.median(w[w>0])*1.0) if (w>0).any() else w
        C=np.linalg.pinv((A*w[:,None]).T@(A*w[:,None])); c=C@((A*w[:,None]).T@(im.ravel()*w))
        if model:                                         # for pictures and neighbor lists
            nb=(A[:,1:-1]@c[1:-1]).reshape(im.shape) if len(use) else 0*im
            return dict(im=im-c[-1],nonb=im-c[-1]-nb,res=(im.ravel()-A@c).reshape(im.shape),ids=s.cat.ID.values[use],flux=c[1:-1])
        # method 2: aperture 1.8 arcsec after removing neighbors, sky ring 6 to 14 arcsec
        h=25; B=b['im'][iy-h:iy+h+1,ix-h:ix+h+1].copy()
        for k,f in zip(use,c[1:-1]): B-=f*s.stamp(ch,b['x'][k],b['y'][k],ix,iy,h)
        yy,xx=np.mgrid[-h:h+1,-h:h+1]; r=np.hypot(xx+ix-x-b['dx'],yy+iy-y-b['dy'])*PIX
        def ap(z): v=z[(r>6)&(r<14)]; sk=np.median(v[np.abs(v-np.median(v))<3*1.4826*np.median(np.abs(v-np.median(v)))+1e-12]); g=np.clip((1.8-r)/PIX+0.5,0,1); return ((z-sk)*g).sum()
        return c[0],np.sqrt(C[0,0]),ap(B)/ap(s.stamp(ch,x,y,ix,iy,h))
    def noise(s,rng,n=400,within=None):
        "blank places: scatter of the fit relative to its formal error, per band and method"
        P=s.blank(rng,n,within)
        for ch in (1,2):
            m=np.array([s.measure(ch,*p) for p in P]); m=m[np.isfinite(m).all(1)]; q=m[:,0]/m[:,1]; e=np.median(m[:,1])
            sc=lambda v:(np.percentile(v,84.13)-np.percentile(v,15.87))/2
            s.b[ch]['k1']=sc(q); s.b[ch]['k2']=sc(m[:,2]/m[:,1]); s.b[ch]['sig']=sc(m[:,0]); s.b[ch]['zero']=np.median(m[:,0]); s.b[ch]['zero2']=np.median(m[:,2])
        return P
    def blank(s,rng,n,within=None,gap=3.0):
        tr=cKDTree(np.c_[s.cat.RA2000*np.cos(np.radians(s.dec)),s.cat.DEC2000]); o=[]; w=within or 5.2/60
        while len(o)<n:
            r=s.ra+rng.uniform(-w,w)/np.cos(np.radians(s.dec)); d=s.dec+rng.uniform(-w,w)
            if tr.query([r*np.cos(np.radians(s.dec)),d])[0]*3600>gap: o.append((r,d))
        return o
    def both(s,ra,dec,**k):
        r={}
        for ch in (1,2):
            f,e,a=s.measure(ch,ra,dec,**k); b=s.b[ch]
            if LOCAL: f-=b['zero']; a-=b['zero2']           # amendment A1
            r.update({f'f{ch}':f,f's{ch}':np.hypot(e*b['k1'],0.03*f),f'a{ch}':a,f't{ch}':np.hypot(e*b['k2'],0.03*a)})
        return r

GT=np.linspace(4,8,41); GT2=np.linspace(2,8,61)
def chi2(jab,ej,f1,s1,f2,s2,types=GT):
    a,c=track(types); jv=jab-JAV
    def m(f,ch): return -2.5*np.log10(f/F0[ch])
    def grid(f,s,ch):
        "5 sigma: the measurement. Below: any flux from near zero to measured + 3 sigma, without a further error"
        if f/s>=5: return np.array([m(f,ch)]),1.0857*s/f
        return m(np.linspace(0.02,1,60)*(max(f,0)+3*s),ch),0.
    m1,e1=grid(f1,s1,1); m2,e2=grid(f2,s2,2)
    r1=(jv-m2)[None,:,None]-a[None,None,:]; r2=m1[:,None,None]-m2[None,:,None]-c[None,None,:]
    C=np.array([[SJ**2+ej**2+e2**2,e2**2],[e2**2,SC**2+e1**2+e2**2]]); I=np.linalg.inv(C)
    q=I[0,0]*r1**2+2*I[0,1]*r1*r2+I[1,1]*r2**2; k=np.unravel_index(np.argmin(q),q.shape); return float(q[k]),float(types[k[2]])
def verdict(jab,ej,f1,s1,f2,s2,types=GT):
    x,t=chi2(jab,ej,f1,s1,f2,s2,types); sn1,sn2=f1/s1,f2/s2
    c1=-2.5*np.log10(f1/F0[1])+2.5*np.log10(f2/F0[2]) if f1>0 and f2>0 else np.nan
    c2=23.9-2.5*np.log10(f1)-jab if f1>0 else np.nan
    v='fail' if x>11.83 else 'pass' if (sn1>=5 and sn2>=5 and c1>=0.5 and c2>=0.35) else 'undecided'
    return dict(verdict=v,chi2=x,best_type=t,sn1=sn1,sn2=sn2,c36_45=c1,m36_minus_j=c2)
