# calcium H+K index and header speeds from the public one-dimensional spectra
import csv,glob,re,numpy as np
from astropy.io import fits
from concurrent.futures import ProcessPoolExecutor
c=299792.458
def tri(w,f,c0,fw): k=np.clip(1-abs(w-c0)/fw,0,None); return (f*k).sum()/k.sum()
def box(w,f,c0,b): m=abs(w-c0)<b/2; return f[m].mean()
def job(r):
    h=fits.open(f"sp/{r['dp_id']}.fits"); H={**h[0].header}; [H.update(x.header) for x in h[1:]]; d=h[1].data; n=[x.upper() for x in d.names]
    g=lambda *a:np.ravel(d[d.names[[n.index(k) for k in a if k in n][0]]]).astype(float)
    w=g('WAVE'); f=g('FLUX'); air='air' in str(H.get('TUCD1','')).lower() or True
    if np.median(w)<1500: w=w*10
    rv=next((float(H[k]) for k in('ESO QC CCF RV','ESO DRS CCF RVC','HIERARCH ESO QC CCF RV') if k in H and abs(float(H[k]))<1e3),np.nan)
    er=float(H.get('ESO QC CCF RV ERROR',H.get('ESO DRS CCF NOISE',np.nan))); fw=float(H.get('ESO QC CCF FWHM',H.get('ESO DRS CCF FWHM',np.nan))); bis=float(H.get('ESO QC CCF BIS SPAN',np.nan)); bjd=float(H.get('ESO QC BJD',H.get('ESO DRS BJD',2400000.5+float(r['t_min']))))
    vac='vac' in str(H.get('TUCD1','')).lower() or 'vac' in repr(H.get('SPECSYS','')).lower(); z=1+23.2/c
    m=(w>3880)&(w<4020); W=w[m]/z; F=f[m]
    # CORALIE files are in vacuum wavelengths, HARPS files in air
    q=(W>3929)&(W<3940); dip=(W[q]*np.clip(np.median(F[q])-F[q],0,None)).sum()/np.clip(np.median(F[q])-F[q],0,None).sum(); s=1.00028 if r['instrument_name']=='CORALIE' else 1; W=W/s
    S=(tri(W,F,3968.470,1.09)+tri(W,F,3933.664,1.09))/(box(W,F,3901.07,20)+box(W,F,4001.07,20))
    q=(W>3960)&(W<3990); ha=(w/z/s>6540)&(w/z/s<6585); A=w[ha]/z/s; B=f[ha]
    Ha=box(A,B,6562.81,1.6)/(np.median(B[(A>6545)&(A<6555)])+np.median(B[(A>6575)&(A<6583)]))*2
    # noise from the scatter of the calcium core windows
    u=abs(W-3933.664)<1.09; return [r['instrument_name'],r['dp_id'],round(bjd,5),rv,er,fw,bis,round(S,5),round(Ha,5),float(r['snr']),H.get('PROCSOFT',''),round(dip,2),H.get('ESO QC CCF MASK',''),H.get('ESO INS MODE',H.get('ESO DPR TYPE',''))]
if __name__=='__main__':
    R=[r for r in csv.DictReader(open('obs.csv')) if r['instrument_name'] in('CORALIE','HARPS')]
    with ProcessPoolExecutor(8) as p: O=list(p.map(job,R))
    w=csv.writer(open('ca.csv','w'),lineterminator='\n'); w.writerow('inst,dp_id,bjd,rv,err,fwhm,bis,S,Ha,snr,soft,dip,mask,mode'.split(',')); w.writerows(O)
    for o in O: print(*[x for i,x in enumerate(o) if i not in(1,)])
