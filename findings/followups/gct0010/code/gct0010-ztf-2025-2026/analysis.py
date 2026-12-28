from solar import *
from scipy.optimize import least_squares
from pathlib import Path
import os,json
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import map_coordinates,spline_filter
from scipy.spatial import cKDTree
mu=gmasses.sum()
def ref():
 d=pd.read_csv('gct.csv')
 return d.drop(columns=['res_e','res_n'])
def elements(z):
    p=z[:3];v=z[3:]
    R=np.linalg.norm(p);vv=np.dot(v,v);ang=np.cross(p,v)
    evec=np.cross(v,ang)/mu-p/R
    a=1./(2./R-vv/mu);e=np.linalg.norm(evec)
    q=(ang@ang)/(mu*(1.+e))
    inc=np.rad2deg(np.arccos(np.clip(ang@np.array([0,-.397777156,.917482062])/np.linalg.norm(ang),-1,1)))
    return R,a,e,q,inc,np.sqrt(vv*R/(2.*mu))
def project(x,T,C,p):
    p=p.copy()
    t,ob,_,ok=sky(p.mjd.values,['W84']*len(p));assert ok.all()
    m=Motion(T,t,ob,step=3.)
    pos=m.path(x)
    pra,pde=ang(pos)
    b,e,n=axes(pra,pde)
    vec=np.linalg.cholesky(C).T
    offset=np.stack([.5*(m.path(x+v)-m.path(x-v)) for v in vec],axis=1)*sec
    cov=offset@np.stack([e,n],axis=-1);cov=np.swapaxes(cov,1,2)@cov
    p['pra']=pra;p['pde']=pde;p['major']=np.sqrt(np.linalg.eigvalsh(cov)[:,1]);p['minor']=np.sqrt(np.linalg.eigvalsh(cov)[:,0]);p['var_e']=cov[:,0,0];p['var_n']=cov[:,1,1];p['covar']=cov[:,0,1]
    p['sep']=norm(pos-axes(p.ra.values,p.dec.values)[0])*180/np.pi
    return p
def load(n):
 v=np.load(str(n)+'.npz');return v['x'],float(v['T']),v['C']
def fit(d,z,T,label=None):
 t,ob,_,ok=sky(d.mjd.values,['W84']*len(d));assert ok.all()
 m=Motion(T,t,ob,step=2.)
 u,e,n=axes(d.ra.values,d.dec.values)
 sig=d.sigma.to_numpy()
 def resid(x):
  o=m.path(x)-u
  return np.stack([(o*e).sum(1),(o*n).sum(1)],1).ravel()*sec/sig.repeat(2)
 h=np.array([1.e-5]*3+[1.e-7]*3)
 def jac(x):
  return np.stack([(resid(x+v)-resid(x-v))/(2*dv) for v,dv in zip(np.diag(h),h)],1)
 opt=least_squares(resid,z,jac=jac,x_scale='jac',max_nfev=150,xtol=1e-13)
 x=opt.x
 C=np.linalg.inv(opt.jac.T@opt.jac)
 r=opt.fun.reshape(-1,2)*sig[:,None]
 if label:
  print(label,len(d),elements(x),'rms',round(np.sqrt(np.mean(r*r)),4),'chi2',round(opt.fun@opt.fun,2),2*len(d)-6)
  a=d.copy();a[['res_e','res_n']]=r;a.to_csv(str(label)+'.csv',index=False)
  np.savez(str(label)+'.npz',x=x,C=C,T=T)
 return x,T,C
def frame(r,folder=None):
 if folder is None:folder='replacements' if r.ref=='c4d_250730_014610' else 'measurements'
 return Path(folder)/(r.key+'-'+str(r.hdu)+'.npz')
