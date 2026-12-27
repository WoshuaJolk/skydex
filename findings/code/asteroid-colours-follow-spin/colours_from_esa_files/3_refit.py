"""Colour numbers free of wavelength zero-point and blur. For every body with >=8 spectra (G<18, |centring error|<4.5 px): F = N (M + d M' + k M'' + s L M [+ q (L^2-c) M in RP]), weighted least squares.
-> data/refit.parquet: sid,tid,c1 (-2.5 log N_BP/N_RP), c2, c3 (slope BP, RP, magnitudes between 400 and 660 / 650 and 1000 nm, + = redder), c4 (RP curvature), errors, shifts, chi2"""
import duckdb,numpy as np,os,time,pyarrow as pa,pyarrow.parquet as pq
T=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'; c=duckdb.connect(); c.execute("set threads=1; set memory_limit='500MB'; set temp_directory='"+T+"data/tmp'")
d=np.genfromtxt(T+'data/dispersion_dr4.csv',delimiter=',',skip_header=2,filling_values=np.nan); wl,bp,rp=d.T
GB=np.arange(9,45.); GR=np.arange(8,50.); lam=lambda G,p: np.interp(G,*[v[np.argsort(p[np.isfinite(p)])] for v in (p[np.isfinite(p)],wl[np.isfinite(p)])])
LB=lam(GB,bp); LR=lam(GR,rp); XB=(np.clip(LB,380,690)-530)/260.; XR=(np.clip(LR,630,1030)-800)/350.   # slope unit: change of ln F over 260 nm (BP), 350 nm (RP)
print('BP wl',LB[[0,5,10,20,30,-1]].round(),'RP wl',LR[[0,5,20,40,-1]].round())
def fit(F,X,quad,ps,pb):
    """F (n,p) with nan; returns N,s,shift,blur,(q),errors,chi2/dof"""
    n,p=F.shape; ok=np.isfinite(F); G=np.where(ok,F,0); core=ok[:, :].mean(1)>0.85; tot=np.where(core,G.sum(1),np.nan); full=ok.all(0) if ok.all(0).sum()>p*0.8 else ok.mean(0)>0.5
    nr=np.nansum(np.where(full,G,0),1); nr=np.where(nr>0,nr,np.nan); M=np.nanmedian(np.where(ok&core[:,None],F/nr[:,None],np.nan),0); M=np.where(np.isfinite(M),M,0); 
    for it in range(2):
        D1=np.gradient(M); D2=np.gradient(D1); B=[M,D1,D2,X*M]+([(X*X-np.sum(M*X*X)/M.sum())*M] if quad else []); B=np.array(B)            # (m,p)
        sc=np.where(np.isfinite(nr),nr,1.)[:,None]; var=0.218*np.maximum(G,0)+12+(0.004*sc*M)**2; W=ok/var; A=np.einsum('ip,np,jp->nij',B,W,B); b=np.einsum('ip,np->ni',B,W*G); m=len(B)
        A+=np.eye(m)[None]*1e-12*np.trace(A,axis1=1,axis2=2)[:,None,None]; A[:,1,1]+=1/(ps*sc[:,0])**2; A[:,2,2]+=1/(pb*sc[:,0])**2; C=np.linalg.inv(A); q=np.einsum('nij,nj->ni',C,b); R=G-q@B; ch=(W*R*R).sum(1)/np.maximum(ok.sum(1)-m,1)
        if it==0:   # better mean: remove each spectrum's own shift/blur/slope
            corr=np.where(ok,G-(q[:,1:]@B[1:]),np.nan)/q[:,:1]; good=core&(ch<np.nanmedian(ch[core])*5)&(q[:,0]>0); M=np.nanmedian(corr[good],0) if good.sum()>4 else M; M=np.where(np.isfinite(M),M,0)
    N=q[:,0]; se=np.sqrt(np.abs(np.einsum('nii->ni',C))); return N,q[:,1:]/N[:,None],se/np.abs(N[:,None]),ch,core
keep=c.execute(f"select sid,count(*) n from '{T}data/j/j_*.parquet' where g<18 and abs(bce)<4.5 and abs(rce)<4.5 group by 1 having count(*)>=8").fetchnumpy(); ks=set(keep['sid'].tolist()); print('bodies',len(ks)); t0=time.time(); W=None; tot=0
for b in range(20):
    D=c.execute(f"select g.sid,g.tid,g.bp,g.rp from read_parquet('{T}data/grid/g_{b:02d}_*.parquet') g semi join (select sid,tid from '{T}data/j/j_{b:02d}.parquet' where g<18 and abs(bce)<4.5 and abs(rce)<4.5) j on j.tid=g.tid and j.sid=g.sid order by g.sid").to_arrow_table()
    sid=D['sid'].to_numpy(); tid=D['tid'].to_numpy(); fl=lambda k,p: D[k].combine_chunks().flatten().to_numpy(zero_copy_only=False).reshape(-1,p).astype(float); FB=fl('bp',len(GB)); FR=fl('rp',len(GR)); u,i=np.unique(sid,return_index=True); i=list(i)+[len(sid)]; O={k:np.full(len(sid),np.nan,np.float32) for k in ('c1','c2','c3','c4','e1','e2','e3','e4','db','dr','kb','kr','chb','chr')}
    for s,a,z in zip(u,i[:-1],i[1:]):
        if s not in ks: continue
        NB,qb,eb,cb,k1=fit(FB[a:z],XB,False,0.12,0.2); NR,qr,er,cr,k2=fit(FR[a:z],XR,True,0.15,0.4); ok=k1&k2&(NB>0)&(NR>0); f=1.0857
        O['c1'][a:z]=np.where(ok,-2.5*np.log10(np.where(ok,NB,1)/np.where(ok,NR,1)),np.nan); O['c2'][a:z]=np.where(ok,f*qb[:,2],np.nan); O['c3'][a:z]=np.where(ok,f*qr[:,2],np.nan); O['c4'][a:z]=np.where(ok,f*qr[:,3],np.nan)
        O['e1'][a:z]=f*np.hypot(eb[:,0],er[:,0]); O['e2'][a:z]=f*eb[:,3]; O['e3'][a:z]=f*er[:,3]; O['e4'][a:z]=f*er[:,4]; O['db'][a:z]=qb[:,0]; O['dr'][a:z]=qr[:,0]; O['kb'][a:z]=qb[:,1]; O['kr'][a:z]=qr[:,1]; O['chb'][a:z]=cb; O['chr'][a:z]=cr
    t=pa.table(dict(sid=sid,tid=tid,**O)); W=W or pq.ParquetWriter(T+'data/refit.parquet.tmp',t.schema,compression='zstd'); W.write_table(t); tot+=len(sid); print(b,len(sid),round(time.time()-t0),'s','med err mmag',[round(1e3*float(np.nanmedian(O[k])),1) for k in ('e1','e2','e3','e4')],'shift sd',round(float(np.nanstd(np.clip(O['dr'],-1,1))),3),'chi2',round(float(np.nanmedian(O['chb'])),2),round(float(np.nanmedian(O['chr'])),2),flush=True)
W.close(); os.rename(T+'data/refit.parquet.tmp',T+'data/refit.parquet'); print('written',tot)
