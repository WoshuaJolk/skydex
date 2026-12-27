"""Seven pairs: on-axis and turned-axis motion of the line against the rest of the spectrum. Axis = PA of B (fainter) from A in Marquart's table."""
import sys; sys.path.insert(0,'scripts')
from common import *; from model import *
import pandas as pd,json
T7={r[0]:r[1:] for r in duckdb.connect().execute("select source_id,rho,pa,f,e_pa,mirror_dchi2_win*n_win from 'raw/pairs9.parquet' where source_id in (%s)"%','.join(map(str,IDS[:7]))).fetchall()}
CT=pd.read_csv('ctrl_dip.csv'); CC=pd.read_csv('raw/controls.csv'); rng=np.random.default_rng(7); out={}
def fit(D,th,pa,idx=None):
    k=np.isfinite(D[:,0]); 
    if idx is not None: D,th=D[idx],th[idx]; k=np.isfinite(D[:,0])
    c=np.cos(pa-th[k]); q=np.sin(pa-th[k]); p,C,w,s2=robfit(np.stack([np.ones(k.sum()),c,q],1),D[k,0],D[k,1]); return p[1],C[1,1]**.5,p[2],C[2,2]**.5,k.sum()
for s in IDS[:7]:
    rho,pa,f,epa,mir=T7[s]; P_=np.radians(pa); o=clean(load(s)); th=np.radians(o['th']); R=template(o,mask=(12.8,18.9)); D=dipole(o,R); on,eo,tu,et,n=fit(D,th,P_)
    B_=np.array([fit(D,th,P_,rng.integers(0,len(th),len(th)))[::2][:2] for _ in range(400)]); bo,bt=B_.std(0)
    sh=[]
    for _ in range(2000):
        t=th.copy()
        for v in (1,2): j=np.where(o['fov']==v)[0]; t[j]=t[rng.permutation(j)]
        k=np.isfinite(D[:,0])&(np.abs(D[:,0]-np.nanmedian(D[:,0]))<1); A=np.stack([np.ones(k.sum()),np.cos(P_-t[k]),np.sin(P_-t[k])],1); sh.append(np.linalg.lstsq(A,D[k,0],rcond=None)[0][1:])
    sh=np.array(sh); fake=[]
    for x0 in (20.,22.,24.,26.,28.,30.,32.,34.,36.):
        q=fit(dipole(o,R,x0=x0),th,P_); fake.append(q[0]); 
    var=[]
    for m in ((-9,19),(12.8,70)): R2=template(o,mask=m,deg=1); q=fit(dipole(o,R2),th,P_); var+= [q[0],q[2]]
    # free direction
    k=np.isfinite(D[:,0]); p,C,w,s2=robfit(np.stack([np.ones(k.sum()),np.sin(th[k]),np.cos(th[k])],1),D[k,0],D[k,1]); dirn=np.degrees(np.arctan2(p[1],p[2]))%360; ed=np.degrees(bt/np.hypot(p[1],p[2]))
    # mean line strength against single control stars of the same field, nearest in colour
    fld=f'raw/ctrl_{s}.parquet'; x=np.arange(10.5,24,.25); T=spl(R['c'],x); T0=spl(R['c'],np.array([15.85]))[0]; h=[]
    q=CC[CC.file==s]; col=float(duckdb.connect().execute(f"select bp_rp from 'raw/pairs9.parquet' where source_id={s}").fetchone()[0]); q=q.assign(dc=(q.bp_rp-col).abs()).sort_values('dc').head(12)
    for r in q.itertuples():
        try: oc=clean(loadc(r.source_id,fld)); Rc=template(oc,it=4); Tc=spl(Rc['c'],x); u=(x-17)/6; A=np.stack([Tc*u**j for j in range(4)]+[Lg(x)],1); z=np.linalg.lstsq(A,T,rcond=None)[0]; h.append(z[-1]/T0)
        except Exception as ex: pass
    h=np.array(h); hm,he=np.median(h),1.48*np.median(np.abs(h-np.median(h)))
    c=CT[CT.file==s]; cp=np.r_[c['E15.85'],c['N15.85']]; cp=cp[np.isfinite(cp)]; ca=1.48*np.median(np.abs(cp)); allc=np.r_[CT['E15.85'],CT['N15.85']]; allc=allc[np.isfinite(allc)]
    exp=(rho/(1+f)/58.9,-rho*f/(1+f)/58.9)
    out[str(s)]=dict(rho=rho,pa=pa,f=f,mirror=mir,n=int(n),on=on,on_err=float(bo),turned=tu,turned_err=float(bt),perm_max=float(np.abs(sh[:,0]).max()),perm_sd=float(sh[:,0].std()),fake=fake,variants=var,dir=dirn,dir_err=float(ed),h=hm,h_err=float(he),expB=exp[0]*hm,expA=exp[1]*hm,ctrl_sd=float(ca))
    print(s,'rho %.0f pa %.1f f %.2f mirror %.0f n %d | ON %+.4f+-%.4f (%.1f sig, boot) TURNED %+.4f+-%.4f (%.1f) | perm sd %.4f max %.4f of 2000 | control sd %.4f all %.4f p99 %.4f'%(rho,pa,f,mir,n,on,bo,on/bo,tu,bt,tu/bt,sh[:,0].std(),np.abs(sh[:,0]).max(),ca,1.48*np.median(np.abs(allc)),np.percentile(np.abs(allc),99)))
    print('    fake lines on-axis',np.round(fake,4),'| d from >19 only: %+.4f turned %+.4f; d from <12.8 only: %+.4f turned %+.4f'%tuple(var))
    print('    free direction %.1f+-%.1f, minus axis %.1f | mean line excess h %+.3f+-%.3f (n %d) -> displacement %.0f mas; expected if in B %+.0f, if in A %+.0f mas'%(dirn,ed,(dirn-pa+90)%360-90,hm,he,len(h),on/hm*58.9,exp[0]*58.9,exp[1]*58.9),flush=True)
json.dump(out,open('final.json','w'),indent=1)
