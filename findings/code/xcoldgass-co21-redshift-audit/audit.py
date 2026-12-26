"""Recalculate the xCOLD GASS CO(2–1) column audit from published spectra.

Python 3.12, numpy, scipy, astropy, pandas. Run with --fetch for the
first pass or place the three IRAM files under a chosen --data directory.
No archive members are written to disk. All measurements are optical cz.
"""
from __future__ import annotations

import argparse
import hashlib
import io
import json
from pathlib import Path
import re
import struct
import tarfile
from urllib.request import urlopen
import warnings

import numpy as np
import pandas as pd
from astropy.io import fits
from astropy.io.fits.verify import VerifyWarning
from astropy.table import Table
from scipy.ndimage import gaussian_filter1d
from scipy.stats import binomtest, spearmanr

C = 299792.458
IRAM = "https://www.iram.fr/ILPA/LP008/"
FILENAMES = {
    "xCOLDGASS_PubCat.fits": {"81d67c6d1b8f76c2e6eabd63ad163101ff4778f3aee2eac6ae3925161334bd40"},
    # Some servers send compressed bytes, others remove gzip in transit.
    "xCOLDGASS_FITS.tar.gz": {
        "1c06aa3fa6ac3be5ed5153397e1577c37739c46c81edad53b1369632a65a1af0",
        "b6be052da32516546cc6a0a1f8d0f5707c1001e20b504d6685bcaa8a0645cc4c"},
    "xCOLDGASS_ASCII.tar.gz": {
        "ed6e822bea889f5b588b27f94387b0fd121ac2082d520de4ff2a155d1ea46924",
        "2607fa2335b42a4c2a14150a3f425fe848dc758c3d4e7a32a50cd59412032c3d"},
}


IOP = "https://content.cld.iop.org/journals/0067-0049/233/2/22/revision1/apjsaa97e0.tar.gz"
IOP_SHA = "11d7a1200850da9cd53d2a9a4ef2e8711da72981c6237a437b77ffedeaa1af1b"


def get_files(data, fetch):
    data.mkdir(exist_ok=True, parents=True)
    for fn, hashes in FILENAMES.items():
        p = data/fn
        if not p.exists() and fetch:
            with urlopen(IRAM+fn,timeout=90) as response:
                content = response.read(40_000_000)
            if hashlib.sha256(content).hexdigest() not in hashes:
                raise ValueError(f"{fn} differs from the audited release")
            p.write_bytes(content)
        if hashlib.sha256(p.read_bytes()).hexdigest() not in hashes:
            raise ValueError(f"Unexpected release or incomplete file: {fn}")


def catalog(data):
    f = data/'xCOLDGASS_PubCat.fits'
    frame = Table.read(f).to_pandas().set_index("ID")
    assert frame.index.is_unique and len(frame)==532
    # Independent check specific to the frozen release, 301 bytes per row.
    # z_SDSS is a FITS D field, z_CO21 and z_CO are E fields. Compare numbers.
    raw = f.read_bytes()
    counts = {0:[0,0],1:[0,0],2:[0,0]}
    for i in range(532):
        start = 17280+301*i
        ident = struct.unpack_from(">i",raw,start)[0]
        zo = struct.unpack_from(">d",raw,start+63)[0]
        z1 = struct.unpack_from(">f",raw,start+211)[0]
        flag = struct.unpack_from(">h",raw,start+239)[0]
        z2 = struct.unpack_from(">f",raw,start+271)[0]
        check = frame.loc[ident]
        assert (zo,z1,z2,flag) == (check.Z_SDSS,check.Z_CO,check.Z_CO21,check.FLAG_CO21)
        counts[flag][0] += int(zo == z2)
        counts[flag][1] += 1
    print('Independent FITS byte-offset check, exact equality / total by flag:', counts)
    return frame.sort_index()


