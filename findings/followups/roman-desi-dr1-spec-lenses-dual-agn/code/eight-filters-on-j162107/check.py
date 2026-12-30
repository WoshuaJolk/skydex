"""Offline calculations. Run anywhere with numpy and pandas. No downloads."""
import argparse
from pathlib import Path
import numpy as np
import pandas as pd

ROOT=Path(__file__).resolve().parent
def table(name):
    return pd.read_csv(ROOT/(name+'.csv'))
def rms(d):
    return np.sqrt(np.mean(np.square(np.asarray(d))))
def diff(a,b):
    return -2.5*np.log10(a/b)
def diagnostic(t,a,b,label):
    d=diff(t[a],t[b])
    g=d.groupby([t.det,t.band]).median().unstack()
    s=g[['f106','f184']].dropna()
    v=s.f106-s.f184
    print(label, 'valid measurements',int(d.count()), 'paired detectors',len(s),
          'reversal',int(((s.f106>0)&(s.f184<0)).sum()),
          'median / min / max',v.median().round(4),v.min().round(4),v.max().round(4))
    return g.median()
def offset(ra,dec):
    return np.array([(ra-245.279947)*3600*np.cos(np.deg2rad(55.687146)),(dec-55.687146)*3600])
def main(write):
    p=table('pair')
    keys=['band','visit','det','exp']
    assert not p.duplicated(keys).any() and len(p)==288 and p.det.nunique()==9
    assert (p.groupby(['band','det']).size()==4).all() and (p.utc.str[:10]=='2026-10-28').all()
    assert (p[['A_psf_flux','B_psf_flux']]>0).all().all()
    good=p[p.filter(regex='psf_flags|warning_flags').eq(0).all(axis=1)]
    strict=p[p.filter(regex='flags').eq(0).all(axis=1)]
    f=sorted(p.band.unique())
    print('UTC',p.utc.min(),p.utc.max(),'bands',f)
    print('Retained counts',good.groupby('band').size().to_list())
    cat=diagnostic(good,'A_psf_flux','B_psf_flux','PSF primary')
    diagnostic(strict,'A_psf_flux','B_psf_flux','PSF all flags clear')
    diagnostic(p,'A_psf_flux','B_psf_flux','PSF unfiltered')
    for k in ['aper02_flux','aper04_flux']:
        diagnostic(p,'A_'+k,'B_'+k,k+' unfiltered')
    ref=table('parent').set_index('filt').loc[f]
    assert ref.targetid.eq(39633332836764409).all() and ref.det.eq(8).all()
    par=ref.ab_A-ref.ab_B
    ap=table('apertures')
    assert len(ap)==108 and not ap.duplicated(keys).any()
    assert len(ap.merge(p,on=keys))==108
    for r in ('20','30','40'):
        pix=diagnostic(ap,'A'+r,'B'+r,'Native aperture '+r)
        if r=='30': native=pix
    unflagged=ap[(ap.Adq==0)&(ap.Bdq==0)]
    diagnostic(unflagged,'A30','B30','Native R=0.30, no DQ bits within 0.35')
    for k,x in [('parent',par),('this analysis',cat)]:
        print(k,'F062 vs F158, F106 vs F184 (differences of band values)',
              round(x.f062-x.f158,4),round(x.f106-x.f184,4))
    y=pd.DataFrame(dict(band=f,nominal=[int(k[1:])/100 for k in f],psf=cat.reindex(f).values,
                        parent=par.reindex(f).values,pixels=native.reindex(f).values)).round(5)
    print(y.to_string(index=False))
    if write: y.to_csv(ROOT/'chart.csv',index=False)
    pd.testing.assert_frame_equal(y,table('chart'),check_exact=False,atol=1.e-7,rtol=0)
    a=np.stack([np.ones(8),np.log(y.nominal)],axis=1)
    print('RMS after free linear tilt in log wavelength',rms(cat-a@np.linalg.lstsq(a,cat,rcond=None)[0]))
    # Keep id values as integers above 2^53.
    c=table('controls').set_index('targetid')
    c=c[c.min_n>=4]
    assert c.index.is_unique and 39633332836764409 not in c.index
    st=c.spectype.eq('STAR')
    q=c.spectype.eq('QSO')
    samples={'stars':c[st],'QSO near z':c[q&c.z.between(1.55,1.85)],'all QSO':c[q]}
    def idx(z): return z.f184-(z.f158+z.f213)/2
    for label,t in samples.items():
        print(label,len(t),'F158 median',round(t.f158.median(),3),'F184 curvature',idx(t).agg(['min','median','max']).round(4).to_list())
    for n in 'AB':
        m=31.4-2.5*np.log10(good.groupby('band')[n+'_psf_flux'].median().loc[f])
        print(n,'F184 curvature',round(idx(m),4),'magnitudes',m.round(4).to_list())
        for label,t in samples.items():
            dm=t[f]-m
            err=dm.std(axis=1,ddof=0)
            best=err.idxmin()
            first=dm.iloc[:,:4]
            chosen=first.std(axis=1,ddof=0).idxmin()
            pred=dm.loc[chosen].values[4:]-first.loc[chosen].mean()
            print(n,label,'best',best,t.loc[best,'subtype'],'RMS',round(err.min(),5),
                  'below 0.04',t[err<.04].subtype.value_counts().to_dict(),
                  'short-filter choice',chosen,'long-filter RMS',round(rms(pred),5))
    # Per-band positions are relative to A so image-to-image frame shifts cancel.
    red=p[p.band.isin(['f146','f158','f184','f213'])]
    def rel(df,n): return np.array([(df[n+x]-df['A'+x]).median() for x in 'EN'])
    u=rel(p,'B')
    v=rel(red,'G')
    norm=np.linalg.norm
    print('AB, AG, BG, perpendicular G (arcsec)',np.round([norm(u),norm(v),norm(u-v),abs(np.linalg.det([u,v]))/norm(u)],5))
    desi=table('fiber')
    assert len(desi)==1 and desi.targetid.iloc[0]==39633332836764409
    row=desi.iloc[0]
    fib=offset(row.mean_fiber_ra,row.mean_fiber_dec)
    print('Spectral fit',row.spectype,row.z,row.zerr,'zwarn',row.zwarn,'fiber status',row.coadd_fiberstatus)
    print('Fiber distances',np.round([norm(fib-p[[x+'E',x+'N']].median().values) for x in 'AB'],4))
    ap['signal']=ap.G40-ap[['X40','Y40','Z40']].median(axis=1,skipna=False)
    print('G after same-radius subtraction, nJy')
    print(ap.groupby('band').signal.agg(['count','min','median','max',lambda t:(t>0).sum()]))
    g=ap.groupby(['det','band']).signal.median().unstack()
    color=diff(g.f106,g.f158).dropna()
    print('G aperture color by detector',color.round(4).to_dict(),'median',round(color.median(),4))
    ls=table('optical')
    for b in 'grz':
        flux=ls['flux_'+b]
        ls[b]=22.5+diff(flux,ls['mw_transmission_'+b])
        ls[b+'err']=2.5/np.log(10)/flux/np.sqrt(ls['flux_ivar_'+b])
    print('Legacy DR9 colors and statistical errors')
    print(pd.DataFrame(dict(ra=ls.ra,dec=ls.dec,gr=ls.g-ls.r,grerr=np.hypot(ls.gerr,ls.rerr),
          rz=ls.r-ls.z,rzerr=np.hypot(ls.rerr,ls.zerr))).round(6).to_string(index=False))
    la,lb=[ls.iloc[np.argmin(norm(offset(ls.ra,ls.dec).T-center,axis=1))] for center in [np.zeros(2),u]]
    sd=np.sqrt([1/la.ra_ivar+1/lb.ra_ivar,1/la.dec_ivar+1/lb.dec_ivar])*3.6e6
    sd[0]*=np.cos(np.deg2rad(55.687146))
    print('Roman minus DR9 B-A vector and DR9-only statistical errors (mas)',
          np.round(1000*(u-offset(lb.ra,lb.dec)+offset(la.ra,la.dec)),1),sd.round(1))
    print('Verified the source rows and chart.')
if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--write-chart',action='store_true')
    main(parser.parse_args().write_chart)
