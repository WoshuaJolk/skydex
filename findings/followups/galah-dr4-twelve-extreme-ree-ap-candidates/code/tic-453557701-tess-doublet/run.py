"""Reproduce the S64/S65 test in an empty working directory (Python 3.12)."""
import argparse, csv, hashlib, os
from pathlib import Path
import numpy as np
from astropy.io import fits
from pulse import (CANDIDATE, POSITIVE, STARS, LOCAL, TIC_DR3, RED_DR3, Series,
                   amplitude, blind, diagnostic, fit, linear, read_gaia, spectrum, stack, T0)
from fetch import fetch, stamp
from checks import sign_test, sandwich, loc_bootstrap, injection_test, independent_photometry, registration

def guard():
    stop=os.getenv('ASTRO_STOP_FILE')
    if stop and Path(stop).exists(): raise SystemExit('Stopped at checkpoint')
def clean(value):
    if isinstance(value,(float,np.floating)): return f'{value:.8f}'
    return value
def write(path,names,rows):
    with path.open('w',newline='') as h:
        out=csv.writer(h,lineterminator='\n')
        out.writerow(names.split())
        out.writerows([[clean(v) for v in row] for row in rows])
    print(path,flush=True)
def digest(path):
    with fits.open(path) as hd:
        h=hashlib.sha256()
        for col,dtype in [('TIME','<f8'),('TIMECORR','<f4'),('QUALITY','<i4'),('FLUX','<f4')]:
            x=np.array(hd[1].data[col],dtype=dtype)
            if x.dtype.kind=='f': x[np.isnan(x)]=np.nan
            h.update(x.tobytes())
        return h.hexdigest()

def run(data,out,make_plot):
    out.mkdir(exist_ok=True,parents=True)
    series=[Series(data,CANDIDATE,s) for s in STARS[CANDIDATE][2]]
    # Two strongest components in the sub-Nyquist band of the repeated signal.
    freqs,a,score=blind(series)
    t,y,err=stack(series)
    first,_,res,score1=fit(t,y,err,[freqs[0]])
    print('frequencies',freqs,'semiamplitudes',abs(a),'scores',score1,score,flush=True)
    scans=[]
    for tid,(ra,dec,sectors) in STARS.items():
        for sec in sectors:
            guard()
            obj=Series(data,tid,sec)
            g,amp,noise,k=spectrum(obj.t,obj.y)
            aa,rr=diagnostic(obj.t,obj.y,freqs)
            scans.append([tid,sec,obj.cam,obj.ccd,len(obj.t),g[k],amp[k]/noise[k],
                          *(abs(aa)/rr),digest(stamp(data,tid,sec))])
    write(out/'scan.csv','identifier sector camera ccd accepted highest_per_d highest_SNR F1_SNR F2_SNR sha256',scans)
    aliases=[];ancillary=[];photometry=[];spatial=[];transfers=[];spatial_samples=[]
    lean=[];registration_rows=[]
    for s in series:
        guard()
        alts=dict(s.alternative())
        alts.update(independent_photometry(data,s))
        lean.append(alts['control_PCs_no_core'])
        for name,v in alts.items():
            aa,rr=diagnostic(s.t,v,freqs)
            photometry.append([s.sec,name,*abs(aa),rr,*(abs(aa)/rr),*(np.angle(aa)/(2*np.pi))])
        registration_rows.append(registration(s,freqs))
        xys=s.gaia_xy()
        q=dict(zip(xys,s.score_map(freqs,np.array(list(xys.values())))))
        rival=max([k for k in q if k!=TIC_DR3],key=q.get)
        off,peak,rad,samples=loc_bootstrap(s,freqs)
        spatial_samples.append(samples)
        spatial.append([s.sec,*off,np.linalg.norm(off),*rad,peak,q[TIC_DR3],q[RED_DR3],rival,q[rival]])
        for row in injection_test(s):
            transfers.append([s.sec,*row])
        # Test each frequency after subtracting the companion fitted jointly.
        from pulse import freq_design
        X=freq_design(s.t,freqs)
        B=np.linalg.lstsq(X,s.R,rcond=None)[0]
        original=s.R
        for j in (0,1):
            other=[1-j,3-j]
            s.R=original-X[:,other]@B[other]
            off,peak=s.best_offset([freqs[j]])
            ancillary.append([s.sec,j+1,*off,peak,s.score_map([freqs[j]],s.xy)[0]])
        s.R=original
    write(out/'checks.csv','sector method A1 A2 local_noise SNR1 SNR2 phase1_cycles phase2_cycles',photometry)
    write(out/'spatial.csv','sector east_arcsec north_arcsec separation_arcsec r68 r95 r99 best_score target_score bright_neighbor_score best_other_dr3 best_other_score',spatial)
    write(out/'registration.csv','sector shift_x_px shift_y_px target_score bright_neighbor_score best_other_dr3 best_other_score',registration_rows)
    write(out/'individual.csv','sector mode east_arcsec north_arcsec best_score target_score',ancillary)
    write(out/'transfer.csv','sector injected_source draws transfer_p05 p50 p95 nulled_p05 nulled_p50 nulled_p95',transfers)
    for label,ts in [('PRF',stack(series)),('control_PCs_no_core',stack(series,lean)),
                      ('header_times',stack(series,original=True)),
                      ('S64',stack(series[:1])),('S65',stack(series[1:]))]:
        for alias,trial in [('base',freqs),('432-minus',432-freqs),('432-plus',432+freqs)]:
            fv,av,_,q=fit(*ts,trial)
            aliases.append([label,alias,*fv,*abs(av),q])
    write(out/'aliases.csv','data fit f1_per_d f2_per_d A1_e_per_s A2_e_per_s reduction',aliases)
    errors=[sandwich(t,y,err,freqs,bl) for bl in (.125,.25,1.)]
    write(out/'errors.csv','block_days A1_err A2_err f1_err f2_err diff_err',errors)
    tests=[]
    for block in (.25,1.):
        for label,v in [('original',y),('residual',res)]:
            tests.append([label,*sign_test(t,v,err,block=block,stop=guard)])
    write(out/'nulls.csv','data days n_draws max_affine_error_s peak_per_day observed_max randomized_max exceedances',tests)
    if make_plot:
        guard()
        from figure import draw
        draw(series,freqs,a,lean,spatial,spatial_samples,out)
if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--data',type=Path,default=Path('tic453557701_run/data'))
    parser.add_argument('--out',type=Path,default=Path('tic453557701_run/results'))
    parser.add_argument('--offline',action='store_true')
    parser.add_argument('--no-plot',action='store_true')
    args=parser.parse_args()
    guard()
    if not args.offline: fetch(args.data)
    run(args.data,args.out,not args.no_plot)
