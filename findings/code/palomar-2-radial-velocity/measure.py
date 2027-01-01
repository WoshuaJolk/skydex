"""Velocities from the raw Keck/DEIMOS frames (Keck Observatory Archive). Needs numpy, scipy, astropy; about a minute each.
    python measure.py FOLDER     (downloads 6 frames, about 840 MB, into FOLDER if they are not there; writes slits_pal2.csv, slits_m2.csv)
Extraction: red chip (extension 7), no flat field, median sky from beside each trace, wavelengths from night-sky OH lines,
velocity from the Ca II triplet. Slits are kept if the wavelength rms is under 0.15 A, the chi-square step exceeds 25 and S/N exceeds 5."""
import os, sys, urllib.request
import numpy as np
from astropy.io import fits
from astropy.coordinates import SkyCoord, EarthLocation
from astropy.time import Time
import astropy.units as u
from scipy.ndimage import median_filter, shift as nshift, gaussian_filter1d
from scipy.signal import find_peaks

KOA = "https://koa.ipac.caltech.edu/cgi-bin/getKOA/nph-getKOA?filehand=/"
SETS = {"pal2": ("koadata38/DEIMOS/20080803/lev0/DE.20080803.", ("53668", "54045", "54408"), "2008-08-03T15:00:46", 71.52462, 31.38150),
        "m2": ("koadata37/DEIMOS/20140528/lev0/DE.20140528.", ("46078", "47997", "49874"), "2014-05-28T13:35:00", 323.36258, -0.82325)}

OH=np.array([7794.112,7808.467,7821.503,7853.5,7913.708,7949.205,7964.650,7993.332,8344.602,8382.392,8399.170,8415.231,8430.174,8465.358,8493.389,8504.628,8761.314,8767.912,8778.333,8791.186,8827.096,8885.850,8903.114,8919.533,8943.395,8958.084,8988.366,9001.115,9037.952])
def block_trace(c):
    ys=[];xs=[]
    for a in range(0,N,256):
        s=np.median(img[a:a+256,c-6:c+7],axis=0); s=s-np.percentile(s,20); s[s<0]=0
        k=int(np.argmax(s)); lo=max(k-3,0); w=s[lo:k+4]
        ys.append(a+128); xs.append(c-6+lo+np.sum(np.arange(len(w))*w)/max(w.sum(),1e-9))
    return np.polyval(np.polyfit(ys,xs,2),rows)
def hp(s): return s-median_filter(s,61)
def extract(c):
    tr=block_trace(c); xi=np.round(tr).astype(int)
    def cols(off):  # (rows, len(off)) columns relative to trace
        return img[rows[:,None], np.clip(xi[:,None]+off,0,img.shape[1]-1)]
    L=np.arange(-13,-6); R=np.arange(7,14)
    l=np.median(cols(L),axis=1); r=np.median(cols(R),axis=1)
    lags=np.arange(-12,12.25,0.25); a=hp(l); b=hp(r)
    cc=[np.dot(np.clip(a,0,None),np.clip(nshift(b,g,order=1),0,None)) for g in lags]
    g=lags[int(np.argmax(cc))]      # r shifted by g matches l
    slope=-g/(R.mean()-L.mean())    # rows per column
    def skycol(off):
        m=cols(off)
        return np.median(np.array([nshift(m[:,j],-slope*o,order=1,mode='nearest') for j,o in enumerate(off)]),axis=0)
    sky=0.5*(skycol(L)+skycol(R))
    obj=cols(np.arange(-3,4))
    objc=sum(nshift(obj[:,j],-slope*o,order=1,mode='nearest') for j,o in enumerate(range(-3,4)))
    return tr, slope, objc-7*sky, sky
def wsolve(sky):
    s=np.clip(hp(sky),0,None); s=np.minimum(s/np.percentile(s,99),1.0); s=gaussian_filter1d(s,1.5)
    best=None
    for sign in (1,-1):
        for disp in np.arange(0.3135,0.3170,0.00025):
            z=np.arange(7900,9000,0.6)
            px=2048+sign*(OH[None,:]-z[:,None])/disp
            ok=(px>0)&(px<N-1)
            v=np.where(ok,np.interp(px,rows,s),0).sum(axis=1)
            k=int(np.argmax(v))
            if best is None or v[k]>best[0]: best=(v[k],sign,disp,z[k])
    _,sign,disp,z=best
    coef=None
    p=2048+sign*(OH-z)/disp; pred=p.copy()
    raw=hp(sky)
    for it,(win,deg) in enumerate(((6,1),(5,3),(4,3),(4,3))):
        meas=[];lam=[]
        for w,x in zip(OH,pred):
            if not (10<x<N-10): continue
            i=np.arange(int(x)-win,int(x)+win+1); y=np.clip(raw[i]-np.percentile(raw[i],10),0,None)
            j=int(np.argmax(y))
            if y[j]<5*np.std(raw[max(int(x)-200,0):int(x)+200][raw[max(int(x)-200,0):int(x)+200]<np.percentile(raw[max(int(x)-200,0):int(x)+200],60)]) : continue
            lo,hi=max(j-3,0),min(j+4,len(y))
            c=np.sum(i[lo:hi]*y[lo:hi])/np.sum(y[lo:hi]); meas.append(c); lam.append(w)
        meas=np.array(meas);lam=np.array(lam)
        use=np.ones(len(lam),bool)
        for _ in range(4):
            coef=np.polyfit(meas[use],lam[use],deg); res=lam-np.polyval(coef,meas)
            use=np.abs(res)<max(2.5*np.std(res[use]),0.12)
        # predicted pixels for all lines
        grid=np.polyval(coef,rows); o=np.argsort(grid)
        pred=np.interp(OH,grid[o],rows[o])
    rms=np.std(res[use])
    return coef, rms, int(use.sum()), sign, disp, (lam[use].min(),lam[use].max())
