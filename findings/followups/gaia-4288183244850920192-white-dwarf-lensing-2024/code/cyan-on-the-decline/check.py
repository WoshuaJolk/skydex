"""Offline ATLAS photometry and predictions. Times in MJD (UTC), flux changes in percent."""
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.optimize import least_squares
D=Path(__file__).resolve().parent
T0=60485.
events=[60493,60497]
refs=[f's{i:02}' for i in range(1,29)]
def mad(x):
    return 1.4826*np.nanmedian(abs(x-np.nanmedian(x)))
def raw(d,r=4):
    h=pd.read_csv(d/'frames.csv')
    h['mjd']=h.start+h.seconds/172800
    h['camera']=h.image.str[:2]
    h['band']=h.image.str[-1]
    h['night']=h.image.str[3:8].astype(int)
    return h.merge(pd.read_csv(d/f'counts{r}.csv'),on='image',validate='1:1')
def measure(h,star='pair',comparison=refs):
    # Independent transparency estimates for each instrument and passband.
    others=[k for k in comparison if k!=star]
    parts=[]
    for key,x in h.groupby(['camera','band']):
        x=x.copy()
        data=np.log(x[others].to_numpy())
        # Cyan levels exclude all of 2024. Orange uses simultaneous reference stars only.
        quiet=abs(x.mjd-T0)>150 if key[1]=='c' else np.ones(len(x),bool)
        zp=np.nanmedian(data,axis=1)
        for _ in range(4):
            typical=np.nanmedian((data-zp[:,None])[quiet],axis=0)
            offsets=data-typical
            zp=np.nanmedian(offsets,axis=1)
        x['scatter']=1.4826*np.nanmedian(abs(offsets-zp[:,None]),axis=1)
        x['count']=np.isfinite(data).sum(axis=1)
        x['logflux']=np.log(x[star])-zp
        x['good']=(x['count']>=.7*len(others))&(x.cloud<.10)&(x.scatter<.035)&x.logflux.notna()
        parts.append(x)
    return pd.concat(parts).sort_values('mjd')
def nightly(h,minimum=2):
    g=h[h.good].groupby(['band','camera','night'])
    x=g.agg(mjd=('mjd','mean'),n=('mjd','size'),logflux=('logflux','median'),scatter=('logflux',mad)).reset_index()
    x=x[x.n>=minimum].sort_values('mjd').copy()
    x['offset']=x.mjd-T0
    return x.reset_index(drop=True)
def cyan(x):
    c=x[x.band=='c'].copy()
    quiet=c.offset.abs()>150
    c['rise']=100*np.expm1(c.logflux-c.loc[quiet,'logflux'].median())
    return c
def july(c):
    return c.set_index('night').loc[events,'rise'].to_numpy()
def color(h,stars):
    # Relative c/o flux ratios from quiescent Sutherland data, normalized
    # by other stars on the same frames. Catalog color differences cancel
    # the unknown overall band-to-band throughput.
    w=h[(h.camera=='03')&(abs(h.mjd-T0)>150)&h.good].copy()
    cols=['pair']+refs
    z=np.log(w[cols])
    norm=z.sub(z[refs].median(axis=1),axis=0)
    baseline=norm.groupby([w.band,w.night]).median().groupby(level=0).median()
    co=baseline.loc['c']-baseline.loc['o']
    s=stars.set_index('name').loc[cols]
    # Tonry et al. 2018, eq 2. Use only the source's PS1 color, never the lens's.
    ps=0.49*(s.gMeanPSFMag-s.rMeanPSFMag)+0.45*(s.rMeanPSFMag-s.iMeanPSFMag)
    k=co+np.log(10)*.4*ps
    pred=np.exp(k[refs].median()-k.pair)
    return pred,mad(k[refs]),np.exp(k[refs]-k.pair)
def curve(t,p,source=.89):
    # Rectilinear point lens, normalized to total unlensed flux.
    mid,u0,te=p
    q=u0**2+((np.asarray(t)-mid)/te)**2
    return source*((q+2)/np.sqrt(q*(q+4))-1)
