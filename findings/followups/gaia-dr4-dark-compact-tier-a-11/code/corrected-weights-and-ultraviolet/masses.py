"""Weights of the unseen sides from the Gaia DR4 tables: raw parallax, parallax with the Gaia DR4 offset, and speeds alone"""
import pandas as pd,numpy as np,sys
n=200000
def m2of(f,m1):
    m=np.full(n,2.)
    for _ in range(80):m=(f*(m1+m)**2)**(1/3)
    return m
def main(cat):
    N=pd.read_csv('nss.csv');S=pd.read_csv('src.csv').set_index('source_id');out=[]
    for r in cat.itertuples():
        g=np.random.default_rng(1);G=lambda v,e:v+e*g.normal(size=n);sid=r.source_id;o=N[(N.source_id==sid)&(N.solution_type!='SB1')]
        if not len(o):print(sid,'no Gaia orbit');continue
        o=o.iloc[0];b=S.tentative_parallax_bias[sid];sb=N[(N.source_id==sid)&(N.solution_type=='SB1')];P=o.period/365.25;a0=G(o.semi_major_axis,o.semi_major_axis_error);px=G(o.parallax,o.parallax_error);m1=r.sh_m1_msun
        q=lambda x:'%.2f (%.2f to %.2f)'%tuple(np.percentile(x,[50,5,95]))
        k=(sb.iloc[0] if len(sb) else o);K=k.semi_amplitude_primary;t='%d %-24s plx %.3f offset %.3f m1 %.2f entry %.2f'%(sid,o.solution_type,o.parallax,b,m1,r.m2_cal_msun)
        mr,mc=(m2of((a0/(px-z))**3/P**2,m1) for z in(0,b));t+=' | sky raw %s, with offset %s'%(q(mr),q(mc))
        if K==K:
            a1=G(K,k.semi_amplitude_primary_error)*k.period*86400*np.sqrt(1-k.eccentricity**2)/(2*np.pi)/1.495979e8/np.sin(np.radians(G(o.inclination,o.inclination_error)))
            rr,rc=(a0/(px-z)/a1 for z in(0,b));ms=m2of(a1**3/P**2,m1);B=ms/(m1+ms);be=B*(1-rc);fl=be/(1-be)
            t+=' | speeds %s | sky/speeds raw %.3f, offset %.3f +- %.3f | light of the companion / giant %.3f +- %.3f'%(q(ms),np.median(rr),np.median(rc),rc.std(),np.median(fl),fl.std())
        print(t)
if __name__=='__main__':
    main(pd.read_csv('../../../../code/gaia-dr4-dark-compact-tier-a-11/catalog_11.csv'))
    main(pd.DataFrame([dict(source_id=6108504974611129088,sh_m1_msun=.922,m2_cal_msun=2.84)]))
