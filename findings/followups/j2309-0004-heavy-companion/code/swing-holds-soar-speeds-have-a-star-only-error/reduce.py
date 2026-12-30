"""Raw SOAR/Goodman frames -> spectra. Writes soar_spectra.npz and soar_frames.csv."""
import glob,csv,numpy as np
from astropy.io import fits
from astropy.time import Time
from astropy.coordinates import SkyCoord,EarthLocation
import astropy.units as u
from scipy.optimize import curve_fit
from scipy.ndimage import median_filter
C=299792.458
AR=[3650.153,4046.563,4158.590,4200.674,4259.362,4266.286,4272.169,4300.101,4358.328,4510.733,4702.316]
CU=[3729.309,3850.581,3868.528,3928.623,4072.005,4103.912,4131.724,4158.590,4200.674,4277.528,4348.064,4370.753,4379.667,4426.001,4481.811,4510.733,4545.052,4579.350,4589.898,4609.567,4657.901,4726.868,4735.906,4764.865,4806.020,4847.810,4879.864]
def load(n):
    h=[x for x in fits.open(glob.glob(f'soar/{n}_*')[0]) if x.data is not None][0]; d=h.data.astype(float); d=d-np.median(d[:,2060:],1).mean(); return d,h.header
g=lambda x,a,m,s,b:a*np.exp(-.5*((x-m)/s)**2)+b
def peak(y,x0,w=5):
    i=int(round(x0)); k=np.arange(max(i-w,0),min(i+w+1,len(y))); i=k[y[k].argmax()]; k=np.arange(i-5,i+6)
    if k[0]<0 or k[-1]>=len(y): return None
    try: p,_=curve_fit(g,k,y[k],[y[i]-y[k].min(),i,1.6,y[k].min()])
    except Exception: return None
    return p if .8<abs(p[2])<3 and p[0]>8 and abs(p[1]-i)<2 else None
loc=EarthLocation.from_geodetic(-70.7337*u.deg,-30.2379*u.deg,2738*u.m); star=SkyCoord(347.29763*u.deg,-.07613*u.deg)
NIGHT={'Aug':(['0200','0202','0204','0206','0208','0210'],['0201','0203','0205','0207','0209','0211'],'0212'),'Sep':(['0186','0188','0190','0192','0194','0196'],['0187','0189','0191','0193','0195','0197'],'0198')}
out={}; rows=[]
for nt,(ob,arc,cu) in NIGHT.items():
    d0,_=load(ob[-2]); row=int(np.median(d0[:,800:1200],1)[100:-100].argmax()+100); sl=slice(row-6,row+7)
    # wavelength scale: long Cu/Ar frame, first guess from three mercury lines
    a0=np.median(load(arc[-1])[0][sl],0); p=[peak(a0,x,8)[1] for x in (42,645,1122)]; co=np.polyfit(p,[3650.153,4046.563,4358.328],2)
    c=np.median(load(cu)[0][sl],0)
    inv=lambda l,co:np.interp(l,np.polyval(co,np.arange(2071)),np.arange(2071))
    for it,(w,dg) in enumerate(((4,3),(3,4),(3,4),(3,4))):
        X=[];L=[]
        for y,ls in((a0,AR),(c,CU)):
            for l in ls:
                q=peak(y,inv(l,co),w)
                if q is not None: X.append(q[1]);L.append(l)
        X=np.array(X);L=np.array(L); k=np.ones(len(X),bool)
        for _ in range(6): co=np.polyfit(X[k],L[k],dg); r=L-np.polyval(co,X); s=max(1.4826*np.median(abs(r[k])),.02); k=abs(r)<3.5*s
    print(nt,'row',row,'lines used',k.sum(),'of',len(X),'rms %.3f A = %.1f km/s'%(r[k].std(),r[k].std()/4300*C),'dispersion %.3f'%np.polyval(np.polyder(co),1000),'dropped',L[~k])
    # drift of the scale from the short lamp frames
    def drift(n):
        y=np.median(load(n)[0][sl],0); o=[]
        for l in AR:
            q=peak(y,inv(l,co)); 
            if q is not None and q[0]>25: o.append(q[1]-inv(l,co))
        return np.median(o),np.std(o)/np.sqrt(len(o))
    dr={}
    for n in arc: t=Time(load(n)[1]['DATE-OBS']).jd; dr[t]=drift(n)[0]
    print('  lamp drift, pixels:',np.round(list(dr.values()),3))
    for n in ob:
        d,H=load(n); t=Time(H['DATE-OBS'],location=loc)+H['EXPTIME']/2*u.s; bjd=(t.tdb+t.light_travel_time(star)).jd; vb=star.radial_velocity_correction(obstime=t).to_value('km/s')
        sh=np.interp(t.jd,sorted(dr),[dr[k] for k in sorted(dr)])
        # trace
        rr=np.arange(row-14,row+15); xs=[];ys=[];ss=[];am=[]
        for x0 in range(300,2000,100):
            p=np.median(d[rr[0]:rr[-1]+1,x0:x0+100],1)
            try: q,_=curve_fit(g,rr,p,[p.max()-np.median(p),row,2,np.median(p)])
            except Exception: continue
            if q[0]>5 and 1<abs(q[2])<8: xs.append(x0+50);ys.append(q[1]);ss.append(abs(q[2]));am.append(q[0]*abs(q[2]))
        tr=np.polyval(np.polyfit(xs,ys,1),np.arange(d.shape[1])); sg=np.median(ss)
        R=np.arange(d.shape[0])[:,None]-tr; bgm=(abs(R)>16)&(abs(R)<70); sky=np.array([np.mean(v[(v>np.percentile(v,3))&(v<np.percentile(v,97))]) for v in (d[bgm[:,j],j] for j in range(d.shape[1]))])
        P=np.exp(-.5*(R/sg)**2)*(abs(R)<3*sg+1); P/=P.sum(0); S=d-sky; f=None; var=np.maximum(d,1)/2.67+(5.12/2.67)**2; M=np.ones_like(d)
        for _ in range(4):
            w=M*P/var; f=(w*S).sum(0)/np.maximum((w*P).sum(0),1e-9); fs=median_filter(f,9); M=(abs(S-P*np.maximum(f,fs*.0))<5*np.sqrt(var)+.15*abs(P*fs))|(P<.01); M=M&(abs(S-P*fs)<8*np.sqrt(var)+.3*abs(P*fs))|(P<.01)
        e=np.sqrt(1/np.maximum((M*P*P/var).sum(0),1e-9)); lam=np.polyval(co,np.arange(d.shape[1])-sh); T=lambda a,b:np.median(f[(lam>a)&(lam<b)])
        out[n+'_w']=lam;out[n+'_f']=f;out[n+'_e']=e;out[n+'_s']=sky
        sky_l=np.median(sky[(lam>4500)&(lam<4800)]); r=dict(frame=n,night=nt,bjd=round(bjd-2450000,5),exptime=H['EXPTIME'],bary=round(vb,2),lamp_shift_pix=round(sh,3),seeing_fwhm_arcsec=round(2.355*sg*.30,2),light_blue=round(T(3990,4080),1),light_mid=round(T(4200,4300),1),light_red=round(T(4600,4800),1),sky=round(sky_l,1),airmass=round(H['AIRMASS'],2)); rows.append(r); print('  ',r)
np.savez_compressed('soar_spectra.npz',**out)
with open('soar_frames.csv','w') as h: w=csv.DictWriter(h,rows[0]);w.writeheader();w.writerows(rows)