def publisher_check(data, frame, fetch):
    path=data/'publisher.tar.gz'
    if not path.exists() and fetch:
        with urlopen(IOP,timeout=90) as response:
            content=response.read(2_000_000)
        if hashlib.sha256(content).hexdigest()!=IOP_SHA:
            raise ValueError('Publisher table differs from audited release')
        path.write_bytes(content)
    if hashlib.sha256(path.read_bytes()).hexdigest()!=IOP_SHA:
        raise ValueError('Check the publisher table')
    with tarfile.open(path) as t:
        f=io.BytesIO(t.extractfile('xCOLDGASS_PubCat.fits').read())
        peer=Table.read(f,format='fits').to_pandas().set_index('ID').sort_index()
    assert peer.index.equals(frame.index)
    cols=['Z_SDSS','Z_CO','Z_CO21','FLAG_CO','FLAG_CO21','WCO','WCO21',
          'WCO_FLAG','WCO21_FLAG','SN_CO','SN_CO21']
    assert peer[cols].equals(frame[cols])
    print('Publisher/IRAM agreement by GASS ID:',len(frame),'rows in',len(cols),'columns')


def spectra(data):
    # Return ascending optical velocity and flux. Compare the independent text
    # representation to the FITS columns before fitting a single line.
    out = {}
    with tarfile.open(data/'xCOLDGASS_FITS.tar.gz') as archive:
        for m in archive:
            match = re.fullmatch(r'[^/]+/G(\d+)_CO(10|21)\.fits',m.name)
            if not match or not m.isfile():
                continue
            k,line = int(match[1]), match[2]
            assert (k,line) not in out
            with warnings.catch_warnings():
                # Non-standard keyword "SDSS ID" written by the archive.
                warnings.simplefilter('ignore', VerifyWarning)
                with fits.open(io.BytesIO(archive.extractfile(m).read())) as f:
                    h = f[1].header
                    assert int(re.search(r'\d+',h['OBJECT'])[0])==k
                    nu,v,y = np.array(list(f[1].data[0]),dtype='f8')
                    rest = 115.2712018 if line=='10' else 230.538
                    resid = abs(v-C*(rest/nu-1)).max()
                    assert resid<0.05 and np.all(np.diff(v)<0)
                    out[k,line] = (v[::-1],y[::-1],h['BACKEND'],
                                   float(h['RA_J2000']),float(h['DEC_J200']),resid)
    text = {}
    with tarfile.open(data/'xCOLDGASS_ASCII.tar.gz') as archive:
        for m in archive:
            match = re.fullmatch(r'[^/]+/G(\d+)_CO(10|21)\.txt',m.name)
            if not match or not m.isfile():
                continue
            idx = int(match[1]),match[2]
            x = np.loadtxt(archive.extractfile(m))
            v,y = out[idx][:2]
            text[idx] = (np.max(abs(v-x[::-1,0])),np.nanmax(abs(y-x[::-1,2])))
            assert np.array_equal(np.isnan(y),np.isnan(x[::-1,2]))
    assert set(text)==set(out) and len(out)==868
    delta=np.max(list(text.values()),axis=0)
    print('Max ASCII–FITS axis and flux differences:',delta)
    assert delta[0]<0.05001 and delta[1]<0.000051
    return out


def half_edges(v,y,opt,width,sig=1.25):
    """Independent blue and red outer half heights after smoothing.

    Search each side out to 0.85 W, then step from that peak outward
    to its first half-maximum crossing and interpolate. Never use Z_CO or
    Z_CO21 as a center hint. Return nan if a side lacks an edge.
    """
    dv = v-opt
    sel = abs(dv)<1.3*width
    if width<=0 or sel.sum()<8 or not np.isfinite(y[sel]).all():
        return np.nan,np.nan
    x = dv[sel]
    sm = gaussian_filter1d(y[sel],sig)
    edges = []
    for side in (-1,1):
        ind = np.flatnonzero(side*x>=0)[::side]
        d,f = side*x[ind],sm[ind]
        if not (d<0.85*width).any():
            return np.nan,np.nan
        peak = np.argmax(f[d<0.85*width])
        target = 0.5*f[peak]
        below = np.flatnonzero(f[peak:]<=target)
        if target<=0 or not len(below):
            return np.nan,np.nan
        i = peak + below[0]
        edge = d[i-1] + (d[i]-d[i-1])*(f[i-1]-target)/(f[i-1]-f[i])
        edges.append(opt + side*edge)
    return 0.5*sum(edges),edges[1]-edges[0]