def cent(r,k,shift=(0.,0.)):
 yy,xx=np.mgrid[-8:9,-8:9]
 base=np.rint(np.linalg.solve(k['jac'],shift)).astype(int)
 sy=k['images'][0][48+base[1]+yy,48+base[0]+xx]
 kf=spline_filter(k['kernel'])
 M=np.c_[np.ones(xx.size),xx.ravel(),yy.ravel()]
 def fun(v,full=False):
  u=map_coordinates(kf,[yy+11.-v[1],xx+11.-v[0]],order=3,prefilter=False)
  a=np.c_[M,u.ravel()]
  beta=np.linalg.lstsq(a,sy.ravel(),rcond=None)[0]
  if full:return beta[-1]
  return (sy.ravel()-a@beta)/k['std'][0]
 opt=least_squares(fun,[0.,0.],bounds=(-3.5,3.5),diff_step=1.e-4)
 flux=fun(opt.x,True)
 mag=json.loads(str(k['meta']))['magzero']-2.5*np.log10(max(flux,1))
 xy=base+opt.x; east,north=k['jac']@xy
 ra=r.pra+east/3600/np.cos(np.deg2rad(r.pde));dec=r.pde+north/3600
 s=flux/k['std'][1]
 return dict(key=r.key,hdu=r.hdu,mjd=r.mjd,date=r.date,test=r.test,band=r.band,x=xy[0]+k['xy'][0],y=xy[1]+k['xy'][1],ra=ra,dec=dec,east=east,north=north,flux=flux,snr=s,mag=mag,limit=max(abs(opt.x))>3.48,sigma=np.hypot(.08,.75/max(s,1)))
def path(r):
    return Path("cache") / (r.key + "-" + str(r.hdu) + ".fits")


def tie(r, ga):
    from astropy.time import Time
    from scipy.spatial import cKDTree
    import sep

    file = path(r)
    with fits.open(file) as f:
        w = WCS(f[1].header)
        x0, y0 = max(0, int(r.x) - 535), max(0, int(r.y) - 535)
        z = f[1].data[y0 : int(r.y) + 536, x0 : int(r.x) + 536].astype("f4")
    z[~np.isfinite(z)] = 0
    bg = sep.Background(z)
    bg.subfrom(z)
    d = sep.extract(z, 6.0, err=bg.globalrms, minarea=5)
    xy = np.c_[d["x"], d["y"]]
    m = (
        (d["flag"] == 0)
        & (d["peak"] < 34000)
        & (d["peak"] > bg.globalrms * 18)
        & (d["b"] > 1.0)
        & (d["b"] > 0.65 * d["a"])
    )
    near = cKDTree(xy).query(xy, k=2)[0][:, 1]
    m &= near > 11
    pixel = xy[m] + [x0, y0]
    sc = np.array([3600.0 * np.cos(np.radians(r.dec)), 3600.0])
    pos = (w.all_pix2world(pixel, 0) - [r.ra, r.dec]) * sc
    g = ga[(abs(ga.dec - r.dec) < 0.037) & (abs(ga.ra - r.ra) < 0.042)]
    u, e, n = axes(g.ra.values, g.dec.values)
    vec = np.array([r.ox, r.oy, r.oz])
    para = (
        g.parallax.clip(lower=0).fillna(0.0).values[:, None] * np.c_[e @ vec, n @ vec]
    )
    gpos = (g[["ra", "dec"]].values - [r.ra, r.dec]) * sc + (
        (Time(r.mjd, format="mjd").jyear - 2016.0) * g[["pmra", "pmdec"]].values - para
    ) / 1000.0
    dist, idx = cKDTree(gpos).query(pos)
    delta = pos - gpos[idx]
    ok = dist < 0.6
    for hi in [0.22, 0.13, 0.085]:
        center = np.median(delta[ok], axis=0)
        ok = np.linalg.norm(delta - center, axis=1) < hi
    return [
        r.key,
        len(pixel),
        ok.sum(),
        *np.median(delta[ok], axis=0),
        *np.std(delta[ok], axis=0),
    ]
