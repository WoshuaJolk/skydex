"""The brightening of October 2020 night by night, and the same nights for the neighbours"""
import io,contextlib,numpy as np
from astropy.time import Time
with contextlib.redirect_stdout(io.StringIO()):
    from sp import nights,S
for b in'rg':
    n=nights('star',b).astype(float);n['m']-=n.m.median();k=n.t.between(59080,59240);print(b,[(Time(a,format='mjd').iso[2:10],round(c,2)) for a,c in zip(n.t[k],n.m[k])])
w=[]
for i in S:
    if i=='star':continue
    n=nights(i,'r').astype(float);x=(n.m-n.m.median())[n.t.between(59123,59142)];w.append((round(x.median(),2),round(x.min(),2)))
print('neighbours, r, 1 to 19 October 2020: median and brightest of each',sorted(w)[:6],'n',len(w))
