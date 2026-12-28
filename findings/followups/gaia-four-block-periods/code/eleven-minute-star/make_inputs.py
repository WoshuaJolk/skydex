"""How the tables were made from public files. Not needed to check the page. Put the files listed below in raw/ first; writes the tables into made/.
raw/ccd_<Gaia number>.csv   Gaia DR4 DataLink, EPOCH_PHOTOMETRY_CCD, for the star and its four neighbours
raw/astrometry.csv          Gaia DR4 DataLink, EPOCH_ASTROMETRY, for the star
raw/ztf.json                SNAD ZTF viewer, light curves near the star (their times are heliocentric already)
raw/ps1_det.csv             Pan-STARRS1 DR2 detections (MAST); their times are TAI
raw/gaia_source.parquet, raw/gspc.parquet   Gaia DR4 source table and synthetic photometry around the star
raw/vphas/*.fits            cut-outs of the VPHAS+ images (ESO archive), names g1 to g3, r1 to r5, u1 to u3
raw/filters/<name>.dat, raw/filters/zeropoints.txt   filter curves (SVO); raw/models/<teff>_<log g>_<metals>.npz with w (angstrom) and f: ATLAS9 and TMAP spectra (SVO)
"""
import csv,glob,json,os,sys,warnings,numpy as np,pandas as pd; warnings.filterwarnings('ignore')
from astropy.time import Time; from astropy.coordinates import SkyCoord,EarthLocation; import astropy.units as u; from astropy.io import fits; from astropy.wcs import WCS
csv.field_size_limit(10**8); os.makedirs('made',exist_ok=True); STAR=4103649803175021696; POS=SkyCoord(278.9481949*u.deg,-14.6809498*u.deg)
num=lambda s:np.array([np.nan if x.strip() in('NaN','null','') else float(x) for x in s.strip('()').split(',')])
def tdb(jd_tcb): return jd_tcb-1.550519768e-8*(jd_tcb-2443144.5003725)-2457000
def light():
    with open('made/gaia.csv','w') as o:
        o.write('star,bjd_tdb_minus_2457000,flux_over_median,error,visit\n')
        for lab,sid in (('target',STAR),('A',4103649803175018368),('B',4103649803175031424),('C',4103649803175018240),('D',4103649803175004800)):
            R=[]
            for r in csv.DictReader(open(f'raw/ccd_{sid}.csv')):
                t,f,e=num(r['af_obs_time']),num(r['af_flux']),num(r['af_flux_error']); q=num(r['phot_ccd_proc_flags']).astype(int)[1:10]; R+=[(tdb(2455197.5+t[j]),f[j],e[j],r['transit_id']) for j in range(9) if np.isfinite(t[j]) and np.isfinite(f[j]) and not q[j]&0x110]
            R.sort(); f=np.array([x[1] for x in R]); m=np.median(f); s=1.4826*np.median(abs(f-m)); R=[x for x in R if abs(x[1]-m)<5*s]; m=np.median([x[1] for x in R]); V={}
            for t,f,e,v in R: o.write('%s,%.7f,%.5f,%.5f,%d\n'%(lab,t,f/m,e/m,V.setdefault(v,len(V)+1)))
    P=EarthLocation.from_geodetic(-116.865*u.deg,33.3564*u.deg,1712*u.m); j=json.load(open('raw/ztf.json'))
    with open('made/ztf.csv','w') as o:
        o.write('band,bjd_tdb_minus_2457000,mag,error,night\n')
        for k in ('333113300127872','333213300182062'):
            a=np.array([(x['mjd'],x['mag'],x['magerr']) for x in j[k]['lc']]); a=a[np.argsort(a[:,0])]; T=Time(a[:,0],format='mjd',scale='utc',location=P); X=(T.tdb+T.light_travel_time(POS,kind='barycentric')-T.light_travel_time(POS,kind='heliocentric')).jd-2457000
            for t,(d,m,e) in zip(X,a): o.write('%s,%.7f,%.4f,%.4f,%d\n'%(j[k]['meta']['filter'][1],t,m,e,int(d)))
    P=EarthLocation.from_geodetic(-156.256*u.deg,20.708*u.deg,3055*u.m); R={}
    for r in csv.DictReader(open('raw/ps1_det.csv')):
        if r['objID']=='90382789481743197' and float(r['psfFlux'])>0 and float(r['psfQfPerfect'])>.85: R.setdefault('grizy'[int(r['filterID'])-1],[]).append((float(r['obsTime']),float(r['psfFlux']),float(r['psfFluxErr'])))
    with open('made/ps1.csv','w') as o:
        o.write('band,bjd_tdb_minus_2457000,flux_over_median,error\n')
        for b,v in R.items():
            a=np.array(sorted(v)); m=np.median(a[:,1]); k=abs(a[:,1]/m-1)<.15
            if k.sum()<4: continue
            T=Time(a[k,0],format='mjd',scale='tai',location=P); t=(T.tdb+T.light_travel_time(POS,kind='barycentric')).jd-2457000
            for x in zip(t,a[k,1]/m,a[k,2]/m): o.write('%s,%.6f,%.4f,%.4f\n'%(b,*x))
