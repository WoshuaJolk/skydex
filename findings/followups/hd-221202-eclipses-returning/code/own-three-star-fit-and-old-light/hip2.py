"""Does any allowed solution remove the 1991 mismatch?"""
from hiptest import *
V=json.load(open('var.json'))
for n,c,x in V:
    x=np.array(x);m=dips(0,x);i=np.argmin(abs(yr(t)-1991.58)+(m<m.max()));j=m.argmax();print(f'{n:22s} fit chi2 {c:.0f}; Hipparcos chi2 {chi(m):.1f} (no dips {chi(m*0):.1f}); deepest forecast {yr(t[j]):.2f} {m[j]:.3f} seen {r[j]:.3f}+-{er[j]:.3f}; without that image {chi(m)-chi(m*0):.1f}')
