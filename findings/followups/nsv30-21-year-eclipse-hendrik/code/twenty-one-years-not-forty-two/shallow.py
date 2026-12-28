"""How often is NSV 30 missing outside eclipses, by share of comparison stars seen? And the plates of 1912 to 1914"""
import pandas as pd
d=pd.read_csv('plates_used.csv');E=[(1890.85,1893.24),(1912.13,1914.52),(1933.41,1935.8),(1954.69,1957.08),(1975.97,1978.36),(1997.25,1999.64)]
i=pd.Series(False,index=d.index)
for a,b in E:i|=d.yr.between(a-.2,b+.2)
for lo,hi in((.2,.35),(.35,.5),(.5,.65),(.65,.8),(.8,1.01)):
    o=d[~i&(d.frac>=lo)&(d.frac<hi)];q=d[i&(d.frac>=lo)&(d.frac<hi)];a=o[o.series.isin(['ac'])];print('share %.2f-%.2f: outside missing %d of %d (series ac: %d of %d) | inside missing or faint %d of %d'%(lo,hi,(~o.seen).sum(),len(o),(~a.seen).sum(),len(a),q.low.sum(),len(q)))
print(d[d.yr.between(1912,1915)&(d.frac>.2)][['yr','series','plate_number','limiting_mag_local','magcal_magdep','frac','seen']].to_string())
