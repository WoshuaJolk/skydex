"""Recomputes the numbers quoted for WR 106 from the attached tables. Needs Python 3 and numpy; no network."""
import csv,datetime
from pathlib import Path
import numpy as np
H=Path(__file__).parent
P=[r for r in csv.DictReader(open(H/'plates.csv'))];N=list(csv.DictReader(open(H/'neighbours.csv')))
jd=np.array([float(r['jd']) for r in P]);m=np.array([float(r['mag_blue']) for r in P]);s=np.array([float(r['scatter_mag']) for r in P]);name=[r['plate'] for r in P]
good=s<=.25;date=lambda j:(datetime.datetime(2000,1,1,12)+datetime.timedelta(days=j-2451545)).strftime('%d %b %Y')
print(len(P),'plates measured,',good.sum(),'with neighbour scatter up to 0.25 mag')
ia=np.array([n.startswith('a') and n[1].isdigit() for n in name])
w41=(jd>2430190)&(jd<2430222);fall=(jd>2430147)&(jd<2430222);w48=ia&(jd>2432790)&(jd<2432805)
quiet=good&~((jd>2430141)&(jd<2430232))&~((jd>2432790)&(jd<2432820))
def show(t,k):print(f'{t}: {k.sum()} plates, {date(jd[k].min())} to {date(jd[k].max())}, median {np.median(m[k]):.2f}, range {m[k].min():.2f} to {m[k].max():.2f}')
show('Normal, all good plates',quiet);show('Last plates before the 1941 fall',good&(jd>2430110)&(jd<2430141));show('1941 fall and minimum',good&fall);show('1941 minimum',good&w41)
show('Recovery plate 1941',np.array(name)=='rb10988');show('1942',good&(jd>2430500)&(jd<2430560));show('A plates, normal',quiet&ia);show('A plates, 1948 fade',good&w48);show('August 1948 before',good&(jd>2432760)&(jd<2432768))
D=lambda k,b:np.median(m[k])-np.median(m[b]);b41=good&(jd>2430110)&(jd<2430141)
print(f'Depth 1941 {D(good&w41,quiet):.2f} mag, 1948 {D(good&w48,quiet&ia):.2f} mag')
V=np.array([[float(r[n]) if r[n] else np.nan for n in name] for r in N])
for t,k,b in(('1941',good&w41,quiet&~ia),('1948',good&w48,quiet&ia)):
    d=[]
    for v in V:
        if np.isfinite(v[k]).sum()>=4 and np.isfinite(v[b]).sum()>=8:d.append(np.nanmedian(v[k])-np.nanmedian(v[b]))
    d=np.array(d);print(f'Neighbours, {t}: {len(d)} stars, changes {d.min():+.2f} to {d.max():+.2f} mag, spread {d.std():.2f}')