def bins(v):
    mid=(v[:-1]+v[1:])/2
    return np.r_[2*v[0]-mid[0],mid,2*v[-1]-mid[-1]]


def moment(v,y,opt,w,fraction=0.70):
    """Native channel-overlap weighted moment with negative channels retained."""
    edges=bins(v)-opt
    lo=np.maximum(edges[:-1],-fraction*w)
    hi=np.minimum(edges[1:],fraction*w)
    ok=hi>lo
    z=(hi[ok]-lo[ok])*y[ok]
    return opt + (z*(hi[ok]+lo[ok])/2).sum()/z.sum() if z.sum()>0 else np.nan


def estimate(table,profiles):
    rows=[]
    for (ident,line),(v,y,be,ra,dec,err) in sorted(profiles.items()):
        x=table.loc[ident]
        sep=3600*np.hypot((ra-x.RA)*np.cos(np.deg2rad(x.DEC)),dec-x.DEC)
        assert sep<0.1
        suffix='' if line=='10' else '21'
        w=float(x['WCO'+suffix])
        opt=C*float(x.Z_SDSS)
        vref=C*float(x['Z_CO'+suffix])
        flag=int(x['FLAG_CO'+suffix])
        quality=int(x['WCO'+suffix+'_FLAG'])
        sn=float(x['SN_CO'+suffix])
        hq=(flag==1 and quality in (1,2) and sn>=8 and w>=80)
        record=dict(ID=ident,line=line,backend=be,flag=flag,quality=quality,
                    sn=sn,w=w,sep_arcsec=sep,freq_resid=err,vopt=opt,
                    vcat=vref,equal=int(x.Z_SDSS==x['Z_CO'+suffix]),hq=int(hq))
        if flag==1 and w>0:
            edge,west=half_edges(v,y,opt,w)
            record.update(edge=edge,west=west,moment=moment(v,y,opt,w),
                          narrow=half_edges(v,y,opt,w,0.8)[0],
                          wide=half_edges(v,y,opt,w,1.8)[0],
                          centroid60=moment(v,y,opt,w,0.60),centroid85=moment(v,y,opt,w,0.85))
        if line=='21' and x.FLAG_APEX==1 and x.ZCO_APEX>0:
            record['vapex']=float(x.ZCO_APEX)*C
        rows.append(record)
    return pd.DataFrame(rows)


def compare(df,est):
    d=df[['vopt','vcat10','vcat21',est+'21',est+'10']].copy()
    target=d[est+'21']
    a=abs(target-d.vopt)
    b=abs(target-d.vcat10)
    raw=abs(target-d.vcat21)
    win=int((a>b).sum())
    n=len(a)
    rng=np.random.default_rng(62713)
    draw=rng.integers(n,size=(10000,n))
    def ci(values):
        return np.percentile(np.median(np.asarray(values)[draw],axis=1),[2.5,97.5]).tolist()
    if target.isna().any():
        raise ValueError(f'Missing CO21 measurement for {est}')
    pair=d.dropna()
    return dict(n=n,wins=win,median_abs_delta_opt=float(a.median()),
                median_abs_delta_cat21=float(raw.median()),
                median_abs_delta_cat10=float(b.median()),
                median_error_reduction=float((a-b).median()),
                reduction_95=ci(a-b),opt_95=ci(a),cat10_95=ci(b),cat21_95=ci(raw),
                two_sided_sign_p=binomtest(win,int((a!=b).sum())).pvalue,
                n_paired=len(pair),
                rho_shared_reference=float(spearmanr(pair[est+'21']-pair.vopt,
                                                     pair[est+'10']-pair.vopt).statistic),
                n_gt20=int((raw>20).sum()),n_gt30=int((raw>30).sum()))


