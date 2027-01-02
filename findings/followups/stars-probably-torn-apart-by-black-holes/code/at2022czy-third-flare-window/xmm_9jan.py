"""Measure AT 2022czy in XMM-Newton observation 0991802401 (5 July 2026) once it is public (9 January 2027).

Run:  python xmm_9jan.py DATA_DIR
It downloads the public pipeline products (pn and MOS event lists, source list) from ESA, rejects background
flares, counts photons at the galaxy, compares with eight control circles at the same distance from the
pointing centre, and prints which written-down prediction fits.  No XMM software is needed.
Test on a public tidal disruption (AT 2018fyk):
      python xmm_9jan.py DATA_DIR --obs 0831790201 --ra 342.56704 --dec -44.86486
Needs numpy and astropy."""
import argparse, datetime, glob, json, os, tarfile, urllib.request
import numpy as np
from astropy.io import fits
from astropy.wcs import WCS
P=argparse.ArgumentParser(); P.add_argument('dir'); P.add_argument('--obs',default='0991802401')
P.add_argument('--ra',type=float,default=185.50471); P.add_argument('--dec',type=float,default=16.99556); P.add_argument('--out'); P.add_argument('--release',default=None,help='UTC date before which nothing is requested')
a=P.parse_args()
RELEASE={'0991802401':'2027-01-09'}            # proprietary until then: the script refuses to ask for it any earlier
rel=a.release or RELEASE.get(a.obs); today=datetime.datetime.now(datetime.timezone.utc).date().isoformat()
if rel and today<rel: raise SystemExit('%s is private until %s (today is %s); nothing was requested.'%(a.obs,rel,today))
d=os.path.join(a.dir,a.obs); os.makedirs(d,exist_ok=True)
AIO='https://nxsa.esac.esa.int/nxsa-sl/servlet/data-action-aio?obsno=%s&name=%s&level=PPS&extension=FTZ'
for kind in ('PIEVLI','MIEVLI','OBSMLI','OMCOMB'):
    f=os.path.join(d,kind+'.download')
    if os.path.exists(f): continue
    try:
        with urllib.request.urlopen(AIO%(a.obs,kind),timeout=600) as r:
            name=(r.headers.get('Content-Disposition') or '').split('filename=')[-1].strip('";'); body=r.read()
    except Exception as e:
        print(kind,'not available:',e); continue
    if body[:2]==b'\x1f\x8b' or body[:6]=='SIMPLE'.encode():
        open(os.path.join(d,os.path.basename(name)),'wb').write(body)
    elif name.endswith('.tar'):
        open(f,'wb').write(body)
        with tarfile.open(f) as t:
            for m in t.getmembers():
                if m.isfile() and m.name.endswith('.FTZ'): open(os.path.join(d,os.path.basename(m.name)),'wb').write(t.extractfile(m).read())
    else:
        print(kind,'answer is not data (still private?):',body[:150]); continue
    open(f,'ab').close()
evs=sorted(glob.glob(d+'/*IEVLI*.FTZ'))
if not evs: raise SystemExit('No event list yet: the observation is probably still private.')
def sky(h,i,j):
    c={k:h['REFX%s'%k[1:]] for k in ()}
    w=WCS(naxis=2)
    w.wcs.ctype=[h['REFXCTYP'],h['REFYCTYP']]; w.wcs.crpix=[h['REFXCRPX'],h['REFYCRPX']]
    w.wcs.crval=[h['REFXCRVL'],h['REFYCRVL']]; w.wcs.cdelt=[h['REFXCDLT'],h['REFYCDLT']]
    return w
