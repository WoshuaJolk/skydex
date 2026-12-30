# eclipse times per TESS sector, own light curves, clock corrected for the star's own place
import zipfile,glob,io,sys,json
import numpy as np
from astropy.io import fits
from astropy.time import Time
from astropy.coordinates import SkyCoord,EarthLocation
import astropy.units as u
from scipy.optimize import least_squares
P0,T0=1.147471,3155.554
star=SkyCoord(338.521791*u.deg,-32.142176*u.deg); loc=EarthLocation.from_geocentric(0*u.m,0*u.m,0*u.m)
def lc(s,ap=2.6):
    b=open(f'tc/{s}.zip','rb').read(); z=zipfile.ZipFile(io.BytesIO(b)); d=fits.open(io.BytesIO(z.read(z.namelist()[0])))[1].data
    F=d['FLUX'].astype(float); t=d['TIME']; q=d['QUALITY']; ok=np.isfinite(t)&(np.nanmax(F.reshape(len(F),-1),1)>0)&((q&~(1<<9)&0b1010111111)==0)
    raw=t-d['TIMECORR']; T=Time(raw[ok]+2457000,format='jd',scale='tdb'); own=raw[ok]+T.light_travel_time(star,'barycentric',location=loc).to_value('jd')
    F=F[ok]; med=np.nanmedian(F,0); yy,xx=np.mgrid[:13,:13]; r=np.hypot(yy-6,xx-6); bg=np.nanmedian(F[:,r>5.5],1)
    f=np.nansum(np.where(r<=ap,F,0),(1,2))-bg*(r<=ap).sum(); f/=np.nanmedian(f)
    g=np.isfinite(f)&(bg<np.nanmedian(bg)+6*1.48*np.nanmedian(abs(bg-np.nanmedian(bg)))+50)
    return own[g],f[g],np.median((own-t[ok])*86400)
def shape(x,w,n,cad):
    k=np.linspace(-.5,.5,5)*cad; return np.mean([np.exp(-.5*abs((x+a)/w)**n) for a in k],0)
def ecl(t,f,which,w,n,cad,H=.16,deg=2):
    out=[]; ep=np.arange(np.floor((t[0]-T0)/P0)-1,np.ceil((t[-1]-T0)/P0)+1)+which*.5
    for E in ep:
        c=T0+E*P0; m=abs(t-c)<H
        if m.sum()<.75*2*H/cad or (t[m]<c-.08).sum()<2 or (t[m]>c+.08).sum()<2: continue
        x,y=t[m]-c,f[m]; k=np.ones(len(x),bool)
        def r(p,full=False):
            A=np.c_[shape(x-p[0],w,n,cad),np.vander(x/H,deg+1)]; q=np.linalg.lstsq(A[k],y[k],rcond=None)[0]; z=y-A@q
            return (z,-q[0]) if full else z[k]*1e4
        for _ in range(3):
            b=min((least_squares(r,[s],x_scale=.01) for s in(-.01,0,.01)),key=lambda v:v.cost); z,dep=r(b.x,True); s=1.48*np.median(abs(z[k])); k=abs(z)<4*s
        J=b.jac[:,0]; err=np.sqrt(2*b.cost/max(k.sum()-5,1)/(J@J)); out.append((E,b.x[0],err,dep,z.std()))
    return np.array(out)
if __name__=='__main__':
    L={}
    for s in (1,28,68,95,96,106): L[s]=lc(s); print(s,len(L[s][0]),'clock change %.0f s'%L[s][2],'span %.1f %.1f'%(L[s][0][0],L[s][0][-1]),flush=True)
    import pickle; pickle.dump(L,open('L.pkl','wb'))
    # shape from the 200-s sectors
    best=None
    for w in (.018,.022,.026,.03,.035):
        for n in (1.5,2,2.5,3):
            c=0
            for s in (68,106):
                for wh in (0,1):
                    o=ecl(*L[s][:2],wh,w,n,.00231); c+=(o[:,4]**2).sum()
            if best is None or c<best[0]: best=(c,w,n)
    print('shape',best); _,w,n=best
    res=[]
    for s in L:
        cad={1:.02083,28:.00694}.get(s,.00231)
        for wh in (0,1):
            o=ecl(*L[s][:2],wh,w,n,cad); md=np.median(o[:,1]); g=abs(o[:,1]-md)<4*1.48*np.median(abs(o[:,1]-md))+1e-9; o=o[g]
            W=1/(o[:,2]**2); m=(W*o[:,1]).sum()/W.sum(); e=max(W.sum()**-.5,np.sqrt((W*(o[:,1]-m)**2).sum()/W.sum()/(len(o)-1))); e2=o[:,1].std(ddof=1)/np.sqrt(len(o))
            E=(W*o[:,0]).sum()/W.sum(); res.append(dict(sector=s,which=wh,n=len(o),E=E,oc_min=m*1440,err=max(e,0)*1440,depth=np.median(o[:,3])*100,t=T0+E*P0)); print({k:(round(v,3)) for k,v in res[-1].items()},flush=True)
    json.dump(res,open('etv.json','w'),default=float,indent=1)
