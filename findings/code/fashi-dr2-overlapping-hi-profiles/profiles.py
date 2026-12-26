"""Repeat the channel accounting on 12 ALFALFA extractions in seven fields.

Archive files are identified by NED path and hash of uncompressed FITS bytes.
This is a one-dimensional interval check. It does not reproduce a survey cube.
"""
import gzip
import hashlib
import io
import numpy as np
import pandas as pd
from astropy.io import fits
from astropy.coordinates import SkyCoord
from survey import C,HERE,read,options,compare

PAIR=20260000105
EXAMPLE=331074

def archive(cache,obj):
    folder=cache/'profiles'
    filename=folder/f'{obj.agc}.fits.gz'
    if filename.exists():
        raw=filename.read_bytes()
    else:
        print('Downloading AGC',obj.agc,flush=True)
        assert obj.ned_path.startswith('/spc1/2018/2018ApJ...861...49H/')
        raw=read('https://ned.ipac.caltech.edu'+obj.ned_path)
    data=raw if raw.startswith(b'SIMPLE') else gzip.decompress(raw)
    if hashlib.sha256(data).hexdigest()!=obj.fits_sha256:
        raise ValueError(f'Different archive version for {obj.agc}')
    if not filename.exists():
        folder.mkdir(parents=True,exist_ok=True)
        filename.write_bytes(raw)
    with fits.open(io.BytesIO(data)) as hdus:
        h=hdus[1].header
        assert h['GRIDNAME']==obj.grid and 'Arecibo' in h['TELESCOP']
        x=hdus[1].data
        v=np.array(x['VHELIO'],dtype=float)
        q=pd.DataFrame(dict(velocity=v,flux=np.array(x['FLUX'],dtype=float),
                            weight=np.array(x['WEIGHT'],dtype=float),
                            nu=np.array(x['FREQUENCY'],dtype=float)))
        nu0=h['RESTFRQ']/1e6
    q=q.sort_values('velocity').reset_index(drop=True)
    assert np.nanmax(abs(C*(nu0/q.nu-1)-q.velocity))<.03
    return q

def measure(q,rows,agc,grid):
    v=q.velocity.to_numpy()
    f=q.flux.to_numpy()
    w=q.weight.to_numpy()
    dv=np.gradient(v)
    clean=np.isfinite(f)&np.isfinite(dv)&(w>=.5)
    values=np.where(clean,f*dv/1000,0.)
    out=dict(broad_id=int(rows.loc['mid','fashi_id']),agc=agc,grid=grid)
    intervals={}
    for label in ['mid','low','high']:
        x=rows.loc[label]
        intervals[label]=(v>=x.opt_min)&(v<=x.opt_max)
    intervals['once']=intervals['mid']|intervals['low']|intervals['high']
    intervals['low_only']=intervals['low']&~intervals['high']
    intervals['high_only']=intervals['high']&~intervals['low']
    for tag,m in intervals.items():
        out[tag]=float(values[m].sum())
    win=intervals['once']
    out.update(total=out['mid']+out['low']+out['high'],n_channels=int(win.sum()),
               masked=int((win&~clean).sum()),min_weight=float(w[win].min()))
    out['counting_ratio']=out['total']/out['once']
    # Sensitivity to removing a residual constant or counting low-weight channels.
    off=clean&(np.abs(v-rows.loc['mid','v_opt'])>rows.loc['mid','W_50'])
    offset=float(np.median(f[off]))
    mult=sum(m.astype(int) for tag,m in intervals.items() if tag in ('mid','low','high'))
    for key,flux in [('median_removed',np.where(clean,(f-offset)*dv,0)),
                     ('keep_all_finite',np.nan_to_num(f*dv,nan=0))]:
        out[key]=float((flux*mult).sum()/flux[win].sum())
    return out

def main():
    args=options(__doc__).parse_args()
    manifest=pd.read_csv(HERE/'archive.csv')
    a=pd.read_csv(HERE/'alfalfa.csv').set_index('AGCNr')
    groups=pd.read_csv(HERE/'members.csv')
    assert set(manifest.agc)==set(a.index)
    result=[]
    example={}
    for obj in manifest.itertuples():
        broad=a.loc[obj.agc,'broad_id']
        rows=groups[groups.broad_id==broad].set_index('role')
        q=archive(args.cache,obj)
        result.append(measure(q,rows,obj.agc,obj.grid))
        if broad==PAIR:
            example[obj.agc]=q
    archive_results=pd.DataFrame(result).sort_values(['broad_id','agc'])
    print(archive_results[['agc','mid','low','high','once','counting_ratio','masked']].round(3))
    # The two centrally illustrated objects share an Arecibo grid and channels.
    # Correlate off-line samples to avoid treating them as independent detections.
    rows=groups[groups.broad_id==PAIR].set_index('role')
    p=example[EXAMPLE]
    q=example[331073]
    assert np.allclose(p.velocity,q.velocity)
    v=p.velocity
    off=((v<rows.opt_min.min()-100)|(v>rows.opt_max.max()+100))
    use=off&(p.weight>=.5)&(q.weight>=.5)&p.flux.notna()&q.flux.notna()
    aoc=a.loc[[331073,331074]]
    sky=SkyCoord(aoc.RAdeg_OC,aoc.DECdeg_OC,unit='deg')
    cent=SkyCoord(rows.ra,rows.dec,unit='deg')
    pair_info={'agc_optical_sep_arcsec':float(sky[0].separation(sky[1]).arcsec),
         'max_optical_to_aperture_center_arcsec':float(cent[:,None].separation(sky).arcsec.max()),
         'min_aperture_radius_arcsec':float(rows.ell_min.min()*60),
         'off_channels':int(use.sum()),'off_correlation':float(p.flux[use].corr(q.flux[use]))}
    pair_info={k:round(v,5) for k,v in pair_info.items()}
    print(pair_info)
    # A narrow, derived slice for plotting. Only the velocity limits and
    # unmodified, unsmoothed channels are used for the integration above.
    smooth=p.flux.where(p.weight>=.5).rolling(3,center=True,min_periods=3).mean()
    plot=pd.DataFrame({'cz_kms':p.velocity,'smooth3_mjy':smooth})
    plot=plot[plot.cz_kms.between(8600,9600)]
    compare(args,{'spectra.csv':archive_results,'pair.json':pair_info,'plot_data.csv':plot})

if __name__=='__main__':
    main()
