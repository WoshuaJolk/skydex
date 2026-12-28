"""Same test with the pulsation frequency (surface gravity) from Hon et al. 2021 as an extra control."""
import io,contextlib,glob,numpy as np
from scipy.spatial import cKDTree
with contextlib.redirect_stdout(io.StringIO()): exec(open('rich.py').read())
H=np.array([[float(x) for x in l.split('\t')[1:2]+l.split('\t')[-2:]] for f in glob.glob('hon_*.tsv') for l in open(f)])
pos={r['source_id']:(float(r['ra']),float(r['dec'])) for f in('rich.csv','giants1.csv') for r in csv.DictReader(open(f))}
u=lambda a,d:np.array([np.cos(np.radians(d))*np.cos(np.radians(a)),np.cos(np.radians(d))*np.sin(np.radians(a)),np.sin(np.radians(d))]).T
tr=cKDTree(u(H[:,1],H[:,2]))
new=~np.isin(A['id'],R['id'])
Q={k:np.concatenate([np.array(R[k]),np.array(A[k])[new]]) for k in R}
P=np.array([pos[i] for i in Q['id']]);dd,ii=tr.query(u(P[:,0],P[:,1]));k=dd<np.radians(3/3600)
Q=sel(Q,k);Q['nm']=np.log10(H[ii[k],0]);S['nm']=np.array([np.log10(81.8)])
print('controls with a measured pulsation frequency',k.sum(),'with 60-110 uHz',np.sum((Q['nm']>np.log10(60))&(Q['nm']<np.log10(110))))
n1=lambda q:q['nm']-np.log10(81.8)
for name,cols in(('colour,mh,ebv',[c,m,lambda q:q['ebv']-.03]),('colour,mh,ebv,numax',[c,m,lambda q:q['ebv']-.03,n1]),('colour,Teff,mh,ebv,numax',[c,lambda q:q['T']/1000-4.875,m,lambda q:q['ebv']-.03,n1])):
    for lab,kk in(('all',np.ones(len(Q['N']),bool)),('numax>55',Q['nm']>np.log10(55)),('numax>55, mh>-0.1',(Q['nm']>np.log10(55))&(Q['mh']>-.1))):
        d=sel(Q,kk);X=lambda q:np.array([np.ones_like(q['c'])]+[f(q) for f in cols]).T
        p,r,s,_=robust(X(d),d['N']-d['G']);v=(S['N']-S['G']-X(S)@p)[0]
        print(f"{name} | {lab}: n {len(r)} diff {v:+.3f} scatter {s:.3f} controls as bright {np.sum(r<=v)}/{len(r)} = {np.mean(r<=v):.2f}, 16/50/84% {np.percentile(r,[16,50,84]).round(2)}")
k=(np.abs(n1(Q))<.12)&(np.abs(Q['c']-c0)<.05);print('twins in colour and frequency:',k.sum())
for i in np.where(k)[0]:print(Q['id'][i],np.round([Q['c'][i],Q['mh'][i],Q['T'][i],Q['lg'][i],10**Q['nm'][i],Q['M'][i],Q['N'][i]-Q['G'][i]],3))
print('target',S['N'][0]-S['G'][0])