def vfit(wave,flux):
    o=np.argsort(wave); w=wave[o]; f=flux[o]
    lines=(8498.02,8542.09,8662.14); depth=(0.5,1.0,0.8)
    vs=np.arange(-450,350,1.0); seg=[]
    for l0 in lines:
        m=(w>l0-22)&(w<l0+18); x=w[m]; y=f[m]
        cont=median_filter(y,101); cont=np.polyval(np.polyfit(x,cont,1),x)
        yn=y/cont
        err=1.4826*np.median(np.abs(yn-median_filter(yn,7)))+0.02
        yn=np.clip(yn,1-1.0,1+4*err); seg.append((x,yn,err))
    chi=[]
    for v in vs:
        c2=0
        for (x,yn,err),l0,dp in zip(seg,lines,depth):
            t=dp*np.exp(-0.5*((x-l0*(1+v/299792.458))/0.9)**2)
            A=np.vstack([np.ones_like(x),-t]).T/err
            sol=np.linalg.lstsq(A,yn/err,rcond=None)[0]
            if sol[1]<0: sol=np.array([np.mean(yn),0])
            c2+=np.sum(((yn-sol[0]+sol[1]*t)/err)**2)
        chi.append(c2)
    chi=np.array(chi); k=int(np.argmin(chi))
    far=np.abs(vs-vs[k])>60
    contrast=chi[far].min()-chi[k]
    snr=1/np.median([s[2] for s in seg])
    return vs[k], contrast, snr


keck = EarthLocation(lat=19.8283 * u.deg, lon=-155.4783 * u.deg, height=4160 * u.m)
folder = sys.argv[1]
os.makedirs(folder, exist_ok=True)
for name, (path, numbers, when, ra, dec) in SETS.items():
    frames = []
    for n in numbers:
        f = os.path.join(folder, n + ".fits")
        if not os.path.exists(f):
            urllib.request.urlretrieve(KOA + path + n + ".fits", f)
        frames.append(fits.open(f)[7].data.astype(np.float32)[:, 12:2060] - 1000.0)
    img = np.median(np.array(frames), axis=0)
    N = img.shape[0]; rows = np.arange(N)
    corr = SkyCoord(ra, dec, unit="deg").radial_velocity_correction("heliocentric", obstime=Time(when), location=keck).to_value(u.km / u.s)
    peaks, _ = find_peaks(np.median(img, axis=0), prominence=8, distance=12)
    out = []
    for c in peaks:
        if not 20 < c < 2028:
            continue
        try:
            trace, slope, obj, sky = extract(c)
            coef, rms, n, sign, disp, rng = wsolve(sky)
            wave = np.polyval(coef, rows)
            if wave.min() > 8470 or wave.max() < 8690:
                continue
            v, step, snr = vfit(wave, obj)
        except Exception as e:
            continue
        out.append((c, v, step, snr, rms, int(rms < 0.15 and step > 25 and snr > 5)))
    used = np.array([r[1] for r in out if r[5]])
    mid = max(used, key=lambda x: (np.abs(used - x) < 20).sum())
    mid = np.median(used[np.abs(used - mid) < 25])
    with open("slits_%s.csv" % name, "w", newline="") as g:
        g.write("column,v_topocentric,heliocentric_correction,dchi2,snr,wavelength_rms_A,used,member\n")
        for c, v, step, snr, rms, ok in out:
            g.write("%d,%.0f,%.2f,%.1f,%.1f,%.3f,%d,%d\n" % (c, v, corr, step, snr, rms, ok, int(ok and abs(v - mid) < 25)))
    print(name, "correction", round(corr, 2), "members", int((np.abs(used - mid) < 25).sum()), "median topocentric", mid, "heliocentric", round(mid + corr, 1))
