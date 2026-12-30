"""Does the star move on the sky as the published speed orbit demands? Raw Gaia passes; period, eccentricity, time and angle from the speed orbit; only tilt and direction free (4 numbers, linear)."""
import csv,sys,numpy as np
from orbit import reduce_epochs,kepler
csv.field_size_limit(10**9)
S={'f':'152503091702757632','g':'3427396997566485504'}
O={r['source_id']:r for r in csv.DictReader(open('orb.csv'))};G={r['source_id']:r for r in csv.DictReader(open('g4.csv'))}
def run(k,rng=np.random.default_rng(1)):
    i=S[k];d=reduce_epochs(list(csv.DictReader(open(f'ea/{i}.csv'))));d={x:np.array(d[x],float) for x in('t','psi','y','s','f')};o={x:float(O[i][x]) for x in('period','eccentricity','t_periastron','arg_periastron','semi_amplitude_primary')};g=G[i];plx=float(g['parallax'])-float(g['tentative_parallax_bias'])
    P=o['period']/365.25;e=o['eccentricity'];w=np.radians(o['arg_periastron']);T=o['t_periastron']/365.25;asini=o['semi_amplitude_primary']/4.74047*P*np.sqrt(1-e*e)/2/np.pi
    sp,cp=np.sin(d['psi']),np.cos(d['psi']);B=np.array([sp,cp,sp*d['t'],cp*d['t'],d['f']]).T
    def xy(P_,T_):E=kepler(2*np.pi*((d['t']-T_)/P_%1),e);return np.cos(E)-e,np.sqrt(1-e*e)*np.sin(E)
    def chi(y,s,A):W=1/s;p=np.linalg.lstsq(A*W[:,None],y*W,rcond=None)[0];r=(y-A@p)*W;return r@r,p
    s=d['s'];c0,p0=chi(d['y'],s,B);n=len(s);ja=0.
    while chi(d['y'],np.hypot(s,ja),B)[0]>n-5:ja+=.002
    s=np.hypot(s,ja);c0,p0=chi(d['y'],s,B);X,Y=xy(P,T)
    def orb(ci,Om,a):   # a in mas (star's own orbit), dark companion
        c_,s_,C,Z=np.cos(w),np.sin(w),np.cos(Om),np.sin(Om);ra=(c_*Z+s_*C*ci)*X+(-s_*Z+c_*C*ci)*Y;de=(c_*C-s_*Z*ci)*X+(-s_*C-c_*Z*ci)*Y;return a*(sp*ra+cp*de)
    # smallest chi2 for the demanded orbit over all tilts and directions
    b=[]
    for ci in np.linspace(-.98,.98,40):
        for Om in np.linspace(0,2*np.pi,49)[:-1]:b.append((chi(d['y']-orb(ci,Om,asini*plx/np.sqrt(1-ci*ci)),s,B)[0],ci,Om))
    m=min(b);cf=chi(d['y'],s,np.c_[B,sp*X,cp*X,sp*Y,cp*Y])
    print(k,i,'passes %d extra noise %.3f mas, G %.1f | demanded orbit a sin i %.3f AU = %.3f mas'%(n,ja,float(g['phot_g_mean_mag']),asini,asini*plx),'| no wobble chi2 %.1f; demanded wobble, best tilt %.1f (%+.1f), tilt %.0f; free size at that period %.1f'%(c0,m[0],m[0]-c0,np.degrees(np.arccos(m[1])),cf[0]))
    # largest wobble allowed, and planted ones
    sc=[]
    for f in np.arange(0,1.51,.1):sc.append(min(chi(d['y']-orb(ci,Om,f*asini*plx/np.sqrt(1-ci*ci)),s,B)[0] for ci in np.linspace(-.95,.95,14) for Om in np.linspace(0,2*np.pi,25)[:-1])-c0)
    print('   cost of a wobble of x times the demanded size:',' '.join('%.1f:%+.1f'%(f,c) for f,c in zip(np.arange(0,1.51,.1),sc)))
    q=[]
    for _ in range(300):
        ci=rng.uniform(-.95,.95);Om=rng.uniform(0,6.28);y=B@p0+orb(ci,Om,asini*plx/np.sqrt(1-ci*ci))+rng.normal(0,1,n)*s;q.append(chi(y,s,B)[0]-chi(y,s,np.c_[B,sp*X,cp*X,sp*Y,cp*Y])[0])
    print('   planted demanded orbits: gain in chi2 median %.0f, smallest of 300 %.0f; real data %.1f'%(np.median(q),min(q),c0-cf[0]))
if __name__=='__main__':
    for k in S:run(k)
