"""Measure tidal features in strips on Legacy Surveys images and, with the same frozen strips, on SDSS DR17.
Each strip is compared with copies of itself rotated around the galaxy. SNR = excess over the median copy, divided by
the scatter (1.4826 MAD) of the copies. Writes measurements.csv here and figure.webp under findings/assets.
Needs numpy, scipy, astropy, pillow and network access. Usage: python3 measure.py
Set TIDAL_CACHE=folder to keep the downloads."""
import bz2, csv, hashlib, io, os, pathlib, time, urllib.parse, urllib.request, warnings
import numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageDraw
from scipy import ndimage as nd
warnings.filterwarnings("ignore")
HERE = pathlib.Path(__file__).resolve().parent
FIG = HERE.parents[1]/"assets"/HERE.name/"figure.webp"
flux = lambda m: 10**((22.5-m)/2.5)
mag = lambda f: 22.5 - 2.5*np.log10(np.maximum(f, 1e-9))
# E(B-V) (SFD, IRSA) and Legacy Surveys extinction coefficients
EBV = {"IC 3730": .0412, "PGC 1503538": .0516}
COEF = dict(g=3.214, r=2.165, z=1.211); PLOT = {}
# name, RA, Dec, Legacy Surveys layer, [(feature, strip start and end (arcsec W, N of the nucleus), strip width (arcsec))]
# PGC 1503538: the two strips stop short of the compact knot inside the stream, 55 arcsec south of the nucleus.
O=[("IC 3730",191.27742,21.1695,"ls-dr10",[("NE stream",(-14,24),(-38,54),12),("S fan",(-8,-38),(8,-52),12)]),
   ("PGC 1503538",334.30963,16.21584,"ls-dr10",[("S stream inside knot",(1,-28),(3,-46),10),("S stream beyond knot",(4,-64),(4,-86),10)])]
# SDSS DR17 frames used (run, camcol, field), rerun 301
FRAMES={"IC 3730":[(5194,1,503),(5194,1,502),(5225,6,174)],"PGC 1503538":[(8101,1,62),(8060,6,67),(7923,1,17)]}
def shape(sm, peaks, k):
    """Axis ratio, major axis and r at 24.5 mag for peak k, from the faintest isophote holding only that peak."""
    py, px = peaks[k]; lev = flux(24.5)
    while True:
        lab, _ = nd.label(sm > lev); l = lab[py, px]
        if l == 0: return 1., 1., 0.
        if sum(lab[a, b] == l for a, b in peaks) == 1 or lev > sm[py, px]/2: break
        lev *= 1.3
    yy, xx = np.nonzero(lab == l)
    if yy.size < 12: return 1., 1., 0.
    ev, V = np.linalg.eigh(np.cov(np.vstack([xx - px, yy - py])))
    return float(np.clip(np.sqrt(max(ev[0], 1e-3)/ev[1]), .25, 1)), V[0, 1], V[1, 1]

EDGE = np.concatenate([np.arange(0, 12, 1.), np.geomspace(12, 420, 34)])
def model(im, use, peak, shp):
    """Smooth elliptical model: median light in rings, forced to fall outwards."""
    y, x = np.mgrid[:300, :300]; y = y - peak[0]; x = x - peak[1]; q, vx, vy = shp
    r = np.hypot(x*vx + y*vy, (-x*vy + y*vx)/q); b = np.digitize(r, EDGE) - 1
    p = np.full(len(EDGE)-1, np.nan)
    order = np.argsort(b[use], kind="stable"); bb = b[use][order]; vv = im[use][order]
    cut = np.searchsorted(bb, np.arange(len(p)+1))
    for i in range(len(p)):
        if cut[i+1] - cut[i] >= (3 if i < 12 else 15): p[i] = np.median(vv[cut[i]:cut[i+1]])
    m = (EDGE[1:] + EDGE[:-1])/2; ok = np.isfinite(p)
    if ok.sum() < 4: return np.zeros_like(im), r
    p = np.minimum.accumulate(np.maximum(np.interp(m, m[ok], p[ok]), 0))
    return np.interp(r, m, p), r

def get(u):
    c=os.environ.get("TIDAL_CACHE"); p=pathlib.Path(c)/hashlib.md5(u.encode()).hexdigest() if c else None
    if p and p.exists(): return p.read_bytes()
    for k in range(3):
        try:
            d=urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"tidal-search/1.0"}),timeout=120).read()
            if p: p.write_bytes(d)
            return d
        except Exception as e: err=e; time.sleep(4)
    raise RuntimeError("%s %s"%(u[:120],err))
