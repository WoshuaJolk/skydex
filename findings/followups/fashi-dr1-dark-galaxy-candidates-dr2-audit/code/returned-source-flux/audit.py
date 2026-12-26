"""Reproduce the ten catalogue associations and compare integrated line fluxes."""
from pathlib import Path
import argparse
import hashlib
import json
import urllib.request
import numpy as np
import pandas as pd
from scipy.spatial import cKDTree
from astropy.coordinates import SkyCoord

HERE=Path(__file__).resolve().parent
PARENT=('https://raw.githubusercontent.com/macrogrants/skydex/'
        '35eeee73cf3ae7e484a4dbbc27786f07853210ba/findings/code/'
        'fashi-dr1-dark-galaxy-candidates-dr2-audit/')
INPUTS = {
    "dr1.csv": ("https://zcp521.github.io/img/Table2-FASHI_extragalactic_HI_source_catalog.csv",
                "e0346a4bedba17630d52f364676417a0fb270777ec3bcf62d57b2efddc6712a6"),
    "dr2.csv": ("https://nadc.china-vo.org/res/file_upload/download?id=1538184",
                "9c612acac23776b99630f72330f818ca01b6e76517d0107a7872b056b703db4a"),
    "monaci_dgc_ids.csv": (PARENT+"monaci_dgc_ids.csv",
                "0099c7612e6da6b056b562cc461932ad8ab2b461be97f4bea1474a9774841bf6"),
    "dark_class_sources.csv": (PARENT+"dark_class_sources.csv",
                "981231d8858ee2959a5d894901b0606fbdf8169b2edb13bc194bad494ce762d1"),
}
C=299792.458

def source(cache, name):
    path = cache / name
    url, want = INPUTS[name]
    if not path.is_file():
        print("Downloading", name, flush=True)
        with urllib.request.urlopen(url, timeout=180) as handle:
            payload = handle.read(60_000_000)
        if hashlib.sha256(payload).hexdigest() != want:
            raise RuntimeError("Unexpected data or new version for " + name)
        cache.mkdir(exist_ok=True, parents=True)
        path.write_bytes(payload)
    elif hashlib.sha256(path.read_bytes()).hexdigest() != want:
        raise RuntimeError("Input version changed for " + name)
    return path

def query(x,tree,radius):
    coo=cKDTree(x).sparse_distance_matrix(tree, 2*np.sin(np.deg2rad(radius/120)),
                                           output_type='coo_matrix')
    return coo.row,coo.col,np.rad2deg(2*np.arcsin(coo.data/2))*60

def match(pairs,s,t,radius,tol):
    a,b,sep=pairs
    ok=(sep<=radius)&(np.abs(t.v_opt.to_numpy()[b]-s.cz.to_numpy()[a])<=tol)
    # Ordered by DR1 row, angular distance, DR2 row after cutting both axes.
    p=np.flatnonzero(ok)[np.lexsort((b[ok],sep[ok],a[ok]))]
    first=p[np.unique(a[p],return_index=True)[1]]
    i,j=a[first],b[first]
    degree1=np.bincount(a[p],minlength=len(s))[i]
    degree2=np.bincount(b[p],minlength=len(t))[j]
    x=s.iloc[i].reset_index(drop=True)
    y=t.iloc[j].reset_index(drop=True)
    def close(a,b):
        return np.abs(np.rint(a*1e5)-np.rint(b*1e5))<=5
    # DR1 boundaries are labelled cz (optical). Convert to DR2 v_rad units.
    lo=x.cz_min/(1+x.cz_min/C)
    hi=x.cz_max/(1+x.cz_max/C)
    overlap=np.maximum(0,np.minimum(hi,y.v_rad_max)-np.maximum(lo,y.v_rad_min))
    union=hi-lo+y.v_rad_max-y.v_rad_min-overlap
    z=pd.DataFrame(dict(
        dr1=x.ID_FASHI, dr2=y.fashi_id, name1=x.Name, name2=y.name, i=i, sample=x.use,
        monaci=x.mon, blind_D=x.dark, sep_arcsec=sep[first]*60, dv_kms=y.v_opt-x.cz,
        unique_pair=(degree1==1)&(degree2==1), same_name=x.Name==y.name,
        same_position=close(x.ra,y.ra)&close(x.dec,y.dec),
        same_axes=(x.ell_maj==y.ell_maj)&(x.ell_min==y.ell_min),
        major1=x.ell_maj,major2=y.ell_maj,minor1=x.ell_min,minor2=y.ell_min,
        pa1=x.ell_pa,pa2=y.ell_pa,
        cz1=x.cz,cz2=y.v_opt,w501=x.W_50,w502=y.W_50,window_iou=overlap/union,
        bf1=x.S_bf,bf2=y.S_bf,sum1=x.S_sum,sum2=y.S_sum,
        ratio_bf=y.S_bf/x.S_bf,ratio_sum=y.S_sum/x.S_sum,
        snr1=x.SNR,rms1=x.rms,rms2=y.rms,peak_snr=x.F_peak/x.rms,
        rms_ratio=y.rms/x.rms))
    z['both_half']=(z.ratio_bf<.5)&(z.ratio_sum<.5)
    z['positive']=(z[['bf1','bf2','sum1','sum2']]>0).all(axis=1)
    return z

