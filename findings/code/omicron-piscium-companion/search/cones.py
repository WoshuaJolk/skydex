# builds the list of target stars and the query for each batch. usage: cones.py eye shift(0|1); shift 1 moves the sky by half a degree, as a control
import sys,archive,pandas as pd,numpy as np
from concurrent.futures import ThreadPoolExecutor
def eye():
    e=pd.read_csv('eye.csv',dtype={'source_id':str}); e=e.rename(columns=dict(parallax='plx',parallax_error='eplx',phot_g_mean_mag='g')); e['src']='gaia'; e=e[(e.plx>2)&(e.plx/e.eplx>5)]
    h=pd.read_csv('hip.csv'); t=2017.5-1991.25; h['dec2']=h.dec+h.pm_de*t/3.6e6; h['ra2']=h.ra+h.pm_ra*t/3.6e6/np.cos(np.radians(h.dec))
    v=lambda r,d:np.stack([np.cos(np.radians(d))*np.cos(np.radians(r)),np.cos(np.radians(d))*np.sin(np.radians(r)),np.sin(np.radians(d))],-1)
    from scipy.spatial import cKDTree
    d,_=cKDTree(v(e.ra.values,e.dec.values)).query(v(h.ra2.values,h.dec2.values)); x=h[(d*206265>5)&(h.plx>2)&(h.plx/h.e_plx>5)]
    x=pd.DataFrame(dict(source_id='HIP'+x.hip.astype(str),ra=x.ra2,dec=x.dec2,plx=x.plx,eplx=x.e_plx,pmra=x.pm_ra,pmdec=x.pm_de,g=x.hp_mag,src='hipparcos'))
    return pd.concat([e,x],ignore_index=True)
S="source_id,ra,dec,parallax,parallax_error,pmra,pmra_error,pmdec,pmdec_error,phot_g_mean_mag,bp_rp,ruwe,ipd_frac_multi_peak,unreliable_astrometry,radial_velocity,radial_velocity_error"
def cone(r,shift):
    dec=r.dec+(shift if r.dec<89-shift else -shift); rad=min(.2,30*r.plx/3600); p=max(.25*r.plx,1.5); m=12*r.plx/4.74+2
    return f"(1=CONTAINS(POINT(ra,dec),CIRCLE({r.ra:.6f},{dec:.6f},{rad:.5f})) AND parallax>{max(.8,r.plx-p):.2f} AND parallax<{r.plx+p:.2f} AND pmra>{r.pmra-m:.2f} AND pmra<{r.pmra+m:.2f} AND pmdec>{r.pmdec-m:.2f} AND pmdec<{r.pmdec+m:.2f})"
if __name__=='__main__':
    w,s=sys.argv[1],int(sys.argv[2]); t=globals()[w]().sort_values('dec').reset_index(drop=True); t.to_csv(f't_{w}.csv',index=False); K=50; R=list(t.itertuples()); print(w,len(R),t.src.value_counts().to_dict())
    import os; Q={f'raw/{w}{s}_{i//K:03d}':f"SELECT {S} FROM gaiadr4.gaia_source WHERE "+" OR ".join(cone(r,.5*s) for r in R[i:i+K]) for i in range(0,len(R),K)}
    for a in range(3):
        q={k:v for k,v in Q.items() if not os.path.exists(k+'.csv')}
        if not q: break
        try: archive.many(q,10)
        except SystemExit as e: print(e)
