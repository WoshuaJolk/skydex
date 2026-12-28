"""Photon weights from the 4FGL-DR4 source list, the Pass 8 point-spread functions (four PSF event types), the Galactic diffuse model and the isotropic tables. No Fermitools."""
import numpy as np, os
from astropy.io import fits
T=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); I=T+'/data/irf/'
class PSF:
    """density per steradian of the P8R3_SOURCE PSF for event type k (0..3), averaged over inclination with weights Aeff x flat in cos(theta)"""
    def __init__(s):
        h=fits.open(I+'psf_P8R3_SOURCE_V2_PSF.fits'); a=fits.open(I+'aeff_P8R3_SOURCE_V2_PSF.fits'); s.P=[]
        for k in range(4):
            r=h[f'RPSF_PSF{k}'].data[0]; sc=h[f'PSF_SCALING_PARAMS_PSF{k}'].data[0][0]; A=a[f'EFFECTIVE AREA_PSF{k}'].data[0]
            e=np.sqrt(r['ENERG_LO']*r['ENERG_HI']); ct=(r['CTHETA_LO']+r['CTHETA_HI'])/2; ae=np.sqrt(A['ENERG_LO']*A['ENERG_HI']); ac=(A['CTHETA_LO']+A['CTHETA_HI'])/2
            from scipy.interpolate import RegularGridInterpolator as R
            W=R((np.log10(ae),ac),np.asarray(A['EFFAREA'],'f8').T,bounds_error=False,fill_value=None)(np.stack(np.meshgrid(np.log10(e),ct,indexing='ij'),-1))
            W=np.clip(W,0,None)*(ct>0.4); W/=W.sum(1,keepdims=True); s.P.append((np.log10(e),W,{c:np.asarray(r[c],'f8').T for c in ('NCORE','NTAIL','SCORE','STAIL','GCORE','GTAIL')},np.asarray(sc,'f8')))
    def table(s,k,lE,rad):
        """density (1/sr) at log10 energies lE x separations rad (radians)"""
        le,W,q,c=s.P[k]; out=np.empty((len(lE),len(rad)))
        for n,x in enumerate(lE):
            i=np.clip(np.searchsorted(le,x)-1,0,len(le)-2); f=np.clip((x-le[i])/(le[i+1]-le[i]),0,1); SP=np.hypot(c[0]*(10**x/100)**c[2],c[1]); y=0
            for j,g in ((i,1-f),(i+1,f)):
                u=rad[:,None]/SP; K=lambda S,G:(1-1/G)/(2*np.pi*S**2)*(1+u**2/(2*G*S**2))**-G
                fc=1/(1+q['NTAIL'][j]*q['STAIL'][j]**2/q['SCORE'][j]**2); y=y+g*((fc*K(q['SCORE'][j],q['GCORE'][j])+(1-fc)*K(q['STAIL'][j],q['GTAIL'][j]))*W[j]).sum(1)
            out[n]=y/SP**2
        return out
def flux(r,E):
    """dN/dE (ph/cm2/s/MeV) of a 4FGL-DR4 row"""
    t=r['SpectrumType'].strip(); x=E/r['Pivot_Energy']
    if t=='PowerLaw': return r['PL_Flux_Density']*x**-r['PL_Index']
    if t=='LogParabola': return r['LP_Flux_Density']*x**(-r['LP_Index']-r['LP_beta']*np.log(x))
    d,b=r['PLEC_ExpfactorS'],r['PLEC_Exp_Index']; return r['PLEC_Flux_Density']*x**(-r['PLEC_IndexS']+d/b)*np.exp(d/b**2*(1-x**b))
def sep(ra1,d1,ra2,d2):
    a,b,c,d=map(np.radians,(ra1,d1,ra2,d2)); return 2*np.arcsin(np.sqrt(np.clip(np.sin((b-d)/2)**2+np.cos(b)*np.cos(d)*np.sin((a-c)/2)**2,0,1)))
_c={}
def cat():
    if 'c' not in _c: _c['c']=fits.open(T+'/data/cat/gll_psc_v35.fit')[1].data
    return _c['c']
def psf():
    if 'p' not in _c: _c['p']=PSF()
    return _c['p']
def iem():
    if 'g' not in _c:
        h=fits.open(I+'gll_iem_v07.fits',memmap=True); _c['g']=(h[0].data,h[0].header,np.array([x[0] for x in h[1].data],'f8'))
    return _c['g']
LE=np.arange(2.0,5.51,0.1); HALF=14.; PIX=0.25; N=int(2*HALF/PIX)+1
def ang(ra0,d0,ra,dec):
    """zenithal equidistant offsets (deg) of ra,dec from the centre"""
    s=sep(ra0,d0,ra,dec); a,b,c,d=map(np.radians,(ra0,d0,ra,dec)); pa=np.arctan2(np.sin(c-a)*np.cos(d),np.cos(b)*np.sin(d)-np.sin(b)*np.cos(d)*np.cos(c-a)); s=np.degrees(s); return s*np.sin(pa),s*np.cos(pa)