# Encircled energy of the pn/MOS point-spread function on axis at ~1 keV (XMM Users' Handbook): 20" ~0.80, 30" ~0.87
RAD,EEF=20.,.80
res={}
for f in evs:
    with fits.open(f) as h:
        ev=h['EVENTS'].data; hd=h['EVENTS'].header; cam=hd['INSTRUME']; filt=hd.get('FILTER','?'); mode=hd.get('SUBMODE','?')
        if 'Imaging' not in hd.get('DATAMODE','IMAGING').title() : print(os.path.basename(f),'not imaging, skipped'); continue
        if len(ev)<100: continue
        w=sky(hd,0,0); x0,y0=w.all_world2pix([[a.ra,a.dec]],1)[0]; s=abs(w.wcs.cdelt[1])*3600
        t,x,y,pi,pat,fl,ccd=(np.asarray(ev[k]) for k in ('TIME','X','Y','PI','PATTERN','FLAG','CCDNR'))
        pn=cam=='EPN'
        hi=(pi>10000)&(pi<12000)&(pat==0) if pn else (pi>10000)&(pat==0)&((fl&0x766a0000)==0)
        r=np.hypot(x-x0,y-y0)*s; near=(r<15)&(pi<8000); 
        if near.sum()==0: near=r<60
        if near.sum()==0: print(cam,'galaxy not on the detector'); continue
        chip=np.bincount(ccd[near]).argmax()
        g=next((h[n].data for n in ('STDGTI%02d'%chip,'STDGTI') if n in h),None)
        live=next((hd[k] for k in ('LIVETI%02d'%chip,'LIVETIME') if k in hd),None); ont=next((hd[k] for k in ('ONTIME%02d'%chip,'ONTIME') if k in hd),None)
        T0,T1=(g['START'].min(),g['STOP'].max()) if g is not None else (t.min(),t.max())
        bins=np.arange(T0,T1+100,100.); b=np.histogram(t[hi],bins)[0]/100.
        cov=np.zeros(len(bins)-1)
        for u,v in zip(g['START'],g['STOP']): cov+=np.clip(np.minimum(v,bins[1:])-np.maximum(u,bins[:-1]),0,None)
        lim=max(.4 if pn else .35,0); ok=(b<lim*np.clip(cov/100,.01,1))&(cov>50)
        if cov[ok].sum()<.3*cov.sum():                     # very noisy orbit: fall back to clipping around the median and say so
            md=np.median(b[cov>50]); ok=(b<1.5*md+.1)&(cov>50); print(cam,'background above the usual limit; using 1.5 x median instead')
        good=cov[ok].sum()*live/ont
        it=np.clip(((t-T0)/100).astype(int),0,len(ok)-1); q=ok[it]&((pat<=4)&(fl==0) if pn else (pat<=12)&((fl&0x766a0000)==0))
        # control circles: same distance from the pointing centre, other position angles, no source there
        px,py=w.all_world2pix([[hd['RA_PNT'],hd['DEC_PNT']]],1)[0]; off=np.hypot(x0-px,y0-py); 
        soft=q&(pi>300)&(pi<2000); n=(soft&(r<RAD)).sum()
        ring=np.array([(x0+R/s*np.cos(k),y0+R/s*np.sin(k)) for R in (75,100,125) for k in np.linspace(0,2*np.pi,12,endpoint=False)])
        c=np.array([(soft&(np.hypot(x-u,y-v)*s<RAD)).sum() for u,v in ring]); allc=np.array([((fl==0)&(pi<12000)&(np.hypot(x-u,y-v)*s<RAD)).sum() for u,v in ring])
        keep=(allc>.5*np.median(allc))&(c<np.median(c)+4*np.sqrt(np.median(c)+1)); m,sd=c[keep].mean(),max(c[keep].std(ddof=1),np.sqrt(c[keep].mean()))
        rate=(n-m)/good/EEF; err=np.sqrt(n+sd**2/keep.sum())/good/EEF; ul=3*max(sd,1)/good/EEF
        dx=dy=np.nan
        k=soft&(r<15)
        if n-m>20:
            cx,cy=x0,y0
            for _ in range(20): kk=soft&(np.hypot(x-cx,y-cy)*s<12); cx,cy=x[kk].mean(),y[kk].mean()
            dx,dy=-(cx-x0)*s*np.sign(-w.wcs.cdelt[0]),(cy-y0)*s
        e=pi[q&(r<RAD)&(pi>200)&(pi<2000)]/1e3
        o=dict(camera=cam,filter=filt,mode=mode,good_s=round(good),total_s=round(ont or 0),offaxis_arcmin=round(off*s/60,2),counts=int(n),control_mean=round(m,1),control_sd=round(sd,1),n_control=int(keep.sum()),
               rate=round(rate,5),rate_05_2=round(((q&(r<RAD)&(pi>500)&(pi<2000)).sum()-np.median([(q&(pi>500)&(pi<2000)&(np.hypot(x-u,y-v)*s<RAD)).sum() for u,v in ring[keep][::3]]))/good/EEF,5),err=round(err,5),limit3=round(ul,5),hard_2_10=int((q&(r<RAD)&(pi>2000)&(pi<10000)).sum()),offset_E=round(dx,1),offset_N=round(dy,1),
               energies_keV=[round(float(v),2) for v in np.percentile(e,[10,25,50,75,90])] if len(e)>20 else [])
        lc=np.histogram(t[soft&(r<RAD)],np.linspace(T0,T1,11))[0]; o['tenths']=lc.tolist(); res[os.path.basename(f)]=o
        print(json.dumps(o))
for f in glob.glob(d+'/*OBSMLI*.FTZ'):
    with fits.open(f) as h:
        for u in h:
            n=getattr(u,'columns',None)
            if n is None or 'RA' not in n.names: continue
            D=u.data; r=np.hypot((D['RA']-a.ra)*np.cos(np.radians(a.dec)),D['DEC']-a.dec)*3600; i=np.argsort(r)[:3]
            for j in i:
                if r[j]<(15 if 'PN_1' in n.names else 4):
                    keys=[k for k in n.names if k in ('PN_1','PN_2','PN_3','EP_TOT','EP_TOT_FLUX','ERR_EP_TOT_FLUX','PN_OFFAX') or k.endswith(('_AB_MAG','_AB_MAG_ERR'))]
                    print('pipeline source %.1f" away:'%r[j],{k:float('%.4g'%D[k][j]) for k in keys if np.isfinite(D[k][j])})
pred=os.path.join(os.path.dirname(os.path.abspath(__file__)),'xmm_predictions.json')
if a.obs=='0991802401' and os.path.exists(pred):
    R=json.load(open(pred)); p=next((v for v in res.values() if v['camera']=='EPN'),None)
    if p:
        k={'Thin1':'thin','Medium':'medium','Thick':'thick'}.get(p['filter'].strip().title().replace(' ',''),'thin'); on=R['pn_rate_if_on'][k]; L=p['rate']/on*R['luminosity_if_on']
        print('\npn rate %.4f +- %.4f /s (3-sigma floor %.4f); 2023 level would give %.2f /s -> L(0.3-2 keV) = %.1e erg/s (%.3f of 2023)'%(p['rate'],p['err'],p['limit3'],on,L,p['rate']/on))
        seen=p['rate']>3*p['err'] and p['rate']>p['limit3']
        for s in R['scenarios']:
            if s['lo']<=(p['rate']/on if seen else 0)<s['hi']: print('FITS:',s['name'],'-',s['meaning'])
if a.out: json.dump(res,open(a.out,'w'),indent=1)
