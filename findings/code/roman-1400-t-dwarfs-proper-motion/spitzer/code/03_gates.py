"""Judge the controls against the gates of RULES.md"""
import json; from sp import *
c=pd.read_csv(os.path.join(OUT,'controls.csv.gz')); I=json.load(open(os.path.join(OUT,'regions.json')))
f=lambda x:x.value_counts(normalize=True).reindex(['pass','fail','undecided']).fillna(0).round(4)
print(pd.DataFrame({k:f(g.verdict) for k,g in c.groupby('kind')}).T.assign(n=c.groupby('kind').size()).to_string())
gal=c[c.kind=='galaxy']; st=c[c.kind=='star']; g1=max((gal.verdict=='pass').mean(),(st.verdict=='pass').mean())<=0.02
rows=[]
for i in I:
    n=i['name']; z=c[c.region==n]; bl='_blend' if (z.kind=='T5_blend').any() else ''; p=z[z.kind=='T5'+bl]; r=dict(name=n,j_ab=i['j_ab'],set=bl or 'open',n=len(p))
    for v in('pass','fail','undecided'): r[v]=(p.verdict==v).mean()
    r['open_pass']=(z[z.kind=='T5'].verdict=='pass').mean(); r['avg_pass']=(z[z.kind=='T5_average'+bl].verdict=='pass').mean(); r['sn1']=p.sn1.median(); r['sn2']=p.sn2.median()
    r['T4T8_fail']=(z[z.kind=='T4-T8'+bl].verdict=='fail').mean(); r['gal_fail']=(z[z.kind=='galaxy'].verdict=='fail').mean(); r['judged']=r['pass']>=0.5 and r['fail']<=0.05; r['neighbors']=str(i['neighbors']); rows.append(r)
g=pd.DataFrame(rows); print(g.round(3).to_string()); w=sum(len(c[(c.region==r['name'])&(c.kind=='T5'+('' if r['set']=='open' else r['set']))])*r['fail'] for r in rows)/sum(r['n'] for r in rows)
seven=g[~g.name.str.startswith('VIDEO')]; print('G1',g1,(gal.verdict=='pass').mean(),(st.verdict=='pass').mean(),'| G2',w<=0.05,round(w,4),'| G3',int(seven.judged.sum()),'of 7',seven.judged.sum()>=5)
print(c[c.kind=='known_T2'].T.to_string()); g.round(4).to_csv(os.path.join(OUT,'gates.csv'),index=False)