class ROI:
    """Model of the sky around ra0,d0. target: name of the 4FGL source (or None for the nearest); pos: position of the pulsar used for its own PSF."""
    def __init__(s,ra0,d0,target=None,skip=()):
        from astropy.coordinates import SkyCoord; import astropy.units as u
        from scipy.ndimage import map_coordinates; from scipy.signal import fftconvolve
        c=cat(); dd=np.degrees(sep(ra0,d0,c['RAJ2000'].astype('f8'),c['DEJ2000'].astype('f8'))); s.ra0,s.d0=ra0,d0
        s.i=int(np.argmin(dd)) if target is None else int([k for k in range(len(c)) if c['Source_Name'][k].replace('4FGL ','').strip()==target][0]); s.sepdeg=dd[s.i]; s.name=c['Source_Name'][s.i]
        s.src=[k for k in np.where(dd<12)[0] if k!=s.i and k not in skip]; s.row=c[s.i]
        g=(np.arange(N)-N//2)*PIX; X,Y=np.meshgrid(g,g,indexing='ij'); rr=np.radians(np.hypot(X,Y)); pa=np.arctan2(X,Y); b0=np.radians(d0)
        sd=np.sin(b0)*np.cos(rr)+np.cos(b0)*np.sin(rr)*np.cos(pa); de=np.arcsin(sd); ra=np.radians(ra0)+np.arctan2(np.sin(pa)*np.sin(rr)*np.cos(b0),np.cos(rr)-np.sin(b0)*sd)
        gal=SkyCoord(ra*u.rad,de*u.rad).galactic; D,h,Eg=iem(); lx=((gal.l.deg-h['CRVAL1']+180)%360-180)/h['CDELT1']+h['CRPIX1']-1; lx%=h['NAXIS1']; by=(gal.b.deg-h['CRVAL2'])/h['CDELT2']+h['CRPIX2']-1
        lEg=np.log10(Eg); cube=[]
        for x in LE:
            i=np.clip(np.searchsorted(lEg,x)-1,0,len(lEg)-2); f=(x-lEg[i])/(lEg[i+1]-lEg[i]); a=[np.log(np.clip(map_coordinates(np.asarray(D[j],'f8'),[by,lx],order=1,mode='nearest'),1e-40,None)) for j in (i,i+1)]; cube.append(np.exp(a[0]*(1-f)+a[1]*f))
        s.g=g; s.B=[]; s.S=[]; P=psf(); s.rad=np.radians(np.concatenate([[0],np.geomspace(0.01,25,240)])); om=np.radians(PIX)**2; fine=(np.arange(-3,4))/7*PIX
        rs=[c[k] for k in s.src]; off=[ang(ra0,d0,float(r['RAJ2000']),float(r['DEJ2000'])) for r in rs]; s.tab=[P.table(k,LE,s.rad) for k in range(4)]
        for k in range(4):
            iso=np.loadtxt(I+f'iso_P8R3_SOURCE_V3_PSF{k}_v1.txt'); isoE=np.exp(np.interp(LE*np.log(10),np.log(iso[:,0]),np.log(iso[:,1]))); m=[]
            for n,x in enumerate(LE):
                Kf=np.mean([np.interp(np.radians(np.hypot(X+a,Y+b)),s.rad,s.tab[k][n]) for a in fine[::2] for b in fine[::2]],0); Kf/=Kf.sum()
                b=fftconvolve(np.pad(cube[n],N//2,mode='edge'),Kf,mode='same')[N//2:-(N//2),N//2:-(N//2)]+isoE[n]; m.append(b)
            s.B.append(np.array(m))
        s.off=off; s.F=[np.array([flux(r,10**x) for x in LE]) for r in rs]; s.f0=np.array([flux(s.row,10**x) for x in LE])
        s.ext=[float(r['Conf_95_SemiMajor'])*0 for r in rs]
    def parts(s,ra,dec,lE,k,pos=None):
        """source and background densities (same units) for photons"""
        from scipy.ndimage import map_coordinates
        x,y=ang(s.ra0,s.d0,ra,dec); fe=(lE-LE[0])/0.1; S=np.zeros(len(ra)); B=np.zeros(len(ra)); lr=np.log(s.rad[1:])
        def dens(k_,r,fe_):   # PSF density at separation r (rad) and fractional energy index
            ir=np.interp(np.log(np.clip(r,s.rad[1],s.rad[-1])),lr,np.arange(1,len(s.rad))); return np.exp(map_coordinates(np.log(s.tab[k_]),[fe_,ir],order=1,mode='nearest'))
        p=pos or (s.ra0,s.d0)
        for q in range(4):
            m=k==q
            if not m.any(): continue
            f=fe[m]; il=lambda F:np.exp(np.interp(f,np.arange(len(LE)),np.log(np.clip(F,1e-60,None))))
            S[m]=il(s.f0)*dens(q,sep(p[0],p[1],ra[m],dec[m]),f)
            b=np.exp(map_coordinates(np.log(s.B[q]),[f,x[m]/PIX+N//2,y[m]/PIX+N//2],order=1,mode='nearest'))
            c=cat()
            for F,kk in zip(s.F,s.src): b+=il(F)*dens(q,sep(float(c['RAJ2000'][kk]),float(c['DEJ2000'][kk]),ra[m],dec[m]),f)
            B[m]=b
        return S,B
