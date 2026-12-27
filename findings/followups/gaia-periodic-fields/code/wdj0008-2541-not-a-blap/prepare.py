"""Makes brightness.csv (every single measurement on one clock) and colours.csv (ten catalogue brightnesses and what model stars would show). Needs the raw downloads; check.py does not.
usage: prepare.py <folder with the raw files> <folder with model spectra> <folder with filter curves> <output folder>
raw files: gaia_epoch.parquet (ESA Gaia DR4 epoch photometry of the star), ztf_irsa.csv (IRSA light-curve service), ps1_det.csv (MAST, Pan-STARRS1 DR2 detections), sm_phot.csv (SkyMapper DR4 photometry joined with images), nsc_meas.csv (NOIRLab Source Catalog DR2 measurements), Table_DA, Table_DB (Montreal white dwarf colours)"""
import sys,csv,glob,numpy as np,duckdb
from astropy.time import Time; from astropy.coordinates import SkyCoord,EarthLocation; import astropy.units as u
from astropy.utils import iers; iers.conf.auto_download=False; iers.conf.iers_degraded_accuracy='warn'
RAW,MOD,FLT,OUT=sys.argv[1:5]; C=SkyCoord(2.185664*u.deg,-25.695222*u.deg)
SITE=dict(ps1=EarthLocation.from_geodetic(-156.2571,20.7082,3052),skymapper=EarthLocation.from_geodetic(149.0661,-31.2772,1163),decam=EarthLocation.from_geodetic(-70.8065,-30.1690,2207),ztf=EarthLocation.from_geodetic(-116.863,33.356,1712))
def bary(mjd,site): t=Time(np.asarray(mjd,float),format='mjd',scale='utc',location=SITE[site]); return (t.tdb+t.light_travel_time(C,'barycentric')).jd
rows=[]
def add(survey,band,t,mag,err):
    for a,b,c in zip(t,mag,err): rows.append((survey,band,a,b,c))
# Gaia: barycentric TCB days from JD 2455197.5 -> TDB (IAU 2006 resolution B3)
g=duckdb.sql(f"select * from '{RAW}/gaia_epoch.parquet' where source_id=2335510753509244032 and g_flux is not null order by g_obs_time").fetchnumpy()
jd=np.asarray(g['g_obs_time'],float)+2455197.5; jd=jd-1.550519768e-8*(jd-2443144.5003725)-6.55e-5/86400
bad=np.array([sum((int(w)&0x110)!=0 for w in x[:10]) for x in g['phot_ccd_proc_flags']]); print('Gaia visits',len(jd),'with flagged CCDs',int((bad>0).sum()),'with a bad transit flag',int(((np.asarray(g['transit_proc_flags'])&0xF800)!=0).sum()))
f=np.asarray(g['g_flux'],float); add('gaia','G',jd,np.asarray(g['g_mag'],float),1.0857*np.asarray(g['g_flux_error'],float)/f)
# ZTF: UTC start of a 30 s exposure (mjd) -> middle -> barycentre
z=[r for r in csv.DictReader(open(RAW+'/ztf_irsa.csv')) if int(r['catflags'])==0]; print('ZTF rows, catflags 0:',len(z))
for oid in sorted({r['oid'] for r in z}):
    r=[x for x in z if x['oid']==oid]; t=bary([float(x['mjd'])+15/86400 for x in r],'ztf'); h=np.array([float(x['hjd']) for x in r]); print('  object',oid,r[0]['filtercode'],len(r),'my barycentre time minus IRSA hjd (s): %.0f to %.0f'%(((t-h)*86400).min(),((t-h)*86400).max()))
    add('ztf',r[0]['filtercode'][1]+('' if int(r[0]['field'])<1000 else '2'),t,[float(x['mag']) for x in r],[float(x['magerr']) for x in r])
# Pan-STARRS: middle of the exposure
p=[r for r in csv.DictReader(open(RAW+'/ps1_det.csv')) if r['objID']=='77160021856566048' and float(r['psfFlux'] or 0)>0]; q=[r for r in p if float(r['psfQfPerfect'])>.85 and 1<=int(r['filterID'])<=4]; print('Pan-STARRS detections',len(p),'kept',len(q))
for k,b in enumerate('griz',1): r=[x for x in q if int(x['filterID'])==k]; F=np.array([float(x['psfFlux']) for x in r]); add('ps1',b,bary([float(x['obsTime']) for x in r],'ps1'),-2.5*np.log10(F/3631),1.0857*np.array([float(x['psfFluxErr']) for x in r])/F)
# SkyMapper: start of the exposure + half its length
s=[r for r in csv.DictReader(open(RAW+'/sm_phot.csv')) if r['mag_psf']]; print('SkyMapper rows',len(s))
for b in 'uvgr': r=[x for x in s if x['filter']==b]; add('skymapper',b,bary([float(x['date'])+float(x['exp_time'])/172800 for x in r],'skymapper'),[float(x['mag_psf']) for x in r],[float(x['e_mag_psf']) for x in r])
n=list(csv.DictReader(open(RAW+'/nsc_meas.csv'))); print('DECam 2014 rows',len(n))
for b in 'gr': r=[x for x in n if x['filter']==b]; add('decam',b,bary([float(x['mjd'])+float(x['exptime'])/172800 for x in r],'decam'),[float(x['mag_aper4']) for x in r],[float(x['magerr_aper4']) for x in r])
with open(OUT+'/brightness.csv','w') as o:
    o.write('survey,band,bjd_tdb,mag,err\n'); o.writelines(f'{a},{b},{t:.6f},{m:.4f},{e:.4f}\n' for a,b,t,m,e in rows)
