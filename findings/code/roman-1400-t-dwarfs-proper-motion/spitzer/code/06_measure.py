"""Measure the sources that can be judged, once. Run on December 30, 2026 after @lbillings-pixel waived gate G3 (RULES.md, A2).
python3 06_measure.py check      tests the script on the known T2 only
python3 06_measure.py measure    opens the candidates that passed their own gate in tables/gates.csv
python3 06_measure.py measure FILE   the same, written to FILE instead of tables/result.csv. Required with SPITZER_NOISE=region"""
import sys; from sp import *
what=sys.argv[1]; assert what in('check','measure'); out=sys.argv[2] if len(sys.argv)>2 else os.path.join(OUT,'result.csv')
assert LOCAL or len(sys.argv)>2, 'give an output file, so that the original-noise run does not overwrite result.csv'
cat=load_video(); mos={1:Mosaic(1),2:Mosaic(2)}; rows=[]
if what=='measure':
    T=targets(); g=pd.read_csv(os.path.join(OUT,'gates.csv')); T=T[T.name.isin(g.name[g.judged])]
else: T=pd.DataFrame([dict(name=T2['name'],ra=35.434941,dec=-5.502338,ra_deg_video=35.434941,dec_deg_video=-5.502338,j_ab=20.566)])
for o in T.itertuples():
    R=Region(o.ra,o.dec,cat,mos); R.noise(np.random.default_rng(7),within=3/60 if LOCAL else None); q=R.cat
    d=np.hypot((q.RA2000-o.ra_deg_video)*np.cos(np.radians(o.dec)),q.DEC2000-o.dec_deg_video)*3600; me=d.idxmin(); assert d[me]<0.6
    m=R.both(o.ra,o.dec,self_id=q.ID[me]); ty=GT2 if ('22138.82' in o.name or what=='check') else GT; ej=max(0.03,q.J_MAGERR_APER_2[me])
    v=verdict(o.j_ab,ej,m['f1'],m['s1'],m['f2'],m['s2'],ty); w=verdict(o.j_ab,ej,m['a1'],m['t1'],m['a2'],m['t2'],ty)
    rows.append(dict(name=o.name,j_ab=o.j_ab,**m,**v,verdict2=w['verdict'],final='undecided' if {v['verdict'],w['verdict']}=={'pass','fail'} else v['verdict']))
r=pd.DataFrame(rows).round(4); print(r.T.to_string())
if what=='measure': r.to_csv(out,index=False)
