"""Size of the orbit from the sky (needs the parallax) against the size from the speeds (does not)"""
import pandas as pd,numpy as np
O=pd.read_csv('orb.csv');S=pd.read_csv('src.csv').set_index('source_id');M=pd.read_csv('nss_masses.csv').set_index('source_id');g=np.random.default_rng(3);n=200000
for sid in(5597869062894792192,1979834822280900224):
    o=O[(O.source_id==sid)&(O.solution_type=='Orbital')].iloc[0];b=O[(O.source_id==sid)&(O.solution_type=='SB1')].iloc[0];s=S.loc[sid];N=lambda v,e:v+e*g.normal(size=n)
    a1si=N(b.semi_amplitude_primary,b.semi_amplitude_primary_error)*N(b.period,b.period_error)*86400*np.sqrt(1-N(b.eccentricity,b.eccentricity_error)**2)/(2*np.pi)/1.495979e8
    i=np.radians(N(o.inclination,o.inclination_error));a1=a1si/np.sin(i);a0=N(o.semi_major_axis,o.semi_major_axis_error);print(sid,'tilt %.1f, giant orbit from speeds %.3f +- %.3f au'%(o.inclination,a1.mean(),a1.std()),'bias',s.tentative_parallax_bias)
    P=o.period/365.25
    for nm,z in(('raw parallax',0.),('offset -0.03',-.03),('Gaia DR4 offset',s.tentative_parallax_bias)):
        w=N(o.parallax,o.parallax_error)-z;r=a0/w/a1;out=[]
        for m1 in(1.5,2.5,3.0):
            f=a1**3/P**2;m2=np.full(n,3.)
            for _ in range(60):m2=(f*(m1+m2)**2)**(1/3)
            B=m2/(m1+m2);be=B*(1-r);fl=be/(1-be);out.append('M1 %.1f: M2 %.2f, light %.3f (%.3f to %.3f)'%(m1,np.median(m2),*np.percentile(fl,[50,16,84])))
        print('  %-16s parallax %.3f, sky/speeds %.3f +- %.3f |'%(nm,o.parallax-z,np.median(r),r.std()),'; '.join(out))
