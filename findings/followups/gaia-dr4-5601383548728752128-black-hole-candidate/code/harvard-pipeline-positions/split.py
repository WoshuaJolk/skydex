"""Shrinks res.csv (made by pos.py) to small tables."""
import pandas as pd
R=pd.read_csv('res.csv');R=R[(R.sx<1.6)&(R.sy<1.6)];s=R.groupby('src')[['G','col','blend']].first();g=R.groupby('src')[['gx','gy']].median().round(1);s=s.join(g).round(3).reset_index();s['star']=range(len(s));s.to_csv('stars.csv',index=False)
R=R.merge(s[['src','star']],on='src')[['series','plate','yr','star','dx','sx','dy','sy']].round(3)
for n,k in(('a',['a']),('b',['b','bi']),('mf',['mf']),('small',['rb','am','ax','dsb','ac','dsy'])):R[R.series.isin(k)].to_csv(f'offsets_{n}.csv',index=False)
