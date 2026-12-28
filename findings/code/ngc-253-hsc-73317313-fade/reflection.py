"""Check the reported comparisons using only reduced tables and Python 3."""
from pathlib import Path
import csv
root=Path(__file__).resolve().parent
def rows(table,**want):
    with (root/('reflection-'+table+'.csv')).open(encoding='utf8') as f:
        return [r for r in csv.DictReader(f) if all(r[k]==str(v) for k,v in want.items())]
def one(table,**want):
    result=rows(table,**want)
    assert len(result)==1,(table,want,len(result))
    return result[0]
def summed(items,k):
    return sum(float(r[k]) for r in items)
x=rows('chandra',era='after',hard=False,rad=2)
b=summed(x,'expected')
seconds=sum(float(one('times',obs=r['obs'])['duration']) for r in x)
assert len(x)==14 and summed(x,'n')==3 and round(b,2)==3.93 and round(seconds)==309199
print(f'Chandra: {seconds/3600:.2f} h, three counts vs {b:.2f} expected')
u=rows('swift',v=1,keep=True)
assert summed(u,'raw')==82 and round(summed(u,'sky'),1)==81.8
assert len({r['file'] for r in rows('atca')})==23
w=one('wfi',ref=15938,high=1.65,flex=False,set='all')
assert round(float(w['flux']),2)==2.93 and round(float(w['mad']),2)==0.87
p=one('hubble',grid=0)
assert int(p['n'])==255 and round(100*float(p['rank']),2)==0.21
d=one('change',k='all-20',match='dark',grid=0,variant=0,model='zero')
assert int(d['n'])==112 and int(d['n'])-int(d['below'])==8
assert round(float(d['flux'])-float(d['median']),3)==0.046
print('2020 signal trials: 0.21% at least as faint. Later apparent rise matched by 8 of 112.')
assert len(rows('broad',used=True))==123 and len(rows('narrow',used=True))==329
q={r['name']:float(r['value']) for r in rows('june',site='C',mode='free',early=False)}
s=q['JT']/q['Jsum']
assert round(100*s)==60
for frac,expected in [(0.,(9,13)),(.1,(13,17))]:
    t=[float(r['tail']) for r in rows('trials',site='C',early=False,jitter=0.06,June=frac,Oct=0.5)]
    assert (round(100*min(t)),round(100*max(t)))==expected
    print(f'June share in one fit: {s:.1%}. Trials with {frac:.0%} meeting statistic: {min(t):.1%} to {max(t):.1%}')
a={r['key']:float(r['flux']) for r in rows('star',seed=250,N=58)}
h=one('hot',mode='nominal',width=265,tau=1.42)
for key,star,hot in [('N360',1.65,.20),('F444',3.68,.88),('M77',17.03,11.58)]:
    assert (round(a[key],2),round(float(h[key]),2))==(star,hot)
    print(f'{key}: {a[key]:.3f} vs {float(h[key]):.3f} microJy, ratio {a[key]/float(h[key]):.2f}')
assert round(float(one('shell',lum=110500,src=3100,name='main')['F77'])/31.75)==14
