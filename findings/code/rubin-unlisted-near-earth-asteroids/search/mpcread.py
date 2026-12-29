import pickle,pandas as pd,numpy as np
f=pd.read_pickle('fast2.pkl'); R=pickle.load(open('mpc.pkl','rb')); M=[];nl=[]
for i,r in f.iterrows():
    o=R.get(i); nl.append(-1 if o is None else len(o))
    if o is None: M.append('NOT CHECKED'); continue
    m=[a for a in o if np.hypot(a[3]-r.vx*150,a[4]-r.vy*150)<.12*r.rate*150+3]; m.sort(key=lambda a:np.hypot(a[1],a[2])); M.append('; '.join(f"{a[0]} ({np.hypot(a[1],a[2]):.1f}')" for a in m[:2]))
f['mpc']=M; f['nlist']=nl; f.to_pickle('fast3.pkl')
print('checked',(f.mpc!='NOT CHECKED').sum(),'matched',((f.mpc!='')&(f.mpc!='NOT CHECKED')).sum(),'unmatched',(f.mpc=='').sum(),'| listed nearby median',np.median(nl))
print(f[(f.mpc!='')][['night','n','ra','dec','rate','pa','mag','known','mpc']].round(2).to_string())
g=f.groupby('grp').agg(nn=('night','nunique'),n=('n','sum'),unk=('mpc',lambda m:(m=='').all())); print(g.groupby(['unk','nn']).size())
