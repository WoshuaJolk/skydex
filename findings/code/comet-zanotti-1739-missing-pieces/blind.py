from strip import *; from lp import trail,passes,signed
P=paths(); x=json.load(open('obs_X2.json')); w=json.load(open('obs_W1.json'))
from astropy.time import Time
def test(k,r,Tc):
    t=Time(r['obstime'].rstrip('Z')).tdb.jd; b,R=P[k]; tp=Tc+np.arange(-40,41,2.); a,d,_,_,_=sky(pos(b,R,tp,t),t); ra,de=float(r['ra']),float(r['dec']); c=np.cos(np.radians(de)); u=(a-ra)*c; v=d-de; best=(9,)
    for i in range(len(tp)-1):
        p=np.array([u[i],v[i]]); q=np.array([u[i+1],v[i+1]])-p; s=np.clip(-(p@q)/(q@q),0,1); m=np.linalg.norm(p+s*q); best=min(best,(m,tp[i]+2*s))
    return best
print('Strip from W1 alone, tested on X2 (true arrival 2027-01-14/15):')
for i in (0,3,40,-1):
    r=x[i]; print(r['obstime'][:10],' '.join('%s: %.2f deg off, arrival read as %s'%(k,m,cal(T)[:10]) for k in ('W1_0','W1_1') for m,T in [test(k,r,jd(2027,1,15))]))
print('Strip from X2 alone, tested on W1 (true arrival 2026-12-07/08):')
for i in (0,40,-1):
    r=w[i]; print(r['obstime'][:10],' '.join('%s: %.2f deg off, arrival read as %s'%(k,m,cal(T)[:10]) for k in ('X2_0','X2_1') for m,T in [test(k,r,jd(2026,12,8))]))
# fresh dust shed in 1739, arriving in later years: does Earth meet it?
b,R=P['X2_1']; C_=[]
for doy in range(0,366,40):
    tps,S,T,r=trail(b,R,2027,2030,20,4.,.12,ref=doy)
    for s in passes(tps,r): C_.append((s[0],s[2]-jd(int(cal(s[2])[:4])),cal(s[1])[:10]))
C_.sort(); print('dust seasons',[(round(float(c[0]),4),c[2]) for c in C_[:6]])
tps,S,T,r=trail(b,R,2026,2070,14,.5,.12,ref=C_[0][1]); L=sorted((float(s[0]),cal(s[1])[:16],float(s[0]*signed(s[1],s[4]))) for s in passes(tps,r)); print('closest dust years',[(round(l[2],4),l[1]) for l in L[:5]])
