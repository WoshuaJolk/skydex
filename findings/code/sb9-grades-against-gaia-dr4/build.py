# Makes systems.csv. Inputs, not attached: viz/sb9_main.tsv and viz/sb9_orbits.tsv (VizieR B/sb9), simsb9.csv
# (SIMBAD: SBC9 number against Gaia identifier), tbo.fits (gaiadr4.nss_two_body_orbit), rvs.fits
# (gaiadr4.rvs_two_body_orbit). Writes s17.csv; systems.csv is that file with fewer columns.
import pandas as pd,numpy as np,csv,re
from astropy.io import fits
def read(f):  # VizieR tab-separated download
    L=[l for l in open(f,encoding='utf-8',errors='replace').read().split('\n') if not l.startswith('#') and l.strip()]
    h=L[0].split('\t'); return pd.DataFrame([dict(zip(h,[x.strip() for x in l.split('\t')])) for l in L[3:]])
m=read('viz/sb9_main.tsv'); o=read('viz/sb9_orbits.tsv')
ids={}
for r in csv.DictReader(open('simsb9.csv')):
    _,dr,n=r['gaia'].split()
    if dr=='DR3': ids.setdefault(int(r['sbc'].split()[1]),set()).add(int(n))
allid=np.array(sorted({x for s in ids.values() for x in s}),dtype=np.int64)
cols=['source_id','period','period_error','eccentricity','semi_amplitude_primary']
rows=[]
def take(path,typ=None):
    d=fits.open(path,memmap=True)[1].data
    I=np.flatnonzero(np.isin(d['source_id'],allid))
    sub={c:np.array(d[c][I]) for c in cols}
    sub['type']=np.array(d['solution_type'][I]).astype(str) if typ is None else np.array([typ]*len(I))
    return pd.DataFrame({k:(v.astype(v.dtype.newbyteorder('=')) if v.dtype.kind in 'if' else v) for k,v in sub.items()})
D=pd.concat([take('tbo.fits'),take('rvs.fits','RVS')])
D=D[D.type.str.strip()!='OrbitalPoorlyConstrained']; D=D[D.period>0]
D['type']=D.type.str.strip()
rank={'AstroSpectroSB2':0,'AstroSpectroSB1':1,'RVS':2,'Orbital':3}
D['pr']=D.type.map(rank).fillna(4)
m.columns=[c.strip() for c in m.columns]; o.columns=[c.strip() for c in o.columns]
O=o.copy()
O['Seq']=pd.to_numeric(O.Seq,errors='coerce'); O['P']=pd.to_numeric(O.Per,errors='coerce'); O['gr']=pd.to_numeric(O.Grade,errors='coerce').fillna(-1)
O['year']=pd.to_numeric(O.Ref.astype(str).str.strip().str[:4],errors='coerce').fillna(0)
O=O[O.P>0].sort_values(['Seq','gr','year'],ascending=[True,False,False])
best=O.drop_duplicates('Seq')
names=dict(zip(pd.to_numeric(m.Seq,errors='coerce'),zip(m.Name,m.Comp,m.mag1)))
bysid={k:v for k,v in D.sort_values('pr').groupby('source_id',sort=False)}
def kind(P,Q):
    r=Q/P
    if abs(r-1)<=0.05: return 'agree'
    if abs(r/2-1)<0.03 or abs(r*2-1)<0.03: return 'half/double'
    df=abs(1/P-1/Q)*365.25
    if max(r,1/r)<3 and (abs(df-1)<0.06 or abs(df-2)<0.06): return 'yearly alias'
    if max(r,1/r)>5: return 'other loop'
    return 'other'
R=[]
for s in best.itertuples():
    q=[bysid[i] for i in ids.get(int(s.Seq),()) if i in bysid]
    if not q: continue
    q=pd.concat(q).sort_values('pr')
    ag=q[np.abs(q.period/s.P-1)<=0.05]
    if len(ag): h=ag.iloc[0]; k='agree'
    else:
        sp=q[q.type!='Orbital']; h=(sp if len(sp) else q).iloc[0]; k=kind(s.P,h.period)
    nm=names.get(s.Seq,('','',''))
    R.append(dict(Seq=int(s.Seq),o=s.o,Name=str(nm[0]).strip(),Comp=str(nm[1]).strip(),mag=str(nm[2]).strip(),P=s.P,eP=s.e_Per,ee=s.e,K=s.K1,gr=s.gr,year=int(s.year),Ref=s.Ref,G=h.period,Ge=h.eccentricity,GK=h.semi_amplitude_primary,type=h.type,sid=int(h.source_id),kind=k,types=' '.join(sorted(set(q.type))),allG=list(q.period)))
g=pd.DataFrame(R)
g['grp']=pd.cut(g.gr,[-2,-0.5,2.5,3.5,6],labels=['blank','0-2','3','4-5'])
def share(d):
    n=len(d); k=(d.kind=='agree').sum()
    if n==0: return '-'
    p=(k+0.5)/(n+1); return f'{k}/{n} = {100*k/n:.1f} +/- {100*np.sqrt(p*(1-p)/n):.1f}'
def table(col,d):
    for v,s in d.groupby(col,observed=True): print('  ',col,v,share(s),dict(s.kind.value_counts().drop('agree',errors='ignore')))
print('ids',len(ids),'systems',len(g))
w=g[g.P.between(20,2000)]
print('--- 20-2000 d',share(w)); table('grp',w); table('type',w)
print('--- all',share(g)); table('grp',g)
g['pb']=pd.cut(g.P,[0,1,10,20,100,1000,2000,4000,1e9]); table('pb',g)
g['yb']=pd.cut(g.year,[-1,1960,1980,1990,2000,2010,2030]); w=g[g.P.between(20,2000)]; print('years 20-2000'); table('yb',w)
rng=np.random.default_rng(1)
for name,d in (('20-2000',g[g.P.between(20,2000)]),('all',g)):
    L=[np.array(x) for x in d.allG]; a=[]
    for i in range(500):
        P=rng.permutation(d.P.values); a.append(np.mean([np.any(np.abs(x/p-1)<=0.05) for x,p in zip(L,P)]))
    print('shuffled control',name,round(100*np.mean(a),2),'max',round(100*np.max(a),2))
g.assign(allG=g.allG.map(lambda x:';'.join(f'{v:.6g}' for v in x))).to_csv('s17.csv',index=False)
c=g[(g.gr>=3)&(g.kind!='agree')]
print('grade>=3 clashes',len(c),dict(c.kind.value_counts()))
pd.set_option('display.width',250)
print(c[c.type!='Orbital'].sort_values(['kind','P'])[['Name','mag','gr','P','G','ee','Ge','K','GK','kind','type','Ref']].round(3).to_string(index=False))
