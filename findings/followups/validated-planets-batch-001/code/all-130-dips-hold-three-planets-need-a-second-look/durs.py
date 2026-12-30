# transits that looked too long, with star sizes from the TESS lists: measured duration against the longest central transit on a circular orbit
import csv; from load import cat
C={c['object_name']:c for c in cat()}; T={r['TIC ID']:r for r in csv.DictReader(open('toi.csv'))}; T.update({r['TIC ID']:r for r in csv.DictReader(open('ctoi.csv')) if r['TIC ID'] not in T})
for n in('TIC 262592239.01','TIC 402128501.01','TIC 91231965.01','TOI-4172.01','TOI-6459.01','TOI-7047.01'):
    c=C[n]; r=T.get(c['tic'])
    try: R=float(r['Stellar Radius (R_Sun)']); g=float(r['Stellar log(g) (cm/s^2)'] or 0)
    except Exception: print(n,'no star data'); continue
    P=float(c['period_days']); rho=10**(g-4.438)/R if g else None; k=(float(c['depth_ppm'])*1e-6)**.5
    if rho: Tm=13*(P/365.25)**(1/3)*rho**(-1/3)*(1+k); print('%-18s P %.3f measured %.2f h, longest %.2f h, ratio %.2f | star R %.2f logg %.2f Teff %s; R from depth %.2f; listed duration %s'%(n,P,float(c['duration_hours']),Tm,float(c['duration_hours'])/Tm,R,g,r['Stellar Eff Temp (K)'],float(c['radius_earth'])/109.1/k,r.get('Duration (hours)') or r.get('Duration (hrs)')))
