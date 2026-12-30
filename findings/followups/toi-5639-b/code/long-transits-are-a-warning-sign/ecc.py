# measured eccentricities of small planets on short orbits, NASA Exoplanet Archive; and the time in which tides make the orbit of TOI-5639 b round
import csv,math
R=[r for r in csv.DictReader(open('ecc.csv')) if r['pl_orbeccen'] and r['pl_orbeccenlim']=='0' and r['pl_orbeccenerr1'] and float(r['pl_orbeccen'])>0]
for lo,hi in((0,5),(2.5,5)):
    S=[r for r in R if lo<float(r['pl_orbper'])<hi]; s=[(r['pl_name'],float(r['pl_orbper']),float(r['pl_rade']),float(r['pl_orbeccen']),float(r['pl_orbeccenerr2'] or 0)) for r in S]; big=[x for x in s if x[3]>=.35]; print('period %.1f-%.0f d, below 6 Earth radii: %d with a measured eccentricity; 0.35 or more: %d'%(lo,hi,len(s),len(big)),big)
G=6.674e-11; M=.72*1.989e30; mp=9*5.972e24; Rp=2.92*6.371e6; P=3.3957*86400; a=(G*M*P*P/4/math.pi**2)**(1/3); n=2*math.pi/P
for Q in(1e3,1e4,1e5): print("Q' %g: %.1e years"%(Q,4/63*Q*(mp/M)*(a/Rp)**5/n/3.156e7))
for r in(1.3,3.3/2.38,3.1/2.38): print('duration ratio %.2f needs e >= %.2f'%(r,(r*r-1)/(r*r+1)))
