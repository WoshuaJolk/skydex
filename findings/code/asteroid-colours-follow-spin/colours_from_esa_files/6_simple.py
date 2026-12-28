"""The simple correction. From data/j (band sums) only: local instrument correction by regression on neighbours in time through the same telescope+row
(other bodies), one colour S, F statistic with 2 dof, 2000 wrong clocks. Modes: true, swap (another body's spin), G (brightness residual added to the base)."""
import duckdb,numpy as np,sys,time,json
import os; T=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'; 
rng=np.random.default_rng(2026); c=duckdb.connect(); c.execute("set threads=2; set memory_limit='1500MB'")
A=c.execute(f"""select j.sid,j.epoch,j.fov::int fov,j."row"::int cr,j.g,j.c1,j.c2,j.c3,j.e1,j.e2,j.e3,j.bce,j.rce,j.al,j.ac,j.brate,j.ra,j."dec" de,j.x,j.y,j.z,j.dist,j.rh,coalesce(s.num,-1) num
 from '{T}data/j/j_*.parquet' j left join (select sid,num from '{T}data/spins.parquet' where grp in ('A','B')) s using(sid)
 where j.g<18 and abs(j.bce)<4 and abs(j.rce)<4 and j.bg=4 and j.rg=4 and j.e1<.12 and j.dist is not null and abs(j.al)<10 and abs(j.ac)<10 qualify count(*) over (partition by j.sid)>=6 order by j.sid,j.epoch""").fetchnumpy()
A={k:np.asarray(np.ma.filled(v,np.nan) if np.ma.isMaskedArray(v) else v) for k,v in A.items()}; n=len(A['sid']); print('rows',n,flush=True)
us,st,si,cn=np.unique(A['sid'],return_index=True,return_inverse=True,return_counts=True); U=[1,.42,.45]
F=[1.4,1,1]; y=[A['c1']/U[0],A['c2']/U[1],A['c3']/U[2]]; e=[A['e1']/U[0],A['e2']/U[1],A['e3']/U[2]]; fl=[.010,.018,.020]
en=np.r_[st[1:],n]; bod=lambda v:np.array([np.median(v[a:b]) for a,b in zip(st,en)])
med=np.array([bod(v) for v in y]); R=np.array(y)-med[:,si]; col=med[0][si]-np.median(med[0]); key=A['fov']*8+A['cr']; W=np.array([1/(ee**2+f**2) for ee,f in zip(e,fl)]); gmed=bod(A['g'])[si]
inst=np.full((3,n),np.nan); t0=time.time(); tr=(A['g']<17.3)&(abs(R[0])<.15)&(abs(R[1])<.25)&(abs(R[2])<.25)
# two passes: second pass uses body constants re-estimated after correction
for ps in range(2):
    want=np.where((A['num']>=0)|(ps==0))[0] if ps==0 else np.where(A['num']>=0)[0]
    Q=R if ps==0 else R2
    for k in np.unique(key):
        tidx=np.where((key==k)&tr)[0]; tidx=tidx[np.argsort(A['epoch'][tidx])]; te=A['epoch'][tidx]; X=np.c_[np.ones(len(tidx)),A['al'][tidx],A['bce'][tidx],A['rce'][tidx],col[tidx],A['bce'][tidx]**2,A['rce'][tidx]**2,A['g'][tidx]-15.5]
        # blockwise local regression: windows of ~250 neighbours
        w_=want[key[want]==k]; w_=w_[np.argsort(A['epoch'][w_])]; pos=np.searchsorted(te,A['epoch'][w_])
        # accumulate normal matrices in blocks of 25 rows
        for a in range(0,len(w_),20):
            blk=w_[a:a+20]; p=int(np.median(pos[a:a+20])); lo,hi=max(0,p-150),min(len(te),p+150); I=tidx[lo:hi]; XI=X[lo:hi]; sid=A['sid'][I]
            for i in blk:
                m=sid!=A['sid'][i]; xi=np.array([1,A['al'][i],A['bce'][i],A['rce'][i],col[i],A['bce'][i]**2,A['rce'][i]**2,A['g'][i]-15.5])
                for b in range(3):
                    if b==0: pass
                    ww=W[b][I]*m; q=Q[b][I]
                    if i==blk[0]or True:
                        N=(XI*ww[:,None]).T@XI+np.diag([1e-3,3e2,3e4,3e4,3e4,3e5,3e5,3e4])*1.0; inst[b,i]=xi@np.linalg.solve(N,XI.T@(ww*q))
    if ps==0:
        R2=R-np.nan_to_num(inst); md=np.array([bod(v) for v in R2]); R2=R2-md[:,si]+0; R2=R2+np.nan_to_num(inst)  # uncorrected residual with better body constants
        print('pass 1',round(time.time()-t0),'s',flush=True)
Y=(R2-inst); mad=lambda v:1.4826*np.nanmedian(abs(v-np.nanmedian(v)))
for a,b in ((10,13.5),(13.5,15),(15,16),(16,17),(17,18)): m=(A['num']>=0)&(gmed>=a)&(gmed<b); print('G',a,b,m.sum(),'raw',[round(1e3*mad(R[k][m]),1) for k in range(3)],'after',[round(1e3*mad(Y[k][m]),1) for k in range(3)],flush=True)
S=(Y*W).sum(0)/W.sum(0); eS=1/np.sqrt(W.sum(0)); m=A['num']>=0; print('time',round(time.time()-t0))
np.savez(T+'data/simple.npz',**{k:A[k][m] for k in ('sid','num','epoch','fov','cr','g','ra','de','x','y','z','dist','rh','al')},S=S[m],eS=eS[m],Y=Y[:,m],R=R[:,m],W=W[:,m])
