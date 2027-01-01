"""Recheck fixed candidate lists in Gaia DR4. Requires NumPy and pandas.
No network access. Use --queries for public ADQL and --fields DIR for
re-counts from TAP exports. This does not rerun the original sky search.
"""
import argparse
from pathlib import Path
import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
CUT = """phot_g_mean_mag <= 19.2 AND bp_rp IS NOT NULL
 AND parallax BETWEEN 0.18 AND 3.5 AND parallax >= 3*parallax_error
 AND pmra_error <= 0.45 AND pmdec_error <= 0.45"""
# Transform Galactic unit row vectors to ICRS.
ROT = np.array([[-.0548755604162154,-.8734370902348850,-.4838350155487132],
                [.4941094278755837,-.4448296299600112,.7469822444972189],
                [-.8676661490190047,-.1980763734312015,.4559837761750669]])
WINDOWS = dict(narrow=(.06,.18), base=(.085,.25), wide=(.12,.35))

def load(path):
    return pd.read_csv(path, dtype={'source_id':'str'}, float_precision='round_trip')

def frame(lon,lat):
    a,b = np.radians([np.asarray(lon),np.asarray(lat)])
    c,s,h,z = np.cos(a),np.sin(a),np.cos(b),np.sin(b)
    return np.stack([c*h,s*h,z],-1), np.stack([-s,c,0*s],-1), np.stack([-c*z,-s*z,h],-1)

def angles(x):
    a,b,c = x.T
    return np.degrees(np.arctan2(b,a))%360, np.degrees(np.arctan2(c,np.hypot(a,b)))

def pm(f,g):
    # Parallel transport along the short great circle to the candidate centre.
    v = frame(f.l,f.b)[0] @ ROT
    _,east,north = frame(*angles(v))
    r,e,n = frame(g.ra_deg,g.dec_deg)
    t = f.pmra.to_numpy()[:,None]*east + f.pmdec.to_numpy()[:,None]*north
    t -= (v+r)*((t@r)/(1+v@r))[:,None]
    return t@e,t@n

def aperture_counts(g,field,ids):
    r,e,n = frame(g.l_deg,g.b_deg)
    v = frame(field.l,field.b)[0]
    u,w = pm(field,g)
    dp = abs(field.parallax.to_numpy()-g.plx_mas)
    dm = np.hypot(u-g.pmra_masyr,w-g.pmdec_masyr)
    masks = {k:(dp<=p)&(dm<=q) for k,(p,q) in WINDOWS.items()}
    rows=[]
    for i in range(9):
        phi,theta = (i-1)*np.pi/4,np.radians(2.8*g.radius_deg)
        a = r if i==0 else r*np.cos(theta)+(e*np.cos(phi)+n*np.sin(phi))*np.sin(theta)
        sel = v@a >= np.cos(np.radians(g.radius_deg))
        rows.append(dict(group=g.group,aperture=i,total=sel.sum(),
                         **{k:(mask&sel).sum() for k,mask in masks.items()},
                         outside_list=(sel&masks['base']&~field.source_id.isin(ids)).sum()))
    return pd.DataFrame(rows)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--fields',type=Path)
    p.add_argument('--queries',action='store_true')
    a=p.parse_args()
    cat,members,ctrl=[load(HERE/name) for name in ['catalog.csv','members.csv','controls.csv']]
    assert members.source_id.str.fullmatch(r'[0-9]+').all() and members.source_id.is_unique
    assert set(cat.group)==set(members.group)==set(ctrl.group)
    for g in cat.itertuples():
        if a.queries:
            print(f"""-- {g.group}.csv. Use async TAP and check for OVERFLOW.
SELECT source_id,l,b,parallax,pmra,pmdec,phot_g_mean_mag,bp_rp
FROM gaiadr4.gaia_source WHERE l >= {g.l_min} AND l < {g.l_max}
 AND b >= {g.b_min} AND b < {g.b_max} AND {CUT}""")
            continue
        m=members[members.group==g.group]
        z=m[m.consensus==1]
        assert (len(m),len(z))==(g.n_list,g.n_consensus)
        u,w=pm(z,g)
        med=np.median([z.parallax,u,w],axis=1)
        np.testing.assert_allclose(med,[g.plx_mas,g.pmra_masyr,g.pmdec_masyr],atol=1.e-7,rtol=0)
        mad=1.4826*np.median(abs(z.parallax-med[0]))
        np.testing.assert_allclose(mad,g.plx_scatter_mas,atol=1.e-7)
        rv=m[(m.radial_velocity_single_is_valid==True)&(m.rv_invalid_reason==0)&
             (m.rv_assumed_sb2==False)&m.radial_velocity.notna()&
             (m.radial_velocity_error>0)&(m.radial_velocity_error<=10)&
             (m.rv_nb_transits>=5)&(m.rv_single_outlier_probability<=.2)&
             (m.rvs_spec_sig_to_noise>=3)]
        assert (len(rv),rv.consensus.sum())==(g.n_rv,g.n_rv_consensus)
        t=ctrl[ctrl.group==g.group].sort_values('aperture').reset_index(drop=True)
        assert t.aperture.tolist()==list(range(9))
        if a.fields:
            field=load(a.fields/(g.group+'.csv'))
            field.columns=field.columns.str.lower()
            field['source_id']=field.source_id.astype(str)
            assert field.source_id.is_unique and len(field)==g.field_size
            f=field.set_index('source_id').loc[m.source_id]
            for col in ['l','b','parallax','pmra','pmdec','phot_g_mean_mag','bp_rp']:
                np.testing.assert_allclose(f[col],m[col],atol=2.e-5,rtol=0)
            pd.testing.assert_frame_equal(t,aperture_counts(g,field,m.source_id),check_dtype=False)
        print(g.group,len(m),'stars,',len(z),'recurrent. Median parallax, pmRA*, pmDec:',med.round(5),
              'parallax scaled MAD',round(mad,5))
        print('  RV (km/s), errors, consensus:',rv[['radial_velocity','radial_velocity_error','consensus']].values.tolist())
        for k in WINDOWS:
            c,b=t.iloc[0],t.iloc[1:]
            expect=c.total*(b[k].sum()+.5)/(b.total.sum()+1)
            nbeat=(c[k]/c.total>b[k]/b.total).sum()
            print(f'  {k}: {c[k]} vs {expect:.3f}, {c[k]/expect:.3f}x, above {nbeat}/8 controls')
            if k=='base':
                assert c[k]==g.observed
                np.testing.assert_allclose(expect,g.expected,atol=1.e-7)
                assert c.outside_list==g.outside_list
                print('  In aperture and window, outside supplied list:',c.outside_list)
    if not a.queries:
        fig=load(HERE/'sequence.csv')
        lead=members[members.group==cat.group.iloc[0]]
        np.testing.assert_allclose(fig[fig.sample_name=='Candidate'][['bp_rp','phot_g_mean_mag']],
                                   lead[['bp_rp','phot_g_mean_mag']],rtol=0,atol=1.e-7)
        print('Fixed-list verification passed.')

if __name__=='__main__':
    main()