def places():
    V=[]
    for r in csv.DictReader(open('raw/astrometry.csv')):
        if r['obs_time_bary_corr'] in ('','null','NaN') or not r['centroid_pos_al']: continue
        t=tdb(2455197.5+(np.array([int(x) for x in r['obs_time_tcb'].strip('()').split(',')])+float(r['obs_time_bary_corr']))/8.64e13); y,e,a=num(r['centroid_pos_al']),num(r['centroid_pos_error_al']),num(r['scan_pos_angle']); k=np.array([x.strip()=='true' for x in r['used_by_agis_al'].strip('()').split(',')])&np.isfinite(y)&np.isfinite(e)
        if k.sum()<3: continue
        w=e[k]**-2; k=np.flatnonzero(k)[abs(y[k]-(w@y[k])/w.sum())<5*np.maximum(e[k],1)]; w=e[k]**-2; V.append(((w@t[k])/w.sum(),(w@a[k])/w.sum() if np.ptp(a[k])<1 else a[k][0],float(r['parallax_factor_al']),(w@y[k])/w.sum(),np.hypot(w.sum()**-.5,.10)))      # 0.10 mas: extra scatter that makes chi-square per degree of freedom 1
    np.savetxt('made/positions.csv',V,delimiter=',',header='bjd_tdb_minus_2457000,scan_angle_deg,parallax_factor,along_scan_mas,error_mas',comments='',fmt='%.6f')
