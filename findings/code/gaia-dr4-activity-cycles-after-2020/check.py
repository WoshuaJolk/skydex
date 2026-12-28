"""The shares, errors and star counts of the page from stars.csv, and the shares of the two example stars from their light curves.  uv run --with numpy,pandas python check.py"""
import numpy as np,pandas as pd
from measure import *
S=pd.read_csv('stars.csv'); rng=np.random.default_rng(3); PC=['190-216','216-330','400-600','600-900','900-1430']; SC=['4-8','8-15','15-30','30+']
# listed stars per class (rows period, columns wave half-size) among 5,204 isolated ones in 448 random files of the DR4 light curves: the weights of the main sample
N=np.array([[311,154,81,45],[424,114,42,7],[576,195,56,15],[744,365,112,30],[1100,564,197,72]],float)
def rows(x,k,w): a=x[[f'{k}_{w}_xx',f'{k}_{w}_xy']].to_numpy(float); return a[np.isfinite(a).all(1)]
def share(a,n=2000): i=rng.integers(len(a),size=(n,len(a))); return a[:,1].sum()/a[:,0].sum(),(a[i,1].sum(1)/a[i,0].sum(1)).std(),len(a)
def weighted(x,k,w,pcs):
    u=e=t=n=0
    for i in pcs:
        for j in range(4): s=share(rows(x[(x.period_class==PC[i])&(x.size_class==SC[j])],k,w)); u+=N[i,j]*s[0]; e+=(N[i,j]*s[1])**2; t+=N[i,j]; n+=s[2]
    return u/t,np.sqrt(e)/t,n
f=lambda s:f'{s[0]+0:+.2f}+-{s[1]:.2f} ({s[2]:3d})'
E_GROUPS=GR=[('all periods',range(5)),('190-330 d',(0,1)),('400-600 d',(2,)),('600-1430 d',(3,4))]; KN=dict(star='listed star',steady='steady star',added='wave added to steady star'); T={}
if __name__=='__main__':
    print('main sample with ZTF:',int(S[(S['sample']=='main')&S[[f'star_{w}_xx' for w in 'abc']].notna().any(axis=1)].shape[0]),'| listed stars drawn',S[S['sample']!='red_giant'].source_id.nunique(),'with ZTF in at least one window',S[(S['sample']!='red_giant')&S[[f'star_{w}_xx' for w in 'abc']].notna().any(axis=1)].source_id.nunique(),'| last Gaia visit of a star:',2010+S.last_gaia_visit.quantile([0,.5,1]).div(365.25).round(2).to_numpy())
    q=S[(S['sample']!='red_giant')&S[[f'star_{w}_xx' for w in 'abc']].notna().any(axis=1)]; print('listed stars with ZTF by sample:',q.groupby('sample').size().to_dict(),'| in two samples:',int(q.source_id.duplicated().sum()))
    print('\nshare of the listed wave seen by ZTF, in phase (number of stars)\n'+' '*55+'both watching      next two years     later (to October 2025)')
    m=S[S['sample']=='main']
    for n,p in GR:
        for k in KN: print(f'main     {n:12s}{KN[k]:28s}',*[f(weighted(m,k,w,p)) for w in 'abc'])
    for s in ('repeat','second'):
        for n,p in GR:
            x=S[(S['sample']==s)&S.period_class.isin([PC[i] for i in p])]
            if len(x) and not (s=='second' and n=='all periods'):
                for k in KN: print(f'{s:9s}{n:12s}{KN[k]:28s}',*[f(share(rows(x,k,w))) for w in 'abc'])
    print('\nby size of the wave, all samples, both watching / next two years / later')
    for n,p in GR[1:]:
        for q,lo,hi in (('under 15 mmag',0,15),('15 mmag or more',15,1e9)): x=S[(S['sample']!='red_giant')&S.period_class.isin([PC[i] for i in p])&S.half_size_mmag.between(lo,hi,inclusive='left')].drop_duplicates('source_id'); print(f'{n:12s}{q:18s}',*[f(share(rows(x,'star',w))) for w in 'abc'])
    print('\none colour alone, main, all periods:',{b:[round(weighted(m.assign(**{f'one_{w}_xx':m[f'star_{w}_xx'].where(m[f'star_{w}_{b}'].notna()),f'one_{w}_xy':m[f'star_{w}_{b}']*m[f'star_{w}_xx']}),'one',w,range(5))[0].item(),2) for w in 'abc'] for b in 'gr'},'(approximate weights)')
    r=S[S['sample']=='red_giant']; print('\nred giants from the long-period variable list, share next two years / later:'); u=(r.star_b_xy/r.star_b_xx).dropna(); v=(r.star_c_xy/r.star_c_xx).dropna(); print(' next two years: lowest %.2f, median %.2f of %d;'%(u.min(),u.median(),len(u)),'later: upright %d of %d, median %.2f'%((v>0).sum(),len(v),v.median()))
    print('\nsimulated cycles above 600 d whose length varies (cycle_lengths.csv):\n'+pd.read_csv('cycle_lengths.csv').to_string(index=False))
    print('\ntwo example stars, from their light curves (example_stars.csv) against stars.csv')
    E=pd.read_csv('example_stars.csv')
    for s,x in E.groupby('source_id'):
        q=S[S.source_id==s].iloc[0]; g=x[x.survey=='Gaia']; f0=gaia_wave(g.t,g.mag,q.period_d); z=[(b[0],y.t.to_numpy(),y.mag.to_numpy()) for (b,_),y in x[x.survey=='ZTF'].groupby(['band','ztf_object'])]; o=shares(f0,z); print(s,'period',round(q.period_d),'d, half-size %.0f mmag:'%(f0['A']*1e3),[round(float(both(o,w)[1]/both(o,w)[0]),2) for w in 'abc'],'table',[round(float(q[f'star_{w}_xy']/q[f'star_{w}_xx']),2) for w in 'abc'])