print('brightness.csv',len(rows))
# --- colours: catalogue AB magnitudes, dust per E(B-V)=1, model surface brightness
OBS=[('GALEX FUV','GALEX.FUV',17.2331,.0386,41),('GALEX NUV','GALEX.NUV',17.9193,.0317,42),('SkyMapper u','SkyMapper.u',18.7513,.0387,43),('SkyMapper v','SkyMapper.v',19.0203,.0453,44),('SkyMapper g','SkyMapper.g',19.5218,.0226,45),('SkyMapper r','SkyMapper.r',19.9637,.0154,46),('Pan-STARRS g','PS1.g',19.4524,.0207,30),('Pan-STARRS r','PS1.r',19.9541,.0238,31),('Pan-STARRS i','PS1.i',20.3877,.0191,32),('Pan-STARRS z','PS1.z',20.6611,.0506,33)]
from dust_extinction.parameter_averages import F99
c=2.99792458e18; h,kB=6.62607015e-27,1.380649e-16; filt={o[1]:np.loadtxt(f'{FLT}/{o[1]}.dat') for o in OBS}
def ab(w,f,name):          # f per unit wavelength at the star's surface; photon-weighted AB magnitude
    a=filt[name]; s=np.interp(w,a[:,0],a[:,1],left=0,right=0); return -2.5*np.log10(np.trapezoid(f*s*w,w)/np.trapezoid(s/w,w)/c)-48.6
w=np.arange(1251,10999,2.); planck=lambda T:np.pi*2*h*2.99792458e10**2/(w*1e-8)**5/np.expm1(h*2.99792458e10/(w*1e-8*kB*T))*1e-8
k=F99(Rv=3.1)(1e4/w/u.micron); M={}
for T in (20,25,30,35,40,45,50,60,70,80,90,100,120,150): M[f'blackbody_{T}']=[ab(w,planck(T*1e3),o[1]) for o in OBS]
for g in ('6.00','7.00','8.00'):
    for T in (30,35,40,45,50,60,70,80,100,120,150): z=np.load(f'{MOD}/tmap2_{T}000_{g}.npz'); M[f'tmap{g[0]}_{T}']=[ab(z['w'],z['f'].astype(float),o[1]) for o in OBS]
def montreal(fn,lg):       # absolute magnitudes for the model's own radius -> surface brightness
    for l in open(fn):
        try: v=[float(x) for x in l.split()]
        except ValueError: continue
        if len(v)>=49 and v[1]==lg and v[0]>=20000: R=np.sqrt(6.6743e-8*v[2]*1.98841e33/10**lg); yield v[0],[v[o[4]]+5*np.log10(R/(10*3.0856776e18)) for o in OBS]
for fn in ('DA','DB'):
    for T,m in montreal(f'{RAW}/Table_{fn}',8.0): M[f'montreal{fn}_{T/1000:g}']=m
A=[-2.5*np.log10(np.trapezoid(planck(8e4)*10**(-.4*3.1*.1*k)*np.interp(w,filt[o[1]][:,0],filt[o[1]][:,1],left=0,right=0)*w,w)/np.trapezoid(planck(8e4)*np.interp(w,filt[o[1]][:,0],filt[o[1]][:,1],left=0,right=0)*w,w))/.1 for o in OBS]
lam=[np.trapezoid(filt[o[1]][:,1]*filt[o[1]][:,0],filt[o[1]][:,0])/np.trapezoid(filt[o[1]][:,1],filt[o[1]][:,0]) for o in OBS]
with open(OUT+'/colours.csv','w') as o:
    o.write('band,wavelength_A,mag_ab,err,dust_per_ebv,'+','.join(M)+'\n')
    for i,x in enumerate(OBS): o.write(f'{x[0]},{lam[i]:.0f},{x[2]},{x[3]},{A[i]:.2f},'+','.join(f'{M[m][i]:.3f}' for m in M)+'\n')
print('colours.csv',len(M),'models')
