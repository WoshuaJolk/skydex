"""Independent Parkes HIPASS measurement, galaxy and velocity controls."""
from pathlib import Path
import numpy as np, warnings, hashlib
from astropy.io import fits
from astropy.wcs import WCS, FITSFixedWarning
from catalog import read, save, coords, C, REST, cv, wd, rootname
warnings.filterwarnings("ignore",category=FITSFixedWarning)
def load(f):
    y,h=fits.getdata(f,header=True)
    s=1000*y.ravel().astype(float)
    w=WCS(h,fix=True).spectral
    assert h['BUNIT'].strip().upper()=='JY/BEAM' and h['CTYPE1']=='FELO-HEL'
    v=w.all_pix2world(np.arange(len(s)),0)[0]/1000
    assert len(s)==1024 and np.all(np.diff(v)>0) and np.all(np.isfinite(s))
    return s,v
def measure(s,v,cz,width):
    width=max(60.,width)
    line=np.abs(v-cz)<=width/2
    n=line.sum()
    local=(v>500)&(v<12500)&(abs(v-cz)<=2600)&(abs(v-cz)>max(250.,1.5*width))
    baseline=np.median(s[local])
    # Sum at the exact velocity, scale against all overlapping off-line windows of the same channel count.
    terms=(s-baseline)*np.gradient(v)/1000.
    off=np.convolve(terms,np.ones(n),'valid')[np.convolve(local.astype(int),np.ones(n),'valid')==n]
    med=np.median(off)
    scatter=1.4826022185*np.median(abs(off-med))
    flux=sum(terms[line])
    return dict(n=int(n),baseline_mJy=baseline,n_off=len(off),off_median=med,scatter=scatter,flux=flux,score=(flux-med)/scatter)
def process(raw,out,sample,allow_missing=False):
    source=[r for r in read(raw/'cat2') if r['team_release'].startswith('NGC 5044')]
    xy=coords(source); vel=np.array([cv(r) for r in source])
    profiles=[]; measurements=[]; display=[]
    for t in sorted(sample,key=rootname):
        name=rootname(t); cz=cv(t);width=wd(t)
        other=(coords([t])[0].separation(xy).arcmin<=15.5)&(abs(vel-cz)<=200)
        neighbors=sorted({rootname(source[i]) for i in np.where(other)[0]}-{name})
        for offset in [0,1,-1]:
            f=raw/'radio'/(name+str(offset)+'.fits')
            if allow_missing and not f.exists(): continue
            s,v=load(f)
            r=measure(s,v,cz,width)
            peak=measure(s,v,cz,width*.75)
            wide=measure(s,v,cz,width*1.25)
            scale=C*REST/float(t['freq'])**2
            record=dict(HI=name,offset_arcmin=45*offset,cz=cz,w20=width,expected_jy_kms=scale*float(t['f_sum']),neighbors='|'.join(neighbors),**r,score_narrow=peak['score'],score_wide=wide['score'],flux_narrow=peak['flux'],flux_wide=wide['flux'],spectrum_sha256=hashlib.sha256(s.astype('<f8').tobytes()).hexdigest())
            measurements.append({k:round(x,8) if isinstance(x,(np.floating,float)) else x for k,x in record.items()})
            for j in np.where(abs(v-cz)<350)[0]:
                profiles.append(dict(HI=name,offset=45*offset,v=round(v[j],5),excess_mJy=round(s[j]-r['baseline_mJy'],5)))
            if name=='J132018-242610' and offset==0:
                for j in np.where(abs(v-cz)<450)[0]:
                    display.append(dict(v=round(v[j],3),flux=round(s[j]-r['baseline_mJy'],4)))
    save(out/'measurements.csv',measurements)
    save(out/'profiles.csv',profiles)
    save(out/'ngc5085.csv',display)
