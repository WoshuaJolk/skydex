"""Supplement, chosen after the controls: what would the test say about ordinary red stars? Colors of M5, M8, L3 are rough typical values"""
from sp import *
c=pd.read_csv(os.path.join(OUT,'controls.csv.gz'))
s=c[c.kind=='star']; m=s[s.jk<0.15]; print('stars with M-dwarf J-K:',len(m),m.verdict.value_counts().to_dict(),m[['c36_45','m36_minus_j']].median().round(2).to_dict(),' redder, mostly compact galaxies/quasars:',len(s)-len(m))
# red stars at each source's J: typical colors plus the planted dwarfs' real residuals (supplement, chosen after the controls)
rows=[]
for r,g in c[c.kind=='T5_average'].groupby('region'):
    b=c[(c.region==r)&(c.kind=='T5_average_blend')]; g=b if len(b) else g; jab=g.j_ab.iloc[0]
    for n,(a,k) in dict(M5=(1.15,0.0),M8=(1.45,0.0),L3=(2.1,0.0)).items():
        jv=jab-JAV; f1=F0[1]*10**(-.4*(jv-a)); f2=F0[2]*10**(-.4*(jv-a-k)); q=[verdict(jab,.03,f1+x.f1-x.true1,x.s1,f2+x.f2-x.true2,x.s2,GT2 if '22138.8' in r else GT)['verdict'] for x in g.itertuples()]
        rows.append((r,n,np.mean([v=='fail' for v in q]),np.mean([v=='pass' for v in q])))
d=pd.DataFrame(rows,columns=['source','star','fail','pass']); print(d.pivot(index='source',columns='star',values=['fail','pass']).round(2))
d.round(3).to_csv(os.path.join(OUT,'red_stars.csv'),index=False)