def ls(o):
    h=fits.open(io.BytesIO(get("https://www.legacysurvey.org/viewer/fits-cutout?ra=%s&dec=%s&layer=%s&pixscale=1.0&size=300&bands=grz"%o[1:4])))[0]; return h.data.astype(float),WCS(h.header).celestial
def sdss(o,Lw):
    """Average all calibrated SDSS DR17 frames covering the field, resampled to the DR10 1-arcsec grid. Units: nanomaggies per 0.262 arcsec pixel."""
    F=[dict(run=a,camcol=b,field=c) for a,b,c in FRAMES[o[0]]]; out={}
    y,x=np.mgrid[:300,:300]; ra,dec=Lw.all_pix2world(x,y,0)
    url=lambda r,f:"https://data.sdss.org/sas/dr17/eboss/photoObj/frames/301/%s/%s/frame-%s-%06d-%s-%04d.fits.bz2"%(r["run"],r["camcol"],f,int(r["run"]),r["camcol"],int(r["field"]))
    ex=ThreadPoolExecutor(3); D={(i,f):ex.submit(get,url(r,f)) for i,r in enumerate(F) for f in "gri"}
    for f in "gri":
        tot=np.zeros((300,300)); n=np.zeros((300,300))
        for i,r in enumerate(F):
            try: h=fits.open(io.BytesIO(bz2.decompress(D[i,f].result())))[0]
            except Exception as e: print("frame skipped",r["run"],r["field"],f,str(e)[:80]); continue
            d=nd.uniform_filter(h.data.astype(float),3); px,py=WCS(h.header).all_world2pix(ra,dec,0)
            v=nd.map_coordinates(d,[py,px],order=1,cval=np.nan); ok=np.isfinite(v)
            if ok.sum()<2000: continue
            v=v-np.nanmedian(v[ok&(np.hypot(x-150,y-150)>100)]) if (ok&(np.hypot(x-150,y-150)>100)).any() else v
            tot[ok]+=v[ok]; n[ok]+=1
        if (n>0).mean()>.8: out[f]=np.where(n>0,tot/np.maximum(n,1),0)*(.262/.396)**2
    return out
def strip(a,b,w,ang):
    y,x=np.mgrid[:300,:300]-150.; t=np.radians(ang); c,s=np.cos(t),np.sin(t)
    a,b=[np.array([p[0]*c-p[1]*s,p[0]*s+p[1]*c]) for p in (a,b)]; d=b-a; L=np.hypot(*d); d=d/L
    u=(x-a[0])*d[0]+(y-a[1])*d[1]; v=-(x-a[0])*d[1]+(y-a[1])*d[0]
    return (u>=0)&(u<=L)&(np.abs(v)<=w/2)
def meas(q,bad,shp,a,b,w):
    y,x=np.mgrid[:300,:300]-150; q=q-np.median(q[(np.hypot(x,y)>120)&~bad]); q=q-model(q,~bad,(150,150),shp)[0]
    m0=strip(a,b,w,0); used=(m0&~bad).sum()/m0.sum(); v=q[m0&~bad].mean(); half=np.degrees(np.arctan2(w,np.hypot(*((np.array(a)+b)/2))))+np.degrees(abs(np.arctan2(a[1],a[0])-np.arctan2(b[1],b[0]))%np.pi)/2+12; c=[]
    for ang in range(0,360,12):
        if min(ang,360-ang)<half*1.5: continue
        k=strip(a,b,w,ang); u=k&~bad
        if u.sum()>.5*k.sum(): c.append(q[u].mean())
    c=np.array(c); sc=1.4826*np.median(np.abs(c-np.median(c))); return v-np.median(c),sc,int((c<v).sum()),len(c),used
def star_mask(hp, s):
    """Mask compact sources out to a radius that grows with peak brightness (4 to 18 arcsec), sparing the target nucleus."""
    y, x = np.mgrid[:300, :300]; lab, k = nd.label(hp > 5*s); bad = np.zeros((300, 300), bool)
    for i, sl in enumerate(nd.find_objects(lab), 1):
        m = lab[sl] == i
        if lab[150, 150] == i or m.sum() < 3: continue
        yy, xx = np.nonzero(m); yy = yy+sl[0].start; xx = xx+sl[1].start; pk = hp[yy, xx].max()/(5*s)
        if len(yy) > 150 and pk < 4: continue                 # long faint blob: could be the feature itself
        j = hp[yy, xx].argmax(); bad |= np.hypot(y-yy[j], x-xx[j]) < np.clip(np.sqrt(len(yy)/np.pi)+3+3*np.log10(pk), 4, 18)
    return bad