def report(records):
    a=records.query("line=='10'").set_index('ID')
    b=records.query("line=='21'").set_index('ID')
    d=b.drop(columns='vopt').add_suffix('21').join(a.add_suffix('10'),how='left')
    d=d.rename(columns={'vopt10':'vopt'})
    print(pd.crosstab([b.backend,b.flag],b.equal))
    valid=a[(a.flag==1)&(a.vcat>0)]
    print('CO(1–0) exact optical matches / positive flagged redshifts:',
          int(valid.equal.sum()),len(valid))
    zopt=b.vopt.to_numpy()/C
    on_grid=np.round(zopt,5).astype('f4').astype('f8')
    print('Optical redshift on 5-decimal grid, after f32 conversion:')
    print(pd.crosstab(b.backend,np.isclose(zopt,on_grid,atol=1e-12,rtol=0)))
    print('Velocity axis and matching checks:',records[['freq_resid','sep_arcsec']].max().to_dict())
    hq=d[(d.hq10==1)&(d.hq21==1)]
    print('High-quality pairs:',hq.groupby('backend21').size().to_dict())
    # Negative control across every distinct ordered pair within each backend.
    for be,part in b[b.flag==1].groupby('backend'):
        assert part.index.is_monotonic_increasing
        cross=part.vcat.to_numpy()[:,None]==part.vopt.to_numpy()[None,:]
        print(be, 'off-diagonal CO21 = SDSS counts:', int(cross.sum()-np.trace(cross)),
              'of', len(part)*(len(part)-1))
    result={}
    for be,part in hq.groupby('backend21'):
        result[be]={est:compare(part,est) for est in ['edge','moment','narrow','wide','centroid60','centroid85']}
        print(be,'edge:',result[be]['edge'])
        print(be,'moment:',result[be]['moment'])
    return d,result



def control_profiles(d,profiles):
    """Stress-test the midpoint estimator with real local off-line noise.

    Insert symmetric Gaussians and two-horn lines with the observed area and
    catalog width into consecutive, line-free channel chunks. Zero and offset
    cases use the same noise. Chunks can overlap and are not independent.
    """
    rng=np.random.default_rng(25327)
    records=[]
    for ident,r in d.query('hq21==1 and hq10==1').iterrows():
        v,y=profiles[ident,'21'][:2]
        w,ref=r.w21,r.vopt
        sel=np.flatnonzero(abs(v-ref)<1.31*w)
        x=v[sel]-ref
        delta=np.diff(bins(v))[sel]
        slots=np.lib.stride_tricks.sliding_window_view(y,len(x))
        coords=np.lib.stride_tricks.sliding_window_view(v-ref,len(x))
        keep=((coords[:,-1]<-1.6*w)|(coords[:,0]>1.6*w))&np.isfinite(slots).all(axis=1)
        noise=slots[keep]
        assert len(noise)>0
        # No inter-channel shuffling. Use every usable start up to 200.
        if len(noise)>200:
            noise=noise[rng.choice(len(noise),200,replace=False)]
        area=np.sum(y[sel]*delta*(abs(x)<=0.75*w))
        assert area>0
        for shape in ['single','double']:
            for offset in (0.,-0.10*w,+0.10*w):
                if shape=='single':
                    model=np.exp(-0.5*((x-offset)/(w/2.35482))**2)
                else:
                    model=sum(np.exp(-0.5*((x-offset-j*0.365*w)/(0.115*w))**2) for j in (-1,1))
                model=model*area/np.sum(model*delta)
                edge=np.array([half_edges(x,spec,0.,w)[0] for spec in model+noise])
                ok=np.isfinite(edge)
                residuals=edge[ok]-offset
                records.append(dict(ID=ident,backend=r.backend21,shape=shape,
                                    offset=offset,n=len(noise),finite=int(ok.sum()),
                                    bias=np.median(residuals),med_abs_error=np.median(abs(residuals)),
                                    sign_ok=int(np.sum(edge[ok]*offset>0)) if offset!=0 else np.nan,
                                    within_bin=int(np.sum(abs(edge[ok])<0.5e-5*C)),
                                    q025=np.percentile(edge[ok],2.5),q975=np.percentile(edge[ok],97.5)))
    return pd.DataFrame(records)


