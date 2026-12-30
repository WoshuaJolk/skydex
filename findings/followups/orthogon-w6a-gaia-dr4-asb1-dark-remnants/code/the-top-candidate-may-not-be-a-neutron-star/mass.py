"""Mass of a dark companion from Gaia's own orbit table: once from the speeds alone, once from the sky orbit alone. Also the host mass columns and the temperature of the model star behind them. Writes the plot points."""
import csv,numpy as np
from scipy.optimize import brentq
import lit
R=lambda f:{r['source_id']:r for r in csv.DictReader(open(f))}
csv.field_size_limit(10**9);N,A,B=R('nss_two_body_orbit.csv'),R('ap_rvs.csv'),R('ap_xp.csv');G=R('g4.csv')
m2=lambda a,P,M:brentq(lambda m:m**3/(M+m)**2-a**3/P**2,.01,50)
for k,i in lit.ID.items():
    r={q:float(N[i][q]) for q in('period','eccentricity','semi_major_axis','parallax','inclination','semi_amplitude_primary')};P=r['period']/365.25;a1=r['semi_amplitude_primary']*P*np.sqrt(1-r['eccentricity']**2)/(2*np.pi*4.74047)/np.sin(np.radians(r['inclination']));z=-float(G[i]['tentative_parallax_bias'])
    print('==',k,i,'| host mass from the RVS spectrum',A[i]['mass_flame_spec'][:5],'with a model star of',A[i]['teff_flame_model_spec'][:6],'K (measured %s K)'%A[i]['teff_gspspec_calib'][:6],'| from colours',B[i]['mass_flame'][:5],'model',B[i]['teff_flame_model'][:6],'K,',B[i]['mass_gspphot'][:5])
    a0=r['semi_major_axis']/r['parallax'];ac=r['semi_major_axis']/(r['parallax']+z);print('   orbit of the star from speeds %.3f au, from sky %.3f au (ratio %.3f); with the parallax correction %.3f au (ratio %.3f)'%(a1,a0,a0/a1,ac,ac/a1))
    for M in sorted({lit.MH[k][0],lit.ME[k][0]}):print('   host %.2f: dark companion from speeds %.2f, from sky %.2f, from sky with the parallax correction %.2f'%(M,m2(a1,P,M),m2(a0,P,M),m2(ac,P,M)))
    d,c,x=lit.prep(k);w=[]
    for b in np.arange(.7,1.21,.02):c,x=lit.fit(d,[x],'free',lit.MH[k],b=b);w.append((round(b,2),c))
    m=min(q[1] for q in w);f=csv.writer(open(f'pts_{k}.csv','w'));f.writerow(['ratio','dchi2']);f.writerows([(b,round(c-m,2)) for b,c in w if c-m<26])