def fit(o,source=.89,one=False):
    t=o.mjd.to_numpy()
    y=o.logflux.to_numpy()
    index=np.zeros(len(t),int) if one else np.unique(o.camera,return_inverse=True)[1].ravel()
    def center(a):return np.bincount(index,weights=a)/np.maximum(1,np.bincount(index))
    def residual(p):
        delta=y-np.log1p(curve(t,p,source))
        return delta-center(delta)[index]
    result=least_squares(residual,[60485.,1.55,11.],bounds=([60465,.4,2],[60505,4,50]),x_scale=[10,1,10])
    p=result.x
    z=center(y-np.log1p(curve(t,p,source)))
    return p,100*np.expm1(y-z[index]),100*result.fun
def original(d):
    parent=pd.read_csv(d/'parent_orange.csv',dtype={'camera':str})
    # Merge multiple rows from one visit at a site before giving each night equal weight.
    parent['logflux']=np.log1p(parent.relative_rise)
    parent['night']=np.floor(parent.mjd-np.where(parent.camera.isin(['01o','02o']),.25,-.5))
    return parent.groupby(['camera','night'])[['mjd','logflux']].mean().reset_index()
def season(x,b):
    return x[(x.band==b)&(x.offset.abs()<120)].copy()
def sample(h,source=.89):
    x=nightly(h)
    c=cyan(x)
    o=season(x,'o')
    p,r,res=fit(o,source)
    o['rise']=r
    o['fit']=curve(o.mjd,p,source)*100
    return c,o,p
def scales(o,t,k,scatter):
    # Resample ATLAS date codes as blocks, keeping all observations
    # sharing that date together. Apply one color perturbation per draw.
    rng=np.random.default_rng(60493)
    groups=list(o.groupby('night').indices.values())
    out=[]
    for _ in range(1000):
        index=np.concatenate([groups[j] for j in rng.integers(0,len(groups),len(groups))])
        p=fit(o.iloc[index])[0]
        out.append(100*curve(t,p)*k*np.exp(rng.normal(0,scatter)))
    return np.percentile(out,[16,84],axis=0)