def counts(q):
    return dict(n=len(q),both=int(q.both_half.sum()),fit=int((q.ratio_bf<.5).sum()),
                summed=int((q.ratio_sum<.5).sum()),both_double=int(
                    ((q.ratio_bf>2)&(q.ratio_sum>2)).sum()))

def parts(z):
    return {key:counts(z[k]) for key,k in [('monaci',z.monaci),('other',~z.monaci),
                                        ('blind_D',z.blind_D&~z.monaci)]}

def neighborhoods(q):
    # q is restricted to positive values in both releases.
    target=q[q.monaci].reset_index(drop=True)
    control=q[~q.monaci].reset_index(drop=True)
    out=[]
    table=[]
    for model,features,exact in [
        ('basic',['snr1','w501','sum1'],True),
        ('free_centre',['snr1','w501','sum1'],False),
        ('more_dr1',['snr1','w501','sum1','rms1','peak_snr','major1'],True),
        ('with_dr2_noise',['snr1','w501','sum1','rms1','peak_snr','major1','rms_ratio'],True),
        ('with_dr2_window',['snr1','w501','sum1','rms1','peak_snr','major1','rms_ratio',
                            'major2','window_iou'],True)]:
        def transform(frame):
            col=np.log(frame[features].clip(lower=0.0001).to_numpy())
            return np.column_stack([col,frame.cz1.to_numpy()])
        x,y=transform(control),transform(target)
        d=np.linalg.norm((y[:,None,:]-x[None,:,:])/x.std(axis=0),axis=2)
        if exact:
            d[target.same_position.to_numpy()[:,None]!=control.same_position.to_numpy()[None,:]]=np.inf
        ix=np.argsort(d,axis=1,kind='stable')
        for k in (5,10,20,50):
            loc=ix[:,:k]
            assert np.isfinite(np.take_along_axis(d,loc,axis=1)).all()
            m=control.iloc[loc.ravel()]
            unique=m.drop_duplicates('dr1')
            out.append(dict(model=model,k=k,slots=len(m),n_unique=len(unique),
                            below_half_slots=int(m.both_half.sum()),
                            below_half_unique=int(unique.both_half.sum()),
                            median_rms_ratio=round(float(m.rms_ratio.median()),4)))
            if k==20 and model in ('basic','with_dr2_noise'):
                for row,num in enumerate(loc):
                    a=control.iloc[num].copy()
                    a['target']=target.dr1[row]
                    a['distance']=d[row,num]
                    a['model']=model
                    table.append(a)
    return pd.DataFrame(out),pd.concat(table,ignore_index=True)

