"""Offline numerical checks. Run with Python, NumPy, pandas and SciPy."""
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.optimize import least_squares,brentq
D=Path(__file__).resolve().parent
T=613.6696
P=22.22255
sid=5931796001411431808
close=5931796001411431552
def read(name):
    return pd.read_csv(D/(name+'.csv'))
def wrap(a,p):
    return (a+p/2)%p-p/2
def basis(t,p,k):
    x=2*np.pi*t[:,None]*np.arange(1,k+1)/p
    return np.column_stack([np.ones(len(t)),np.cos(x),np.sin(x)])
def gaia_fit(g,fix=True):
    t=g.time.to_numpy()
    f=10**(-.4*(g.g_mag.to_numpy()-14))
    def solve(v):
        mid,w=v[:2]
        p=P if fix else v[2]
        a=np.column_stack([basis(t-mid,p,3),-np.exp(-.5*(wrap(t-mid,p)/w)**2)])
        c=np.linalg.lstsq(a,f,rcond=None)[0]
        return f-a@c,c
    x=[T-18*P,.30] if fix else [T-18*P,.30,P]
    fit=least_squares(lambda v:solve(v)[0],x,x_scale='jac')
    r,c=solve(fit.x)
    return [*fit.x,c[-1]/c[0],np.std(r)/c[0]]
def rv_fit(r):
    t=r.time.to_numpy()
    v=r.radial_velocity.to_numpy()
    e=r.radial_velocity_error.to_numpy()
    def solve(j):
        err=np.sqrt(e**2+j**2)
        def resid(u):
            systemic,k,dt=u[:3]
            return (v-systemic-k*np.cos(2*np.pi*(t-T-dt)/u[3]+1.5*np.pi))/err
        return least_squares(resid,[-65,84,0,P],x_scale='jac')
    dof=len(t)-5
    j=brentq(lambda j:2*solve(j).cost-dof,0,200)
    best=solve(j)
    return np.r_[best.x,np.sqrt(np.diag(np.linalg.inv(best.jac.T@best.jac))),j]
def archival():
    g=read('gaia')
    t=g[g.source_id.eq(sid)]
    q=t[(t.g_n_obs>=7)&(t.err<.0033)]
    print('G fit: count, [2015 center, width, (period), depth, scatter]')
    print(len(q),np.round(gaia_fit(q),6),np.round(gaia_fit(q,False),6))
    print('All G',len(t),np.round(gaia_fit(t),6))
    mid=T-18*P
    for star in (sid,close):
        f=g[g.source_id.eq(star)]
        d=abs(f.time-mid)
        a=f[d<=.30]
        b=f[(d>=.60)&(d<=1.05)]
        print('Core / shoulders count, medians, core range',star,len(a),len(b),a.g_mag.median(),b.g_mag.median(),a.g_mag.min(),a.g_mag.max())
    r=read('rv')
    print('RV: systemic, K, time offset, period, formal errors, jitter')
    for u in [r[r.outlier_status==0],r]:
        print(len(u),np.round(rv_fit(u),5))
def ground():
    g=read('ground')
    g['cycle']=np.rint((g.t-T)/P).astype(int)
    g['dt']=wrap(g.t-T,P)
    a=g[g.dt.abs()<=.25]
    h=a.groupby('cycle').res.median()
    print('Sky Patrol: total, in-window, cycles, negative, median, range',len(g),len(a),len(h),(h<0).sum(),h.median(),h.min(),h.max())
    for col in ('clean','v518'):
        y=a.groupby('cycle')[col].median().dropna()
        print(col,len(y),y.median(),(y<0).sum())
    print('Drop each camera',[(cam,round(float(a[a.camera!=cam].groupby('cycle').res.median().median()),4)) for cam in a.camera.unique()])
    print('Half-width sensitivity',[(w,round(float(g[abs(g.dt)<=w].groupby('cycle').res.median().median()),4)) for w in (.2,.25,.35,.5)])
    extra=h[~h.index.isin(read('windows').E)]
    print('Outside TESS cycles',len(extra),(extra<0).sum(),extra.median())
    series=read('series')
    for win in read('windows').itertuples():
        if win.E not in h.index:continue
        target=a[a.cycle==win.E].t.median()
        rows=series[series.s==win.s]
        nearest=rows.loc[abs(rows.time-target).idxmin()]
        print('Common cycle, ground time, ground residual, nearest TESS time and profile',win.E,target,h[win.E],nearest.time,nearest.profile)
    print('Cycle, camera, residual')
    print(a.groupby(['cycle','camera']).res.agg(['size','median']).round(3).to_string())
    r=read('ground_phases')
    zero=r[r['shift'].eq(0)].iloc[0]
    assert zero.cycles==len(h) and abs(zero['median']-h.median())<1.e-6
    p=r[(r['shift'].abs()>=1.5)&(r.cycles>=15)]
    print('Ground control phases, lowest residual, deeper',len(p),p['median'].min(),(p['median']<=h.median()).sum())
    print(read('ground_tests').round(5).to_string(index=False))

