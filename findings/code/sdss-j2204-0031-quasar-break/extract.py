"""How the tables in this folder were made. Needs the raw public data, which are not attached (see README.md):
  python extract.py RAW
RAW/spec, RAW/specs_bright, RAW/specs_faint, RAW/specs_bal : spectra from NOIRLab SPARCL (wavelength, flux, inverse variance) as <name>_<date>_<release>*.npz
RAW/ztf, RAW/ztf_bright, RAW/ztf_faint                     : ZTF light curves from the SNAD mirror (one JSON per object, radius 1.5 arcsec)
RAW/alerts/*.json (ZTF alerts of ZTF20aboprrv and ZTF26acbmpif from ALeRCE), RAW/sdss.csv (SDSS DR17 PhotoObjAll), RAW/decam.csv (NOIRLab Source Catalog, single exposures), RAW/wise_*.tbl (IRSA), RAW/filters/*.dat (SVO), RAW/lists/*.csv
"""
import sys,glob,os,json,gzip,numpy as np,pandas as pd
R=sys.argv[1]; Z=1.353
WIN=dict(blue=(2250,2450),red=(3150,3350),far=(3700,3900))
def spec(f):
    d=np.load(f); w,x,v=(np.asarray(d[k],float) for k in('w','f','iv')); g=np.isfinite(x)&np.isfinite(v)&(v>0); return w[g],x[g],v[g]
def window(w,x,a,b,z):
    r=w/(1+z); m=(r>a)&(r<b); return np.median(x[m]) if m.sum()>=100 and np.ptp(r[m])>.85*(b-a) else np.nan
def syn(w,x,n):   # AB magnitude of a spectrum through a filter
    l,T=np.loadtxt(f'{R}/filters/{n}.dat').T; y=np.interp(l,w,x); return -2.5*np.log10(np.trapezoid(y*1e-17*T*l,l)/np.trapezoid(T*2.99792458e18/l,l))-48.6
# 1. the five spectra of the quasar in 5 A bins
D=('2000-09-01','2010-10-11','2017-10-14','2021-10-03','2021-10-20'); e=np.arange(3600,10300.1,5.); T=pd.DataFrame(dict(wave_vac_A=(e[1:]+e[:-1])/2)); S={}
for d in D:
    w,x,v=S[d]=spec(glob.glob(f'{R}/spec/J2204_{d}*.npz')[0]); k=np.digitize(w,e)-1; g=(k>=0)&(k<len(T)); W=np.bincount(k[g],v[g],len(T)); F=np.bincount(k[g],v[g]*x[g],len(T))
    with np.errstate(all='ignore'): T['f_'+d]=np.where(W>0,F/W,np.nan).round(3); T['e_'+d]=np.where(W>0,W**-.5,np.nan).round(3)
T.dropna(how='all',subset=['f_'+d for d in D]).to_csv('spectra.csv',index=False)
# 2. filter differences to Pan-STARRS, from the quasar's own spectra
O=[]
for d in D:
    for s in('SDSS','DECam','ZTF'):
        for b in 'gri': O.append(dict(spectrum=d,survey=s,band=b,to_ps1=round(syn(*S[d][:2],f'PS1.{b}')-syn(*S[d][:2],f'{s}.{b}'),4)))
pd.DataFrame(O).to_csv('filter_offsets.csv',index=False)
# 3. photometry of the quasar, each survey in its own filters
P=[]; s=pd.read_csv(f'{R}/sdss.csv',comment='#').drop_duplicates('run'); s=s[s.psfMag_g>0]
for r in s.itertuples():
    for b in 'gri': P.append(('SDSS',b,r.mjd,getattr(r,f'psfMag_{b}'),getattr(r,f'psfMagErr_{b}')))
for r in pd.read_csv(f'{R}/decam.csv').itertuples():
    if r.filter in 'gri': P.append(('DECam',r.filter,r.mjd,r.mag_auto,r.magerr_aper4))
for b,m,q in(('g',18.5381,.0089),('r',17.3828,.0093),('i',16.8152,.0019)): P.append(('PS1 mean 2010-2014',b,56238.9,m,q))
def ztf(f,field=None):
    o=json.load(gzip.open(f)); return [(v['meta']['filter'][1],k,v['meta']['fieldid'],np.array([p['mjd'] for p in v['lc']]),np.array([p['mag'] for p in v['lc']]),np.array([p['magerr'] for p in v['lc']])) for k,v in o.items()]
for b,k,fl,t,m,q in ztf(f'{R}/ztf/J2204+0031.json.gz'):
    if fl==443: P+=[('ZTF',b,*z) for z in zip(t,m,q)]
