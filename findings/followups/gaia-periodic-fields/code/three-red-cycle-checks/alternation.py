"""Reproduce the J0416 measurements. Optionally supply a directory of cached TESS cutouts."""
from pathlib import Path
import sys, io, zipfile, csv
import requests
import numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from astropy.timeseries import LombScargle
from scipy.ndimage import uniform_filter1d
from scipy.optimize import minimize_scalar

D = Path(__file__).resolve().parent
POS = (64.242606, -50.917798)
F = 1440 / 62.05994157576468
rng = np.random.default_rng(800)

def write(name, rows):
    with (D / name).open("w", newline="", encoding="utf-8") as stream:
        w = csv.DictWriter(stream, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)

def source(sec):
    if len(sys.argv) > 1:
        return Path(sys.argv[1]) / f"tess01_{sec}.fits"
    url = "https://mast.stsci.edu/tesscut/api/v0.1/astrocut"
    r = requests.get(url, params=dict(ra=POS[0], dec=POS[1], x=7, y=7, units="px", sector=sec), timeout=180)
    r.raise_for_status()
    with zipfile.ZipFile(io.BytesIO(r.content)) as files:
        return io.BytesIO(files.read(next(k for k in files.namelist() if k.endswith(".fits"))))

def matrix(t, freqs):
    phase = 2*np.pi*np.outer(t, freqs)
    return np.c_[np.ones(len(t)), np.cos(phase), np.sin(phase)]

def extract(sec):
    with fits.open(source(sec)) as hd:
        d = hd[1].data
        t, img = d["TIME"].astype(float), d["FLUX"].astype(float)
        keep = (d["QUALITY"] == 0) & np.isfinite(t) & np.isfinite(img).all((1,2))
        t, img = t[keep], img[keep]
        x0,y0 = WCS(hd[2].header).all_world2pix([POS],0)[0]
    yy,xx = np.indices(img.shape[1:])
    dist = np.hypot(xx-x0, yy-y0)
    md = np.median(img,axis=0)
    z = img - np.median(img[:,(dist>2.5)&(md<np.median(md))],axis=1)[:,None,None]
    step = np.median(np.diff(t))
    z -= uniform_filter1d(z, int(.4/step)//2*2+1, axis=0, mode="reflect")
    y = z[:,dist<1.45].sum(1)
    a = abs(y-np.median(y))
    j = a < 10*np.median(a)
    t, y, z = t[j], y[j], z[j]
    c = np.linalg.lstsq(matrix(t, F*np.arange(1,5)/2), z.reshape(len(t),-1), rcond=None)[0]
    def offset(k):
        return round(dist.ravel()[np.argmax(np.hypot(c[k],c[k+4]))],3)
    return t,y,np.ones(len(t)),min(.495/step,100),offset(2),offset(1)

def peak(t,y,e,lo,hi):
    ls = LombScargle(t,y,e)
    f,p = ls.autopower(method="fast", minimum_frequency=lo, maximum_frequency=hi, samples_per_peak=7)
    top = f[np.argmax(p)]
    b = .32/np.ptp(t)
    return minimize_scalar(lambda v:-ls.power(v,method="cython"),bounds=(top-b,top+b),
                           method="bounded",options={"xatol":1e-11}).x

def evaluate(name,t,y,e,hi=100,off="",suboff=""):
    lo = .05 if name=="Gaia" else .5
    best = peak(t,y,e,lo,hi)
    halves = [peak(t[j],y[j],e[j],lo,hi) for j in np.array_split(np.arange(len(t)),2)]
    # Restricted model and model allowing different consecutive cycles.
    a = matrix(t,[F,2*F])
    x = matrix(t,F*np.arange(1,5)/2)
    c = np.linalg.lstsq(x/e[:,None],y/e,rcond=None)[0]
    b = np.linalg.lstsq(a/e[:,None],y/e,rcond=None)[0]
    resid = (y-a@b)/e
    q, q0 = [np.linalg.qr(m/e[:,None])[0] for m in (x,a)]
    _,ids = np.unique(np.floor((t-t.min())*4), return_inverse=True)
    blocks = np.zeros((ids.max()+1,14))
    np.add.at(blocks,ids,resid[:,None]*np.c_[q,q0])
    sim = rng.choice([-1.,1.],size=(9999,len(blocks)))@blocks
    null = (sim[:,:9]**2).sum(1)-(sim[:,9:]**2).sum(1)
    p = (1+np.count_nonzero(null>=np.sum((q.T@resid)**2)))/10000
    ratio = np.hypot(c[1],c[5])/np.hypot(c[2],c[6])
    out = dict(dataset=name,n=len(t),span_days=round(np.ptp(t),4),
               peak_min=round(1440/best,6),first_min=round(1440/halves[0],6),
               last_min=round(1440/halves[1],6),half_freq_amplitude_ratio=round(ratio,4),
               blocks=len(blocks),local_p=p,peak_offset_pix=off,half_freq_offset_pix=suboff)
    print(out)
    if name=="S97":
        mins = (t-t[0])*1440 % (2880/F)
        mid = np.arange(48)+.5
        phase = mid/48*(2880/F)
        ts = t[0]+phase/1440
        model = matrix(ts,F*np.arange(1,5)/2)@c - matrix(ts,[F,2*F])@b
        rows=[]
        for k,minute in enumerate(phase):
            arr = resid[(mins/(2880/F)*48).astype(int)==k]
            rows.append(dict(minutes=round(minute,4),mean=round(np.mean(arr),5),
                             se=round(np.std(arr,ddof=1)/np.sqrt(len(arr)),5),
                             fit=round(model[k],5),n=len(arr)))
        write("residual.csv",rows)
    return out

if __name__ == "__main__":
    t,y,e = np.loadtxt(D/"j0416.csv",delimiter=",",skiprows=1).T
    out = [evaluate("Gaia",t,y,e)]
    for sec in (30,31,32,97):
        out.append(evaluate(f"S{sec}",*extract(sec)))
    write("tests.csv",out)
