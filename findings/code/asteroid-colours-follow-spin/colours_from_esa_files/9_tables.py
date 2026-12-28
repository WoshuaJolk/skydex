"""Writes the small tables of the package from visits.npz (own geometry), the two sets of corrected colours and the ZTF alerts."""
import numpy as np,csv,duckdb
import os; T=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'; O=T+'out/'; Q=T+'data/damit/'
V=dict(np.load(T+'data/visits.npz',allow_pickle=True)); S=dict(np.load(T+'data/simple.npz'))
U=np.array([1,.42,.45]); W=np.array([1/((V[f'e{k+1}']/U[k])**2+f**2) for k,f in enumerate((.010,.016,.019))]); A=sum(V[f'y{k+1}']/U[k]*W[k] for k in range(3))/W.sum(0); eA=W.sum(0)**-.5
A=np.where((~V['bad'].astype(bool))&(abs(V['bce'])<4)&(abs(V['rce'])<4)&(V['bg']==4)&(V['rg']==4)&(V['e1']<.12)&np.isfinite(V['dist']),A,np.nan)
ko={(s,round(e,6)):i for i,(s,e) in enumerate(zip(S['sid'].tolist(),S['epoch'].tolist()))}; ix=np.array([ko.get((s,round(e,6)),-1) for s,e in zip(V['sid'].tolist(),V['epoch'].tolist())]); B=np.where(ix>=0,S['S'][ix],np.nan); eB=np.where(ix>=0,S['eS'][ix],np.nan)
print('visits with both',(np.isfinite(A)&np.isfinite(B)).sum(),'only a',(np.isfinite(A)&~np.isfinite(B)).sum(),'only b',(~np.isfinite(A)&np.isfinite(B)).sum(),'simple rows not matched',len(S['sid'])-len(set(ix[ix>=0])))
mod={}
for r in duckdb.connect().execute(f"select a.number::int,m.id::int,m.period::double,m.lambda::double,m.beta::double,m.jd0::double,string_agg(distinct f.author_short||' '||f.year,'; ') from read_csv('{Q}asteroid_models.csv',all_varchar=true) m join read_csv('{Q}asteroids.csv',all_varchar=true) a on a.id=m.asteroid_id left join read_csv('{Q}asteroid_models_references.csv',all_varchar=true) x on x.asteroid_model_id=m.id left join read_csv('{Q}references.csv',all_varchar=true) f on f.id=x.reference_id where a.number is not null and m.period is not null group by all").fetchall(): mod.setdefault((r[0],r[2],r[3],r[4],r[5]),[]).append((r[1],r[6]))
zt=set(map(int,open(T+'data/ztf_list.txt').read().split())); zq=set(map(int,open(T+'data/ztf_ctl.txt').read().split()))
num=V['num']; un,st=np.unique(num,return_index=True); en=np.r_[st[1:],len(num)]; H=[]; rows=[]; amb=0
for n,a,b in zip(un,st,en):
    k=np.arange(a,b); k=k[np.isfinite(A[k])|np.isfinite(B[k])]
    if len(k)<10: continue
    G=np.median(V['g'][k]); keep=G<16.5 or n in zt|zq
    if not keep: continue
    m=mod.get((int(n),V['p'][a],V['lam'][a],V['bet'][a],V['jd0'][a]),[('','')]); amb+=len(m)>1 or m[0][0]==''; H.append((int(n),V['nm'][a],m[0][0],f"{V['p'][a]:.6g}" if V['p'][a]>=100 else f"{V['p'][a]:.6f}".rstrip('0'),f"{V['lam'][a]:g}",f"{V['bet'][a]:g}",f"{V['jd0'][a]:.5f}".rstrip('0').rstrip('.'),f"{V['phi0'][a]:g}",f'{G:.2f}',m[0][1]))
    gr=V['g'][k]-5*np.log10(V['rh'][k]*V['dist'][k]); ok=np.isfinite(gr); q=np.polyfit(V['ph'][k][ok],gr[ok],1); dg=gr-np.polyval(q,V['ph'][k]); f=lambda v,d:'' if not np.isfinite(v) else f'{v:.{d}f}'
    for j,i in enumerate(k): rows.append((int(n),f"{V['t'][i]-2456800:.4f}",f(V['lon'][i],1),f(V['lat'][i],1),f(V['ph'][i],1),int(V['fov'][i])+1,f(1e3*dg[j],0),f(1e3*A[i],1),f(1e3*eA[i],1) if np.isfinite(A[i]) else '',f(1e3*B[i],1),f(1e3*eB[i],1)))
print('asteroids',len(H),'without one clear DAMIT model',amb,'visits',len(rows))
wr=lambda f,h,R:(lambda w:(w.writerow(h),w.writerows(R)))(csv.writer(open(O+f,'w',newline=''),lineterminator='\n'))
wr('asteroids.csv',['number','name','damit_model','period_h','pole_lon','pole_lat','jd0','phi0','G','damit_reference'],H)
hd=['number','t','lon','lat','phase','telescope','dG','colour_main','err_main','colour_simple','err_simple']; cut=[int(r[0]) for r in H]; n=6; e=[cut[int(len(cut)*i/n)] for i in range(n)]+[10**9]
for i in range(n): R=[r for r in rows if e[i]<=r[0]<e[i+1]]; wr(f'gaia_visits_{i+1}.csv',hd,R); print(i+1,len(R),sum(len(','.join(map(str,r)))+1 for r in R)//1024,'KB')
Z=dict(np.load(T+'data/ztf.npz')); R=[(int(Z['num'][i]),int(Z['set'][i]),f"{Z['t'][i]-2458000:.4f}",f"{Z['lon'][i]:.1f}",f"{Z['lat'][i]:.1f}",f"{Z['ph'][i]:.2f}",'gr'[int(Z['band'][i])-1],f"{Z['y'][i]:.3f}",f"{Z['e'][i]:.3f}") for i in range(len(Z['t']))]
n=2
for i in range(n): R2=[r for r in R if r[1]==1-i]; wr(f"ztf_{('chosen','quiet')[i]}.csv",['number','t','lon','lat','phase','band','mag','err'],[(r[0],*r[2:]) for r in R2]); print(i,len(R2),sum(len(','.join(map(str,r)))+1 for r in R2)//1024,'KB')
