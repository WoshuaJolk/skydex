"""VLT/FORS2 1200R spectra (two beams) of WD 0121-429, 2024 Oct 8, 2025 Oct 19 and 27. Writes vlt.npz, vlt_frames.csv."""
import glob,csv,warnings,numpy as np; warnings.filterwarnings('ignore')
from astropy.io import fits
from astropy.time import Time
from astropy.coordinates import SkyCoord,EarthLocation
import astropy.units as u
from scipy.optimize import curve_fit
from scipy.ndimage import median_filter
C=299792.458
LAMP=[5852.488,5875.621,5944.834,5975.534,6029.997,6074.338,6096.163,6143.063,6163.594,6217.281,6266.495,6304.789,6334.428,6382.991,6402.246,6438.470,6506.528,6532.882,6598.953,6678.200,6717.043,6929.467,6965.431,7032.413,7067.218,7147.042,7173.938,7245.167,7272.936]
g=lambda x,a,m,s,b:a*np.exp(-.5*((x-m)/s)**2)+b
def files(): 
    o=[]
    for f in sorted(glob.glob('vlt/*.fits')):
        try: h=fits.open(f)[0]; k=h.header
        except Exception: continue
        if k['HIERARCH ESO DET CHIP1 ID'].endswith('5-3') and k['HIERARCH ESO INS GRIS1 NAME']=='GRIS_1200R': o.append((f,k['OBJECT'],k))
    return o
def peak(y,x0,w):
    i=int(round(x0)); k=np.arange(max(i-w,5),min(i+w+1,2040)); i=k[y[k].argmax()]; k=np.arange(max(i-5,0),min(i+6,2047))
    try: p,_=curve_fit(g,k,y[k],[y[i]-y[k].min(),i,1.6,y[k].min()])
    except Exception: return None
    return p if .7<abs(p[2])<3.5 and p[0]>60 and abs(p[1]-i)<2 else None
LOC=EarthLocation.from_geodetic(-70.4045*u.deg,-24.6272*u.deg,2648*u.m); star=SkyCoord(21.01858*u.deg,-42.67989*u.deg)
def lamp(f,row):
    d=fits.open(f)[0].data.astype(float); y=np.median(d[row-5:row+6],0); y-=np.median(y); co=np.polyfit([105,850,1605],[5852.488+0,6402.246,6965.431],2); inv=lambda l:np.interp(l,np.polyval(co,np.arange(2048)),np.arange(2048))
    for w,dg in((9,2),(5,3),(4,4),(4,4)):
        X=[];L=[]
        for l in LAMP:
            q=peak(y,inv(l),w)
            if q is not None:X.append(q[1]);L.append(l)
        X=np.array(X);L=np.array(L);k=np.ones(len(X),bool)
        for _ in range(8): c2=np.polyfit(X[k],L[k],dg);r=L-np.polyval(c2,X);s=max(1.4826*np.median(abs(r[k])),.01);k=abs(r)<3.5*s
        co=c2
    return co,k.sum(),len(X),r[k].std()
def main():
    F=files(); arc=[x for x in F if x[1]=='WAVE,LAMP' and '2024-10-08T09:41' in x[0]][0]; S={}
    for b,row in(('o',72),('e',162)): S[b]=lamp(arc[0],row); print('lamp beam',b,'lines %d of %d rms %.3f A = %.1f km/s'%(*S[b][1:],S[b][3]/6563*C))
    out={};rows=[]
    for f,ob,k in F:
        if ob=='WAVE,LAMP': continue
        d=fits.open(f)[0].data.astype(float); t=Time(k['MJD-OBS'],format='mjd',location=LOC)+k['EXPTIME']/2*u.s; bjd=(t.tdb+t.light_travel_time(star)).jd; vb=star.radial_velocity_correction(obstime=t).to_value('km/s')
        for b,row in(('o',72),('e',162)):
            rr=np.arange(row-12,row+13); xs=[];ys=[];ss=[]
            for x0 in range(50,2000,150):
                p=np.median(d[rr[0]:rr[-1]+1,x0:x0+150],1); q,_=curve_fit(g,rr,p,[p.max()-np.median(p),rr[p.argmax()],2,np.median(p)]); xs.append(x0+75);ys.append(q[1]);ss.append(abs(q[2]))
            tr=np.polyval(np.polyfit(xs,ys,2),np.arange(2048)); sg=np.median(ss); R=np.arange(d.shape[0])[:,None]-tr; bb=(abs(R)>14)&(abs(R)<30)&(np.arange(d.shape[0])[:,None]>5); sky=np.array([np.median(d[bb[:,j],j]) for j in range(2048)]); sk=np.array([np.mean(v[abs(v-np.median(v))<25]) for v in(d[bb[:,j],j] for j in range(2048))]); sky=np.where(np.isfinite(sk),sk,sky)
            P=np.exp(-.5*(R/sg)**2)*(abs(R)<3.2*sg+1);P/=P.sum(0);D=d-sky;var=np.maximum(d-215,1)/1.45+8.;M=np.ones(d.shape,bool)
            for _ in range(4): w=M*P/var;s=(w*D).sum(0)/np.maximum((w*P).sum(0),1e-9);fs=median_filter(s,9);M=(D-P*fs<7*np.sqrt(var)+.25*abs(P*fs))|(P<.004)
            key=f[10:29].replace(':','')+b; out[key+'_w']=np.polyval(S[b][0],np.arange(2048));out[key+'_f']=s;out[key+'_e']=np.sqrt(1/np.maximum((M*P*P/var).sum(0),1e-9));out[key+'_s']=sky
            rows.append(dict(key=key,night=f[10:20],beam=b,bjd=round(bjd-2450000,6),bary=round(vb,2),exptime=round(k['EXPTIME']),fwhm=round(2.355*sg*.25,2),sn=round(float(np.median((s/out[key+'_e'])[900:1300]))),airmass=k['HIERARCH ESO TEL AIRM START']))
    np.savez_compressed('vlt.npz',**out)
    with open('vlt_frames.csv','w') as h: w=csv.DictWriter(h,rows[0]);w.writeheader();w.writerows(rows)
    for n in sorted({r['night'] for r in rows}): q=[r for r in rows if r['night']==n]; b=np.mean([r['bjd'] for r in q]); print(n,len(q),'spectra, bjd %.4f'%b,'bary %.1f'%q[0]['bary'],'fwhm',np.median([r['fwhm'] for r in q]),'S/N each',np.median([r['sn'] for r in q]),'phase from Gaia node %.3f'%(((b-7941.216)/12.615081)%1))
if __name__=='__main__': main()
