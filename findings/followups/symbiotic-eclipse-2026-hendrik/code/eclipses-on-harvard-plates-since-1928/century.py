"""Harvard blue plates: is the star missing or faint in every predicted eclipse, for one average period? With comparison stars on the same plates"""
import pandas as pd,numpy as np,json,glob
from astropy.time import Time
iso=lambda t:Time(t,format='mjd').iso[:10];J=json.load(open('times.json'));D=J['D'];end16=J['c'];A,B_=J['a'],J['b']
c=pd.read_csv('cat2.csv');me=int(c.iloc[0].ref_number);SER=['a','b','mf','i','bi','ay','ax']
d=pd.read_csv('plates_raw.csv',low_memory=False);d['mjd']=d.date_jd-2400000.5;d=d[d.series.isin(SER)].copy();d['key']=d.series+d.plate_number.astype(str)+'_'+d.mosaic_number.astype(str)
# comparison stars: middle blue magnitude 15.5 to 16.3, how many of them are on each plate
S={}
for f in glob.glob('dl/*.csv'):
    r=int(f[3:-4])
    if r==me:continue
    y=pd.read_csv(f,low_memory=False)
    if 'magcal_magdep' not in y:continue
    y=y[y.magcal_magdep.notna()&y.series.isin(SER)]
    if len(y)<60 or not 15.5<y.magcal_magdep.median()<16.3:continue
    S[r]=set(y.series+y.plate_number.astype(str)+'_'+y.mosaic_number.astype(str))
print('comparison stars',len(S));d['frac']=[np.mean([k in s for s in S.values()]) for k in d.key]
g=d.groupby(d.mjd.round()).agg(t=('mjd','mean'),frac=('frac','max'),lim=('limiting_mag_local','max'),n=('key','nunique'),m=('magcal_magdep','median'));g['seen']=g.m.notna()
use=g[g.frac>=.6].copy();print('nights on which at least 60%% of the comparison stars are seen: %d; our star seen on %d, missing on %d'%(len(use),use.seen.sum(),(~use.seen).sum()))
use['low']=~use.seen|(use.m>16.5)
t,low=use.t.values,use.low.values
def ins(P,mid,h=D/2-12):return abs((t-mid+P/2)%P-P/2)<h
def score(P,mid):
    k=ins(P,mid)
    if k.sum()<5:return -99,0,0
    a,b=low[k].mean(),low[~k].mean();L=lambda x,p:(x*np.log(np.clip(p,1e-3,1-1e-3))+(1-x)*np.log(np.clip(1-p,1e-3,1-1e-3))).sum()
    return (L(low[k],a)+L(low[~k],b)-L(low,low.mean()) if a>b else 0),k.sum(),low[k].sum()
res=[]
for P in np.arange(1600,2200,2):
    for s in np.arange(0,P,10):res.append((score(P,59400+s),P,59400+s))
res.sort(key=lambda r:-r[0][0]);print('free search of period and middle on plates alone, best five:')
for r in res[:5]:print('   gain %.1f, period %d, middle nearest to 2021 eclipse MJD %d (%d of %d nights inside are low)'%(r[0][0],r[1],r[2]-(r[1] if r[2]-59400>r[1]/2 else 0),r[0][2],r[0][1]))
print('modern middle, from start 2021 and end 2016: MJD %.0f'%(A+D/2))
for P in(1881,J['P']):
    m=A+D/2-(0 if P!=1881 else 5);s=score(P,m);k=ins(P,m);print('period %.1f with the modern middle: gain %.1f; inside eclipses low %d of %d nights, outside low %d of %d'%(P,s[0],s[2],s[1],low[~k].sum(),(~k).sum()))
m=A+D/2-5;P=1881
for k in range(-26,-10):
    q=use[abs(use.t-(m+k*P))<D/2+75]
    if len(q):print(' eclipse',iso(m+k*P-D/2),iso(m+k*P+D/2),'|',' '.join('%s%s:%s(%.0f%%)'%('*' if abs(r.t-(m+k*P))<D/2 else '',iso(r.t),'%.2f'%r.m if r.seen else 'MISSING >%.1f'%r.lim,100*r.frac) for r in q.itertuples()))
# random clocks with periods 1870-1892
rng=np.random.default_rng(0);G=[max(score(p,rng_m+0)[0] for p in np.arange(1870,1893,2)) for rng_m in 59400+rng.uniform(0,1880,1500)];b=max(score(p,m)[0] for p in np.arange(1870,1893,2));print('best gain for the modern middle %.1f; random middles: %.2f%% reach it'%(b,100*np.mean(np.array(G)>=b)))
# edges
s1=use[(use.t>25300)&(use.t<25500)];print('1928 edge',[(iso(r.t),round(r.t),r.seen,round(r.frac,2)) for r in s1.itertuples()])
use.round(3).to_csv('nights_plates.csv',index=False)