def offsets(s,t,tree):
    # Shift candidate sky positions while preserving Dec and optical velocity.
    q=s[s.mon&s.use]
    rows=[]
    for off in np.r_[-np.arange(1,51),np.arange(1,51)]*.1:
        sky=SkyCoord((q.ra+off/np.cos(np.deg2rad(q.dec)))%360,q.dec,unit='deg')
        a,b,r=query(sky.cartesian.xyz.value.T,tree,3.)
        delta=t.v_opt.to_numpy()[b]-q.cz.to_numpy()[a]
        def n(radius,tol):
            return len(np.unique(a[(r<=radius)&(np.abs(delta)<=tol)]))
        rows.append(dict(offset_deg=off,standard=n(3,150),strict=n(1.5,50)))
    return pd.DataFrame(rows)

def remote(s,xyz,flags):
    # Preceding investigation. Search for unrelated losses near the velocities
    # of unreturned Monaci candidates. Quality mask is an exploratory sensitivity.
    v=s.cz.to_numpy()
    scores=np.zeros((len(s),3))
    usable=s.use.to_numpy()
    other=~s.mon.to_numpy()
    good=~(s.dec.between(-5.6,-4.4)|s.dec.between(34.3,35.5)|s.ra.between(330,345)).to_numpy()
    results=[]
    for tag,quality in [('standard',False),('standard',True),('wide',False),('strict',False)]:
        sample=usable&(good if quality else True)
        nonmon=other&(good if quality else True)
        ref=np.flatnonzero(nonmon&(v>=140)&(v<=3560))
        lost=~flags[tag]
        for x in np.array_split(np.flatnonzero(sample),16):
            dv=np.abs(v[x,None]-v[None,ref])
            far=xyz[x]@xyz[ref].T<np.cos(np.deg2rad(10))
            for j,w in enumerate((10,30,60)):
                pairs=far&(dv<=w)
                den=pairs.sum(1)
                assert den.min()>0
                scores[x,j]=(pairs&lost[ref]).sum(1)/den
        ta=sample&~other&lost
        co=sample&nonmon
        tests=[(250.,.6,.7,30,False)]
        if tag=='standard' and not quality:
            tests+=[(100.,1.,1.,30,False),(500.,1.,1.,30,False),(250.,.6,.7,10,False),
                    (250.,.6,.7,60,False),(250.,.6,.7,8,True),
                    (10.,10.,10.,10,False),(30.,10.,10.,10,False),(60.,10.,10.,10,False)]
        for sv,sn,sw,k,loss in tests:
            controls=co&lost if loss else co
            feat=np.column_stack([v/sv,np.log(s.SNR)/sn,np.log(s.W_50)/sw])
            loc=cKDTree(feat[controls]).query(feat[ta],k=k)[1]
            pool=scores[controls][loc]
            rng=np.random.default_rng(131112)
            draw=rng.integers(k,size=(len(loc),20000))
            val=pool[np.arange(len(loc))[:,None],draw].mean(axis=0)
            obs=scores[ta].mean(0)
            mu=val.mean(0)
            sd=val.std(0)
            maxz=((val-mu)/sd).max(axis=1)
            frac=(1+(maxz>=((obs-mu)/sd).max()).sum())/(1+len(maxz))
            results.append(dict(tag=tag,mask=quality,targets=int(ta.sum()),other_losses_only=loss,
                k=k,scale_v=sv,scale_log_snr=sn,scale_log_w50=sw,max_three_fraction=frac,
                **{f'{label}_{w}':values[i] for label,values in [('observed',obs),('control',mu)]
                   for i,w in enumerate((10,30,60))}))
    return pd.DataFrame(results)

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--cache',type=Path,default=Path('fashi-flux-inputs'))
    parser.add_argument('--write',action='store_true',help='Replace derived files beside this script')
    args=parser.parse_args()
    def get(name,**kwargs):
        return pd.read_csv(source(args.cache,name),**kwargs)
    s=get('dr1.csv',skiprows=[1])
    t=get('dr2.csv')
    m=get('monaci_dgc_ids.csv')
    d=get('dark_class_sources.csv')
    a=SkyCoord(s.ra,s.dec,unit='deg')
    b=SkyCoord(t.ra,t.dec,unit='deg')
    s['use']=s.cz.between(200,3500)&(abs(a.galactic.b.deg)>=20)
    s['mon']=s.ID_FASHI.isin(m.ID_FASHI)
    s['dark']=s.ID_FASHI.isin(d.ID_FASHI[(d.eye=='D')&~d.monaci])
    assert len(s)==41741 and len(t)==156411 and s.mon.sum()==70
    xyz=a.cartesian.xyz.value.T
    tree=cKDTree(b.cartesian.xyz.value.T)
    pairs=query(xyz,tree,6.)
    results={'sample':int(s.use.sum()), 'monaci':int((s.use&s.mon).sum())}
    flags={}
    for tag,radius,tol in [('strict',1.5,50),('wide',6,250),('standard',3,150)]:
        z=match(pairs,s,t,radius,tol)
        flags[tag]=np.zeros(len(s),dtype=bool)
        flags[tag][z.i]=True
        q=z[z['sample']].reset_index(drop=True)
        results[tag]=dict(all_sky=len(z),same_position=int(z.same_position.sum()),
                          same_axes_position=int((z.same_position&z.same_axes).sum()),
                          identical_name=int(z.same_name.sum()),returned=parts(q),
                          positive=parts(q[q.positive]))
    mono=q[q.monaci].drop(columns=['sample','i']).sort_values('dr1')
    assert mono.unique_pair.all() and len(mono)==10
    assert (flags['standard'][s.ID_FASHI.isin(d.ID_FASHI)]==
            d.set_index('ID_FASHI').loc[s.ID_FASHI[s.ID_FASHI.isin(d.ID_FASHI)],'in_dr2']).all()
    q=q[q.positive].reset_index(drop=True)
    stats,neigh=neighborhoods(q)
    sky=offsets(s,t,tree)
    results['sky_shifts']={tag:dict(mean=round(float(sky[tag].mean()),3),
                              maximum=int(sky[tag].max())) for tag in ['standard','strict']}
    subgroups={'unique':q.unique_pair,'same_centres':q.same_position,
       'same_centres_axes':q.same_position&q.same_axes,'different_centres':~q.same_position,
       'same_centres_axes_iou80':q.same_position&q.same_axes&(q.window_iou>=.8),
       'same_centres_axes_iou90':q.same_position&q.same_axes&(q.window_iou>=.9),
       'snr10to22':q.snr1.between(10,22)}
    eye=q.dr1.map(d.set_index('ID_FASHI').eye)
    subgroups['eye_D']=eye=='D'
    subgroups['rms_under_070']=q.rms_ratio<.70
    subgroups['eye_D_rms_under_070']=(eye=='D')&(q.rms_ratio<.70)
    results['subgroups']={tag:parts(q[mask]) for tag,mask in subgroups.items()}
    results['target_spearman_rms_ratio']={col:round(float(
        mono.rms_ratio.rank().corr(mono[col].rank())),5) for col in ['ratio_bf','ratio_sum']}
    results['thresholds']={}
    for x in [.33,.4,.45,.5,.55,.6,.66,.75,.8]:
        hit=(q.ratio_bf<x)&(q.ratio_sum<x)
        results['thresholds'][str(x)]={key:int((hit&k).sum()) for key,k in [
            ('monaci',q.monaci),('other',~q.monaci),('blind_D',q.blind_D)]}
    vel=remote(s,xyz,flags)
    manifest=json.dumps(results,sort_keys=True,indent=2,allow_nan=False)+'\n'
    print(manifest)
    fields=['dr1','dr2','monaci','blind_D','sep_arcsec','dv_kms','same_position','same_axes',
            'unique_pair','ratio_bf','ratio_sum','window_iou','both_half','rms_ratio']
    tables={'returns':mono,'comparison':q[fields],'neighbors':neigh.drop(columns=['sample','i']),
            'nearest_results':stats,'shifted_positions':sky,'velocity_check':vel}
    outputs={'summary.json':manifest}
    outputs.update({name+'.csv':frame.to_csv(index=False,float_format='%.6f')
                    for name,frame in tables.items()})
    for name,data in outputs.items():
        file=HERE/name
        if args.write:
            file.write_text(data,encoding='utf8')
        elif file.read_text(encoding='utf8')!=data:
            raise RuntimeError(f'Output changed in {name}, compare versions or precision')
        else:
            print(name,'reproduced')

if __name__=='__main__':
    main()
