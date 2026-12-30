"""Raw SOAR/Goodman Halpha frames of 2011 Nov 6 and Nov 13 -> spectra of the white dwarf (and of a cool star on the same slit, Nov 13)."""
import glob,csv,sys,warnings,numpy as np; warnings.filterwarnings('ignore')
from astropy.io import fits
from astropy.time import Time
from astropy.coordinates import SkyCoord,EarthLocation
import astropy.units as u
from scipy.optimize import curve_fit
from scipy.ndimage import median_filter
C=299792.458
LAMP=[5875.621,5888.584,5912.085,5928.813,6032.127,6043.223,6052.723,6059.372,6105.635,6114.923,6145.441,6172.278,6243.120,6296.872,6307.657,6369.575,6384.717,6416.307,6483.082,6538.112,6604.853,6643.698,6684.293,6752.834,6766.612,6871.289,6937.664,6965.431,7030.251,7067.218]
def load(n):
    h=[x for x in fits.open(glob.glob(f'soar/{n}*')[0]) if x.data is not None][0]; d=np.squeeze(h.data).astype(float); return d-np.median(d[:,2060:]),h.header
g=lambda x,a,m,s,b:a*np.exp(-.5*((x-m)/s)**2)+b
def peak(y,x0,w=6):
    i=int(round(x0)); 
    if i<12 or i>2040: return None
    k=np.arange(i-w,min(i+w+1,2055)); i=k[y[k].argmax()]; k=np.arange(i-5,i+6)
    if k[0]<9 or k[-1]>2053: return None
    try: p,_=curve_fit(g,k,y[k],[y[i]-y[k].min(),i,1.6,y[k].min()])
    except Exception: return None
    return p if .8<abs(p[2])<3.2 and p[0]>12 and abs(p[1]-i)<2 else None
LOC=EarthLocation.from_geodetic(-70.7337*u.deg,-30.2379*u.deg,2738*u.m); star=SkyCoord(21.01858*u.deg,-42.67989*u.deg)
N6=[f'{i:04d}.LHS1243_R_1200.fits' for i in(132,133,134,138,139,140,144,145,146)]; L6=['0135.LHS1243_R','0136.LHS1243_R','0141.LHS1243_R','0142.LHS1243_R','0147.LHS1243_R','0148.LHS1243_R']
N13=['0365.LHS']+[f'0{i}.LHS1243_1200alpha_series' for i in range(366,393)]; L13=['0362.LHS','0363.LHS','0364.LHS','0393.LHS']
def scale(lamps,row,guess,shift=None):
    A={}
    Y=np.sum([np.median(load(n)[0][row-6:row+7],0) for n in lamps[:2]],0); co=np.array(guess,float); inv=lambda l,co:np.interp(l,np.polyval(co,np.arange(2071)),np.arange(2071))
    if shift is not None: co=np.polyfit(np.arange(2071),np.polyval(co,np.arange(2071)+shift),4)
    for w,dg in(((9,1),(6,2),(4,3),(3,4),(3,4),(3,4)) if shift is None else ((5,2),(4,3),(3,4),(3,4),(3,4))):
        X=[];L=[]
        for l in LAMP:
            q=peak(Y,inv(l,co),w)
            if q is not None: X.append(q[1]);L.append(l)
        X=np.array(X);L=np.array(L);k=np.ones(len(X),bool)
        for _ in range(8): co2=np.polyfit(X[k],L[k],dg); r=L-np.polyval(co2,X); s=max(1.4826*np.median(abs(r[k])),.015); k=abs(r)<3.5*s
        co=co2
    dr={}
    for n in lamps:
        y=np.median(load(n)[0][row-6:row+7],0); o=[q[1]-inv(l,co) for l in L[k] if (q:=peak(y,inv(l,co),4)) is not None and q[0]>25]; dr[Time(load(n)[1]['DATE-OBS']).jd]=np.median(o)
    return co,dr,(k.sum(),len(X),r[k].std())
def extract(d,row):
    rr=np.arange(row-14,row+15); xs=[];ys=[];ss=[]
    for x0 in range(100,2000,100):
        p=np.median(d[rr[0]:rr[-1]+1,x0:x0+100],1)
        try: q,_=curve_fit(g,rr,p,[p.max()-np.median(p),row,2,np.median(p)])
        except Exception: continue
        if q[0]>8 and .8<abs(q[2])<8: xs.append(x0+50);ys.append(q[1]);ss.append(abs(q[2]))
    tr=np.polyval(np.polyfit(xs,ys,2),np.arange(2071)); sg=np.median(ss); R=np.arange(d.shape[0])[:,None]-tr; b=(abs(R)>16)&(abs(R)<70)
    sky=np.array([np.mean(v[(v>np.percentile(v,3))&(v<np.percentile(v,97))]) for v in(d[b[:,j],j] for j in range(2071))])
    P=np.exp(-.5*(R/sg)**2)*(abs(R)<3*sg+1); P/=P.sum(0); S=d-sky; var=np.maximum(d,1)/2.6+4.; M=np.ones(d.shape,bool)
    for _ in range(4): w=M*P/var; f=(w*S).sum(0)/np.maximum((w*P).sum(0),1e-9); fs=median_filter(f,9); M=(S-P*fs<6*np.sqrt(var)+.3*abs(P*fs))|(P<.004)
    return f,np.sqrt(1/np.maximum((M*P*P/var).sum(0),1e-9)),sky,sg
if __name__=='__main__':
    out={};rows=[]
    for nt,ob,la,targ in(('Nov06',N6,L6,{'wd':454}),('Nov13',N13,L13,{'wd':481,'cool':809})):
        for who,row in targ.items():
            co,dr,q=scale(la,row,[.606,6867-.606*1692]) if nt=='Nov06' else scale(la,row,ref,10.); ref=co if nt=='Nov06' else ref; print(nt,who,'lines %d of %d, rms %.3f A = %.1f km/s; dispersion %.3f; lamp drift (pix)'%(*q,q[2]/6563*C,np.polyval(np.polyder(co),1180)),np.round(list(dr.values()),2),flush=True)
            for n in ob:
                d,H=load(n); t=Time(H['DATE-OBS'],location=LOC)+float(H['EXPTIME'])/2*u.s; bjd=(t.tdb+t.light_travel_time(star)).jd; vb=star.radial_velocity_correction(obstime=t).to_value('km/s')
                p=np.median(d[row-12:row+13,1000:1500],1); r0=row-12+int(p.argmax()); f,e,sky,sg=extract(d,r0); sh=np.interp(t.jd,sorted(dr),[dr[k] for k in sorted(dr)]); lam=np.polyval(co,np.arange(2071)-sh); k=n[:4]+who
                out[k+'_w']=lam;out[k+'_f']=f;out[k+'_e']=e;out[k+'_s']=sky; rows.append(dict(key=k,night=nt,who=who,bjd=round(bjd-2450000,6),bary=round(vb,2),lamp=round(float(sh),3),fwhm=round(2.355*sg*.3,2),flux=round(float(np.median(f[1000:1500]))),sn=round(float(np.median((f/e)[1000:1500])),1),airmass=H['AIRMASS']))
    np.savez_compressed('spec.npz',**out)
    with open('frames_ha.csv','w') as h: w=csv.DictWriter(h,rows[0]);w.writeheader();w.writerows(rows)
    for r in rows[::4]: print({k:(float(v) if not isinstance(v,str) else v) for k,v in r.items()})