def evaluate(d):
    s=pd.read_csv(D/'stars.csv')
    meta=pd.read_csv(D/'manifest.csv')
    assert len(meta)==meta.image.nunique()==439
    a=raw(d)
    assert set(a.image)==set(meta.image)
    h=measure(a)
    c,o,p=sample(h)
    b=season(c,'c')
    t=b.mjd.to_numpy()
    k,e,individual=color(h,s)
    assert len(b)==4 and b.n.tolist()==[4,4,3,4]
    print('Frames by band, site and 2024 season')
    print(h.groupby(['band','camera',abs(h.mjd-T0)<120]).good.agg(['sum','size']))
    print('Orange site nights, dates, frames',len(o),o.night.nunique(),o.n.sum())
    print('Fit t0, u0 and Einstein time',p,'rms (pp)',np.sqrt(np.mean((o.rise-o.fit)**2)))
    print('Color scale and robust log scatter',k,e)
    quiet=c[c.offset.abs()>150]
    print('Cyan baseline nights, std, range',len(quiet),quiet.rise.std(),quiet.rise.min(),quiet.rise.max())
    print('Largest color outlier',individual.idxmin(),individual.min(),individual.max())
    lo,hi=scales(o,t,k,e)
    b['forecast']=k*100*curve(t,p)
    b['lo']=lo
    b['hi']=hi
    print(b[['night','mjd','n','rise','forecast','lo','hi']].round(4).to_string(index=False))
    print('Leave one camera out')
    for camera in sorted(o.camera.unique()):
        print(camera,np.round(k*100*curve(t,fit(o[o.camera!=camera])[0]),3))
    parent=original(D)
    print('Orange comparison from Naelis',len(parent),np.round(100*k*curve(t,fit(parent,one=True)[0]),3))
    print('Interpolation at the July times',np.interp(t[1:3],o.mjd,o.rise)*k)
    stamp=h.band.eq('c')&h.night.isin(events)
    assert stamp.sum()==8 and h.loc[stamp,'flat'].nunique()==1
    julyframes=h.loc[stamp,['image','mjd','flat','scatter','good','logflux']].copy()
    julyframes['rise']=100*np.expm1(julyframes.logflux-quiet.logflux.median())
    print(julyframes.round(5).to_string(index=False))
    extra=h.copy()
    extra.loc[stamp,'good']=True
    print('All eight',july(cyan(nightly(extra))))
    for source in [.75,1.]:
        q=fit(o,source)[0]
        print('Orange source fraction',source,100*k*curve(t[1:3],q,source))
    # Same frames in each control. Exclude each test star from its own reference.
    tests=[]
    for j in refs+['south']:
        z=measure(a[a.band=='c'],j)
        z['good']=h.loc[z.index,'good'] & z.logflux.notna()
        l=cyan(nightly(z))
        tests.append([j,*july(l),l[l.offset.abs()>150].rise.std()])
    controls=pd.DataFrame(tests,columns=['star','first','second','quiet_std'])
    f=controls.iloc[:-1]
    vals=f[['first','second']]
    print('Control maxima, scatter, largest two-night mean, paired difference scatter')
    print(vals.max().values,vals.std().values,vals.mean(axis=1).max(),(f['first']-f['second']).std())
    print('Nearby star in aperture',controls.iloc[-1].values)
    other=h[h.band.eq('c')].drop(columns=['pair','south',*refs]).merge(pd.read_csv(d/'profile_fit.csv'),on='image',validate='1:1')
    for j in ['pair','south']:
        z=measure(other,j)
        z.good=other.good & z.logflux.notna()
        z=cyan(nightly(z))
        print('Two-source fit',j,july(z),z[z.offset.abs()>150].rise.std())
    for r in [3,4,5]:
        v=measure(raw(d,r))
        cc,oo,pp=sample(v)
        print('Aperture',r,july(cc),100*color(v,s)[0]*curve(t[1:3],pp))
    for group in [refs[:8],refs[8:],refs[::2],refs[1::2],[n for n in refs if n!=individual.idxmin()]]:
        print('Reference subset',group[0],len(group),july(cyan(nightly(measure(a[a.band=='c'],comparison=group)))))
    # Quiet pairs from nights 2 to 6 days apart and observed on the same flat.
    q=quiet.merge(h[h.band.eq('c')][['night','flat']].drop_duplicates(),on='night')
    pairs=[(i.night,j.night,i.rise,j.rise) for i in q.itertuples() for j in q.itertuples()
           if i.flat==j.flat and 2<=j.mjd-i.mjd<=6]
    print('Same-flat quiet pairs',np.round(pairs,3))
    # Smooth line for display. Day zero is June 24 00:00 UTC.
    days=np.arange(-54,79,1.)
    line=pd.DataFrame({'day':days,'expected':k*100*curve(days+T0,p)})
    obs=pd.DataFrame({'day':b.offset,'cyan':b.rise})
    aux=pd.DataFrame({'day':o.offset,'orange':o.rise})
    plot=pd.concat([line,obs,aux],ignore_index=True).sort_values('day')
    return {'chart':plot,'controls':controls,'cyan':c,'orange':o,'prediction':b,'july':julyframes}

if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--rebuild',type=Path,help='re-extract public images into a separate folder')
    args=parser.parse_args()
    directory=D
    if args.rebuild:
        import extract,separate
        directory=args.rebuild.resolve()
        if directory==D:parser.error('Use a separate output directory')
        extract.reduce(directory,pd.read_csv(D/'manifest.csv'),pd.read_csv(D/'stars.csv'))
        separate.run(directory)
    products=evaluate(directory)
    for key,x in products.items():
        ref=pd.read_csv(D/(key+'.csv'),dtype={'camera':str})
        pd.testing.assert_frame_equal(x.reset_index(drop=True),ref,check_dtype=False,check_exact=False,atol=1e-5,rtol=1e-7)
    print('Verified the nightly tables, controls, predictions and chart.')
