# spec.py: adds real-spectrum flags -> work2.parquet
import os,re,json,numpy as np,pandas as pd
R='DATA/'; H=os.path.dirname(os.path.abspath(__file__))+'/'; d=pd.read_parquet(H+'deep/work.parquet')
K=[]
for f in ('kilic_hot_2602.07246_table1.txt','kilic_cool_2606.25377_table1.txt'):
    for l in open(R+'data/desi_wd/'+f):
        m=re.match(r'^(WDJ\S+)\s+(\d{12,})\s+(.*)$',l)
        if not m: continue
        r=m[3].split(); num=[]
        while r and re.match(r'^-?[\d.]+$',r[-1]) and len(num)<9: num.insert(0,float(r.pop()))
        ty=r[0]
        while len(r)>1 and re.match(r'^[A-Za-z:+?]+$',r[1]) and r[1] not in ('H','He'): ty+=r.pop(1)
        if len(num)==9: K.append((int(m[2]),ty,' '.join(r[1:]),*num))
K=pd.DataFrame(K,columns='source_id desi_type desi_comp kTp keTp kgp kegp kMp keMp kTs kgs kMs'.split()).drop_duplicates('source_id'); print('DESI tables',len(K)); print(K.desi_type.value_counts().head(12).to_dict())
J=json.load(open(R+'montreal_white_dwarf_database.json')); J=J if isinstance(J,list) else J.get('data',J)
M=pd.DataFrame([(int(x['gaiaedr3']),int(x.get('nbOpt') or 0),x.get('teff'),x.get('mass'),x.get('MG')) for x in J if str(x.get('gaiaedr3') or '').isdigit()],columns=['source_id','nbOpt','mwT','mwM','x']).drop_duplicates('source_id')
d=d.merge(K,on='source_id',how='left').merge(M[['source_id','nbOpt','mwT','mwM']],on='source_id',how='left')
dt=d.desi_type.fillna(''); d['optDA']=(dt.str.fullmatch(r'DAZ?')|((d.nbOpt>0)&d.spDA&dt.eq('')))&~d.mag
d['magDESI']=dt.str.contains('H')&dt.str.startswith('DA')
d['anyspec']=dt.ne('')|(d.nbOpt>0)
d.to_parquet(H+'deep/work2.parquet'); q=d.clean&d.teff_H.between(10000,13200); print('strip range: clean',q.sum(),'DA sample',(q&d.DA).sum(),'with real DA spectrum',(q&d.optDA).sum(),'DESI',(q&dt.ne('')).sum())
# how good is the DA sample? stars with a real spectrum
x=d[q&d.DA&dt.ne('')]; print('DA sample stars with DESI type, by mass: share truly DA'); print(x.groupby(pd.cut(x.mass_H,[.45,.55,.65,.7,.8,.95,1.3]),observed=False).desi_type.apply(lambda s:f'{s.str.match("^DAZ?$").mean():.3f} of {len(s)}: '+str(s[~s.str.match("^DAZ?$")].value_counts().to_dict())).to_string())