def profile(series,windows):
    z=series.merge(windows[['s','mid']],on='s')
    z['hour']=(z.time-z.mid)*24
    # Nominal 3 h bins, give each sector one vote inside each bin.
    z['bin']=3*np.floor(z.hour/3+.5)
    g=z[z.bin.abs()<=36].groupby(['bin','s']).profile.agg(['size','median'])
    a=g['median'].where(g['size']>=2).unstack()
    b=a.drop(columns=[12,66])
    out=pd.DataFrame({'all_sectors':a.median(axis=1),'without_12_66':b.median(axis=1),
                      'n_all':a.count(axis=1),'n_reduced':b.count(axis=1)})
    return out.join(a.add_prefix('s')).rename_axis('hour').reset_index().round(4)

def tess():
    w=read('windows')
    m=read('maps')
    series=read('series')
    phases=read('phases')
    timing=read('timing')
    assert w.s.tolist()==[12,39,66,93,102,103]
    assert np.allclose(w.mid,T+P*w.E,rtol=0,atol=.0001)
    for x in w.itertuples():
        z=series[series.s==x.s]
        a=m[m.s==x.s]
        amp=-(z.residual@z.projected)/(z.projected@z.projected)
        core=(z.time-x.mid).abs()<=.25
        assert len(z)==x.used and core.sum()==x.core
        assert np.allclose([amp,a.deficit@a.weight],x.amplitude,atol=.0001)
        assert abs(z.profile[core].median()+x.box)<.001
        trial=timing[timing.s.eq(x.s)]
        best=(trial.amplitude*np.sqrt(trial.information)).idxmax()
        assert abs(x.shift-trial.loc[best,'shift'])<.001
        def cost(y,source):
            design=np.stack([a[source],np.ones(len(a)),a.x,a.y],axis=1)/a.scatter.to_numpy()[:,None]
            data=a[y]/a.scatter
            return np.linalg.norm(data-design@np.linalg.lstsq(design,data,rcond=None)[0])**2
        names=['giant','eb','v518','se','west','close']
        score=[cost('deficit',name) for name in names]
        eb=[cost('eb_deficit',name) for name in names]
        print('Map scores',x.s,'giant, EB, V518, SE, west, close',np.round(score,1), 'binary minimum',names[np.argmin(eb)])
        assert score[0]<min(score[1:5]) and np.argmin(eb)==1
    print(w[['s','mid','core','coverage','amplitude','joint','box','east','north','shift']].round(3).to_string(index=False))
    print('TESS-only exploratory timing fit [P, BTJD intercept]',np.polyfit(w.E,w.mid+w['shift'],1))
    print('Median offsets in arcsec',w.east.median(),w.north.median())
    print('Nominal TIC flux ratio (%)',100*w.amplitude.median()/10**((20.44-13.127)*.4))
    print('Main, box and joint amplitudes in electrons/s, shared shifts and maximum control')
    eligible=phases[(phases.coverage>=.4)&(phases.information>=.15)&(phases['shift'].abs()>=1.5)]
    for skip in [[],[12,66],[12,66,103],[12,66,93,103]]:
        z=w[~w.s.isin(skip)]
        control=eligible[eligible.s.isin(z.s)].groupby('shift').amplitude
        v=control.median()[control.count()==len(z)]
        print('Omit',skip,z.amplitude.median(),z.box.median(),z.joint.median(),len(v),v.max())
    all_control=phases[phases['shift'].abs()>=1.5].groupby('shift').amplitude.median()
    observed=phases[phases['shift'].eq(0)].amplitude.median()
    print('Wrapped zero, total shifts, maximum, best shift',observed,len(all_control),all_control.max(),all_control.idxmax())
    print('Median amplitude with widths 0.20 and 0.40 d',w.narrow.median(),w.wide.median())
    print('Period shift (days) with baseline held fixed, median signal')
    for p in [-.002,-.001,0,.00065,.001,.002]:
        val=[]
        for x in w.itertuples():
            q=timing[timing.s==x.s]
            val.append(np.interp(x.E*p,q['shift'],q.amplitude))
        print(p,np.median(val))
    print('Nuisance variants')
    print(read('sensitivity').groupby(['components','harmonics','mask','binary_harmonics']).amplitude.agg(['min','median','max']).round(3))
    q=read('controls').groupby('source').amplitude.median()
    print('Control star medians',q.round(3).values)
    print('Injections',read('injections').recovery.agg(['size','min','max']))
    print('Local aperture checks')
    print(read('local').pivot(index='s',columns=['days','pc'],values='loss').round(2))
    curve=profile(series,w)
    np.testing.assert_allclose(curve.to_numpy(),read('profile').to_numpy(),rtol=0,atol=.00011,equal_nan=True)
    print('Empirical center bin',curve[curve.hour==0].to_string(index=False))
if __name__=='__main__':
    import argparse,subprocess,sys
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--rebuild',type=Path,help='Download and reduce raw data in a separate work directory')
    args=parser.parse_args()
    if args.rebuild:
        folder=args.rebuild.resolve()
        if folder==D:parser.error('Use a separate work directory')
        folder.mkdir(parents=True,exist_ok=True)
        for name in ['fetch','cut','cal','pixels','local','gaia','sky']:
            subprocess.run([sys.executable,str(D/(name+'.py'))],cwd=folder,check=True)
        D=folder
        profile(read('series'),read('windows')).to_csv(D/'profile.csv',index=False)
    archival()
    tess()
    ground()
    print('All numerical consistency checks passed.')