def job(o):
    n,ra,dec,layer,FE=o; L,Lw=ls(o); two,P="SDSS DR17",sdss(o,Lw); one="LS "+layer[3:].upper()
    det=np.mean([q for q in L[:2] if (q==0).mean()<.02],0); hp=det-nd.gaussian_filter(det,5); s=1.4826*np.median(np.abs(hp-np.median(hp)))
    bad=star_mask(hp,s); shp=shape(nd.gaussian_filter(det-np.median(det),2),[(150,150)],0); rows=[]; SC={}
    for sv,D in ((one,dict(zip("grz",L))),(two,P)):
        for f,q in D.items():
            hole=nd.binary_dilation(q==0,iterations=2) if (q==0).sum()>50 else np.zeros_like(bad); k=1.; cc=1.
            if sv==two:   # put the second survey on the Legacy Surveys flux scale, using the galaxy's own light
                ref=L["grz".index(f)] if f in "gr" else L[1 if (L[1]==0).mean()<.02 else 0]; R=nd.gaussian_filter(ref-np.median(ref),2); Q=nd.gaussian_filter(q-np.median(q),2)
                m=(R>np.percentile(R,97))&(R<np.percentile(R,99.7))&~hole&~nd.binary_dilation(ref==0,iterations=2); k=np.median(R[m]/Q[m]); cc=np.corrcoef(R[m],Q[m])[0,1]; SC[f]=q*k
            for lab,a,b,w in FE:
                f0,sc,win,tot,used=meas(q*k,bad|hole,shp,a,b,w)
                rows.append(dict(galaxy=n,ra=ra,dec=dec,feature=lab,survey=sv,band=f,snr=round(f0/sc,1),rank="%d/%d"%(win,tot),strip_used=round(float(used),2),mu=round(float(mag(max(f0,1e-9)/.262**2)),2) if f0>0 and not (sv==two and f=="i") else "",mu_err=round(1.086*sc/abs(f0),2),align_corr=round(float(cc),2),flux_scale=float("%.3g"%k)))
    PLOT[n]=(det,np.mean([SC[f] for f in "gr" if f in SC],0),two,bad,shp,FE)
    return rows

def panel(q, bad, shp, sm, lim, box=None, resid=True):
    y, x = np.mgrid[:300, :300]-150; q = q - np.median(q[(np.hypot(x, y) > 120) & ~bad])
    if resid: q = q - model(q, ~bad, (150, 150), shp)[0]
    v = np.clip((np.arcsinh(nd.gaussian_filter(q, sm)/flux(lim))+.9)/3.6, 0, 1)
    im = Image.fromarray((255-v[::-1]*255).astype(np.uint8)).convert("RGB")
    for _,a,b,w in box or []:
        a, b = np.array(a, float), np.array(b, float); d = (b-a)/np.hypot(*(b-a)); p = np.array([-d[1], d[0]])*w/2
        ImageDraw.Draw(im).polygon([(150+t[0], 150-t[1]) for t in (a+p, b+p, b-p, a-p)], outline=(200, 30, 30))
    return im
def figure(names):
    M = Image.new("RGB", (3*306, len(names)*318), "white"); d = ImageDraw.Draw(M)
    for i, n in enumerate(names):
        det, sec, two, bad, shp, FE = PLOT[n]
        for j, (t, im) in enumerate((("Legacy Surveys", panel(det, bad, shp, 1.2, 28.7, None, False)), ("Legacy Surveys minus model", panel(det, bad, shp, 2, 28.7, FE)), (two+" minus model", panel(sec, bad, shp, 3.2, 28.7, FE)))):
            M.paste(im, (j*306, i*318+15)); d.text((j*306+3, i*318+2), n+"   "+t, fill="black")
    FIG.parent.mkdir(parents=True, exist_ok=True); M.save(FIG, quality=82)
if __name__ == "__main__":
    with ThreadPoolExecutor(4) as ex: R = sum(ex.map(job, O), [])
    for r in R: r["mu_corrected"] = round(r["mu"]-COEF[r["band"]]*EBV[r["galaxy"]], 2) if r["mu"] != "" else ""
    with open(HERE/"measurements.csv", "w") as f: d = csv.DictWriter(f, R[0].keys()); d.writeheader(); d.writerows(R)
    figure(list(EBV))
    for r in R: print(r["galaxy"], r["feature"], r["survey"], r["band"], r["snr"], r["rank"], r["mu"], r["mu_corrected"], r["mu_err"], r["strip_used"], r["align_corr"], r["flux_scale"])