def effects(d):
    hq=d.query('hq10==1 and hq21==1').copy()
    estimates=['edge21','narrow21','wide21','moment21','centroid6021','centroid8521']
    offsets=hq[estimates].sub(hq.vcat21,axis=0)
    assert not offsets.isna().any().any()
    hq['all_gt20']=(offsets.min(axis=1)>20)|(offsets.max(axis=1)<-20)
    hq['both_gt20']=((offsets.edge21.abs()>20)&(offsets.moment21.abs()>20)
                     &(offsets.edge21*offsets.moment21>0))
    for be,r in hq.groupby('backend21'):
        print(be,'same side beyond 20 km/s, two/six estimators:',
              int(r.both_gt20.sum()),int(r.all_gt20.sum()),'of',len(r))
        delta=(r.edge21-r.vcat21)/r.w21
        print(' Median absolute difference in units of W21:',abs(delta).median())
        q=r.dropna(subset=['vapex21'])
        print(' APEX comparison n, median absolute edge-APEX, catalog-APEX:',
              len(q),abs(q.edge21-q.vapex21).median(),abs(q.vcat21-q.vapex21).median())
    return hq



def compact_table(paired):
    """Release offsets as an audit trail, not a replacement velocity field."""
    out=paired[['backend21','flag21','equal21']].copy()
    out['selected']=((paired.hq10==1)&(paired.hq21==1)).astype(int)
    for field in ('vcat21','vcat10','edge21','moment21','narrow21','wide21',
                  'centroid6021','centroid8521','edge10','moment10'):
        line=field[-2:]
        valid=(paired['flag'+line]==1)&(paired['vcat'+line]>0)
        out[field+'_minus_opt']=(paired[field]-paired.vopt).where(valid)
    return out


def main():
    p=argparse.ArgumentParser()
    p.add_argument('--data',type=Path,default=Path('xcold_inputs'))
    p.add_argument('--out',type=Path,default=Path('xcold_results'))
    p.add_argument('--fetch',action='store_true')
    args=p.parse_args()
    args.out.mkdir(exist_ok=True,parents=True)
    get_files(args.data,args.fetch)
    table=catalog(args.data)
    publisher_check(args.data,table,args.fetch)
    profiles=spectra(args.data)
    rows=estimate(table,profiles)
    rows.to_csv(args.out/'profiles.csv',index=False,float_format='%.8f')
    paired,result=report(rows)
    paired.to_csv(args.out/'paired.csv',float_format='%.8f')
    compact_table(paired).to_csv(args.out/'velocity_check.csv',float_format='%.3f')
    high=effects(paired)
    high.to_csv(args.out/'high_quality.csv',float_format='%.8f')
    controls=control_profiles(paired,profiles)
    controls.to_csv(args.out/'injections.csv',index=False,float_format='%.8f')
    for (be,shape),r in controls.groupby(['backend','shape']):
        z=r[r.offset==0]
        nonzero=r[r.offset!=0]
        print(be,shape,'zero shift, finite, within 1/2 of 10^-5 bin, median galaxy error:',
              z.finite.sum(),z.within_bin.sum(),z.med_abs_error.median())
        print('Shifted sign recovered, finite, attempted:',
              nonzero.sign_ok.sum(),nonzero.finite.sum(),nonzero.n.sum())
    (args.out/'summary.json').write_text(json.dumps(result,indent=2)+'\n')


if __name__=='__main__':
    main()
