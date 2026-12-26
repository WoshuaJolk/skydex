"""Known lunar and terrestrial transit sign tests at Uranus, plus population table."""
from datetime import datetime, timedelta
from scipy.optimize import minimize_scalar
import numpy as np
import pandas as pd
from transits import get_inputs, OUT, INP, RE, RM, RS, DAY, C
import spiceypy as sp

JD0=datetime(2000,1,1,12)
def benchmark():
    # Walker's simultaneous-geometry canon gives these signs, not light-time
    # corrected timings. Use the Uranus system barycentre as the observer.
    sp.furnsh(str(INP/'de440s.bsp'))
    try:
        def ray(body,t):
            x,lt=sp.spkpos(body,t,'J2000','CN','7')
            return x,np.linalg.norm(x)
        def gap(t,body,radius):
            s,ds=ray('SUN',t)
            p,dp=ray(body,t)
            return (sp.vsep(s,p)-np.arcsin(RS/ds)-np.arcsin(radius/dp))*dp
        for date,moon_only in [('1940-11-16',True),('2024-11-17',False),
                               ('2033-12-25',True),('2064-05-14',True)]:
            t0=(datetime.fromisoformat(date)-JD0).total_seconds()
            miss=[]
            for body,r in [('EARTH',RE),('MOON',RM)]:
                fit=minimize_scalar(lambda t: gap(t+t0,body,r),bounds=(-3*DAY,3*DAY),
                                    method='bounded')
                assert fit.success
                miss.append(fit.fun)
            print('Uranus sign control',date, 'gaps/km',np.round(miss,1))
            assert (miss[0]>0 and miss[1]<0) if moon_only else (miss[0]<0 and miss[1]>0)
    finally:
        sp.kclear()

def compare():
    exact=pd.read_csv(OUT/'contacts_DR4.csv')
    grid=pd.read_csv(OUT/'pairs.csv.gz',dtype={'source_id':str})
    tg=grid[grid.source_id=='35226776302030976'].set_index('season')
    for body,col,field in [('EARTH','earth_miss','miss_km'),('MOON','moon_inside','inside_km')]:
        ref=exact[exact.body==body].set_index('season').loc[tg.index,field]
        delta=np.abs(tg[col]-ref)
        print(body,'maximum absolute error vs SPICE, all 50 seasons (km)',delta.max())
        assert delta.max()<.1

def publish():
    df=get_inputs()
    g=pd.read_csv(OUT/'tested_events.csv',dtype={'source_id':str}).merge(
        df[['source_id','ruwe','rv_src','parallax','parallax_error','erv']],
        validate='many_to_one',on='source_id')
    g['clean']=g.ruwe.lt(1.4)&g.rv_src.eq('Gaia DR4')
    g['moon_date_tdb']=[(JD0+timedelta(seconds=float(t))).date().isoformat() for t in g.moon_t]
    g['pc']=1000/g.parallax
    g=g.sort_values(['pc','season'])
    fields=['source_id','season','moon_date_tdb','pc','earth_miss','moon_inside',
            'e_sd','m_sd','n','keep_contact_geometry','keep_1000km','clean']
    g[fields].to_csv(OUT/'catalog.csv',index=False,float_format='%.3f')
    for x in [g,g[g.clean],g[g.keep_contact_geometry==g.n]]:
        print('Events, sources, all MC signs held',len(x),x.source_id.nunique(),
              sum(x.keep_contact_geometry==x.n))
    print('Rows changing signs',g.loc[g.keep_contact_geometry<g.n,'source_id'].value_counts())
    print('First six clean by distance')
    print(g[g.clean].drop_duplicates('source_id')[['source_id','pc']].head(6))

if __name__=='__main__':
    benchmark()
    compare()
    publish()