def field():
    g=pd.read_parquet('raw/gaia_source.parquet').drop_duplicates('source_id').set_index('source_id'); s=pd.read_parquet('raw/gspc.parquet').set_index('source_id'); sep=np.hypot((g.ra-278.9481949)*np.cos(np.radians(14.681)),g.dec+14.6809498)*60
    q=g[(sep<5)&(g.index!=STAR)&((g.parallax+.04)/g.parallax_error>5)&g.ag.notna()&(g.ruwe<1.4)][['parallax','parallax_error','ag']].astype(float); q['s']=sep; q=q.round(4).sort_values('parallax',ascending=False); q.columns=['parallax_mas','parallax_error_mas','A_G','separation_arcmin']; q.to_csv('made/dust_stars.csv',index_label='gaia_dr4_source_id')
    A,NB={},{}; pm=lambda c:np.nan_to_num(g[c].astype(float)); sub=np.arange(-.4,.41,.2)
    for p in sorted(glob.glob('raw/vphas/*.fits')):          # aperture 0.85 arcsec, sky from a ring
        h=fits.open(p); H=h[1].header; im=h[1].data.astype(float); dt=(H.get('MJD-OBS',h[0].header.get('MJD-OBS'))-57936)/365.25; X,Y=WCS(H).all_world2pix(g.ra+pm('pmra')*dt/3.6e6/np.cos(np.radians(g.dec)),g.dec+pm('pmdec')*dt/3.6e6,0); ok=(X>25)&(Y>25)&(X<im.shape[1]-26)&(Y<im.shape[0]-26); ids=g.index.values[ok]; X,Y,G=X[ok],Y[ok],g.phot_g_mean_mag.values[ok].astype(float); px=3600*np.hypot(H['CD1_1'],H['CD2_1']) if 'CD1_1' in H else .2133; o=[]
        for i in np.argsort(G)[:400]:
            j,k=int(round(Y[i])),int(round(X[i])); a=im[j-4:j+5,k-4:k+5]; a=np.clip(a-np.median(im[j-12:j+13,k-12:k+13]),0,None)
            if 15.5<G[i]<18 and a.max()<=40000 and a.sum()>=500: yy,xx=np.mgrid[j-4:j+5,k-4:k+5]; o.append(((a**2*xx).sum()/(a**2).sum()-X[i],(a**2*yy).sum()/(a**2).sum()-Y[i]))
        dx,dy=np.median(o,0); m={}
        for i,sid in enumerate(ids):
            x,y=X[i]+dx,Y[i]+dy; j,k=int(round(y)),int(round(x)); a=im[j-22:j+23,k-22:k+23]; yy,xx=np.mgrid[j-22:j+23,k-22:k+23]; W=np.mean([[np.hypot(xx+c-x,yy+d-y)<.85/px for c in sub] for d in sub],(0,1)); rr=np.hypot(xx-x,yy-y); ring=a[(rr>14)&(rr<21)]; sky=np.median(ring); f=(W*(a-sky)).sum(); e=1.4826*np.median(abs(ring-sky))*np.sqrt(W.sum()); d=np.hypot(X-X[i],Y-Y[i])*px; NB[sid]=max(NB.get(sid,0),int(((d>0)&(d<2.6)&(G<G[i]+2.5)).sum()))
            if a[19:26,19:26].max()<=40000 and f>=5*e: m[sid]=H['PHOTZP']-2.5*np.log10(f)
        A[os.path.basename(p)[:2]]=pd.Series(m); print(p,len(m),flush=True)
    M=pd.DataFrame(A); NB=pd.Series(NB); sgr=s.g_sdss_mag-s.r_sdss_mag; K={}
    for c in M:
        b=c[0]
        if b=='u': continue
        q=pd.DataFrame(dict(d=s[b+'_sdss_mag']-M[c],gr=sgr,ok=s[b+'_sdss_flag'].astype(float),m=s[b+'_sdss_mag'],nb=NB)).dropna(); q=q[(q.ok==1)&(q.m<18)&(q.nb==0)]; k=np.ones(len(q),bool)
        for _ in range(6): z=np.polyfit(q.gr[k],q.d[k],1); r=q.d-np.polyval(z,q.gr); k=(abs(r)<3*1.4826*np.median(abs(r[k]))).values
        K[c]=z
    gr=M.g1-M.r1
    for _ in range(4): B={b:pd.concat([M[c]+np.polyval(K[c],gr) for c in K if c[0]==b],axis=1).median(axis=1) for b in 'gr'}; gr=B['g']-B['r']
    for c in ('u1','u2','u3'): z=(s.u_sdss_mag-M[c]-(.031*sgr-.005)).dropna(); print(c,'zero point %.3f from %d stars, scatter %.3f; the star has u %.3f'%(z.median(),len(z),z.std(),M[c][STAR]+z.median()))      # .031*sgr-.005: u(SDSS)-u(VPHAS+) of model stars
    F=pd.DataFrame(dict(u_minus_g=M[['u1','u2']].mean(axis=1)+.305-B['g'],g_minus_r=gr,g=B['g'],nb=NB)).dropna(); F=F[(F.g<20)&((F.nb==0)|(F.index==STAR))]; F['target']=(F.index==STAR).astype(int); F.drop(columns='nb').round(3).to_csv('made/colours_field.csv',index_label='gaia_dr4_source_id')
def models():
    from dust_extinction.parameter_averages import F99
    C=2.99792458e18; W=np.concatenate([np.arange(3000,11000,5.),np.arange(11000,25500,25.)]); I=lambda y:np.trapezoid(y,W); names=['gaia_G','vphas_u','sdss_g','sdss_r','ps1_g','ps1_r','ps1_i','ps1_z','ukidss_K']; B={}
    for n in names: q=np.loadtxt(f'raw/filters/{n}.dat'); B[n]=np.interp(W,q[:,0],q[:,1],left=0,right=0)
    zk=float(open('raw/filters/zeropoints.txt').read().split()[-1]); kl=np.array([F99(Rv=3.1)(1e4/x/u.micron) for x in W])
    with open('made/models.csv','w') as o:
        o.write('teff_K,log_g,metals,ebv,'+','.join(names)+'\n')
        for T,g,m,p in sorted((int(b[0]),float(b[1]),float(b[2]),p) for p in glob.glob('raw/models/*.npz') for b in [os.path.basename(p)[:-4].split('_')]):
            z=np.load(p); s=np.where(W<=z['w'].max(),np.interp(W,z['w'],z['f'].astype(float)),np.nan)
            for e in np.arange(0,1.401,.02):
                f=s*10**(-.4*3.1*e*kl); v=[-2.5*np.log10(I(np.where(B[n]>0,f,0)*B[n]*W)/I(B[n]*C/W))-48.6-(2.5*np.log10(3631/zk) if n=='ukidss_K' else 0) for n in names]; o.write('%d,%s,%s,%.2f,'%(T,g,m,e)+','.join('%.3f'%x if np.isfinite(x) else '' for x in v)+'\n')
if __name__=='__main__':
    for n in sys.argv[1:] or ('light','places','field','models'): globals()[n]()