for f in sorted(glob.glob(f'{R}/alerts/*.json')):   # ZTF alerts from ALeRCE, corrected to total light
    P+=[('ZTF alerts','_gr'[r['fid']],r['mjd'],r['magpsf_corr'],r.get('sigmapsf_corr_ext')) for r in json.load(open(f)) if r.get('magpsf_corr') and (r.get('rb') or 0)>.55]
pd.DataFrame(P,columns='survey band mjd mag err'.split()).sort_values(['survey','band','mjd']).round(dict(mjd=4,mag=4,err=4)).to_csv('photometry.csv',index=False)
# 4. WISE W1, single exposures
from astropy.table import Table
W=[]
for f in glob.glob(f'{R}/wise_*.tbl'):
    d=Table.read(f,format='ascii.ipac').to_pandas(); d=d.rename(columns=dict(w1mpro_ep='w1mpro',w1sigmpro_ep='w1sigmpro'))
    for c,l in(('qual_frame',0),('qi_fact',0),('saa_sep',0)):
        if c in d: d=d[d[c]>l]
    d=d[d.cc_flags.astype(str).str.zfill(4).str[0]=='0']; W.append(d[['mjd','w1mpro','w1sigmpro']].astype(float).dropna())
pd.concat(W).sort_values('mjd').round(4).to_csv('wise_w1.csv',index=False)
# 5. comparison quasars, light: medians of 2018-2019 and 2024-2025 in ZTF, the filter's best-sampled series, at least 10 points in both
A,B=(58119,58849),(60310,61041); Q=[]
for s,l in(('bright','bright.csv'),('faint','faint.csv')):
    for r in pd.read_csv(f'{R}/lists/{l}').drop_duplicates('name').itertuples():
        f=f'{R}/ztf_{s}/{r.name}.json.gz'
        if not os.path.exists(f): continue
        o=dict(set=s,name='SDSS J'+r.SDSS,ra=r.ra,dec=r.dec,z=r.z,i_sdss=r.imag)
        for b,k,fl,t,m,q in ztf(f):
            a,c=(t>=A[0])&(t<A[1]),(t>=B[0])&(t<B[1]); n=min(a.sum(),c.sum())
            if n>=10 and n>o.get('n_'+b,0): o['n_'+b]=n; o[b+'_1819']=round(np.median(m[a]),4); o[b+'_2425']=round(np.median(m[c]),4)
        Q.append(o)
Q=pd.DataFrame(Q); Q[['n_g','n_r','n_i']]=Q[['n_g','n_r','n_i']].astype('Int64'); Q.to_csv('comparison_light.csv',index=False)
# 5b. every ZTF source within 60 arcsec of the quasar on the same detector (field 443), the same two windows
o=json.load(gzip.open(f'{R}/field.json.gz')); Q=[]
for k,v in o.items():
    m=v['meta']; t=np.array([p['mjd'] for p in v['lc']]); y=np.array([p['mag'] for p in v['lc']]); a,c=(t>=A[0])&(t<A[1]),(t>=B[0])&(t<B[1])
    if m['fieldid']==443 and min(a.sum(),c.sum())>=8: Q.append(dict(band=m['filter'][1],ra=round(m['coord']['ra'],5),dec=round(m['coord']['dec'],5),sep_arcsec=round(3600*np.hypot((m['coord']['ra']-331.188632)*np.cos(np.radians(.528)),m['coord']['dec']-.528292),1),mag_1819=round(np.median(y[a]),4),mag_2425=round(np.median(y[c]),4)))
pd.DataFrame(Q).sort_values(['band','sep_arcsec']).to_csv('field_stars.csv',index=False)
# 6. comparison quasars, spectra: first SDSS and last DESI spectrum, median flux in three rest-frame windows
Q=[]
for s,l in(('bright','bright.csv'),('faint','faint.csv'),('MgII_BAL','bal.csv')):
    for r in pd.read_csv(f'{R}/lists/{l}').drop_duplicates('name').itertuples():
        F=sorted(glob.glob(f'{R}/specs_{s[-3:].lower() if s=="MgII_BAL" else s}/{r.name}_*.npz')); a=[f for f in F if '_SDSS-' in f]; c=[f for f in F if '_DESI-' in f]
        if not a or not c: continue
        o=dict(set=s,name='SDSS J'+r.SDSS.strip(),ra=r.ra,dec=r.dec,z=r.z)
        for t,f in(('sdss',a[0]),('desi',c[-1])):
            w,x,v=spec(f); o['date_'+t]=os.path.basename(f)[len(r.name)+1:][:10]
            for k,(p,q) in WIN.items(): o[f'{k}_{t}']=round(window(w,x,p,q,r.z),4)
        Q.append(o)
pd.DataFrame(Q).to_csv('comparison_spectra.csv',index=False)
