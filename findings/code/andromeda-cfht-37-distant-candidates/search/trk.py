"""Intra-night movers -> tracklets -> two-night orbit links.  Rules are constants below (frozen before the full run)."""
import sys,os; sys.path.insert(0,'src'); import numpy as np,pandas as pd; from scipy.spatial import cKDTree; from numba import njit
from orbits import *; import orbits; orbits.SITES['cfht']=(-155.468876,19.825252,4204.); CAT='data/cfht/cat/'; AS=206264.806
VETO=.45; RMAX_AS_H=7.; NSIG=5.; CHI=4.; RMIN,RMAX=25.,200.; SNR=4.2; DTMAX=60.; LCHI=3.; PSNR=7.
def uv(ra,de): ra,de=np.radians(ra),np.radians(de); return np.c_[np.cos(de)*np.cos(ra),np.cos(de)*np.sin(ra),np.sin(de)]
def load(E,real=None):
    L=[]
    for j,(i,t,b,n) in enumerate(zip(E.observationID,E.tm,E.band,E.night)):
        f=f'{CAT}{i}.parquet'
        if not os.path.exists(f): continue
        d=pd.read_parquet(f); q=pd.read_csv(f'{CAT}{i}.q').set_index('ccd'); d=d[(d.snr>SNR)&~d.bad&(d.conc<.95)]; d['arms']=d.ccd.map(q.arms).astype(np.float32); d=d[d.arms<.12]; d['fwhm']=d.ccd.map(q.fwhm).astype(np.float32)
        d['tm']=t; d['band']=b; d['night']=n; d['obs']=i; L.append(d[['ra','dec','mag','snr','fwhm','arms','fl','el','conc','syn','tm','band','night','obs','ccd','x','y']])
    D=pd.concat(L,ignore_index=True); D['sig']=np.hypot(.012+.6*D.arms,.62*D.fwhm/D.snr); return D
def reflex(ra,de,t,sign=1):
    """observer velocity and position -> apparent rate at bary distance r for zero inertial motion ("/h, east & north)"""
    O=observer_bary(np.array([t-.02,t,t+.02]),'cfht')*sign; vo=(O[2]-O[0])/.04; u=uv(ra,de); e=np.c_[-np.sin(np.radians(ra)),np.cos(np.radians(ra)),np.zeros(len(u))]; n=np.cross(u,e); return u,e,n,O[1],vo
def allowed(ra,de,ve,vn,sg,t,sign):
    """is the rate explainable by a bound orbit at some r in [RMIN,RMAX]?  returns flag and best r for |v|<=v_esc"""
    u,e,n,o,vo=reflex(ra,de,t,sign); ok=np.zeros(len(u),bool); lo=np.full(len(u),np.nan); hi=lo.copy()
    for r in 1/np.linspace(1/RMAX,1/RMIN,36):
        b=u@o; D=-b+np.sqrt(b*b-(o@o)+r*r); ae=ve/AS*24*D+e@vo; an=vn/AS*24*D+n@vo; vt=np.hypot(ae,an); k=vt<np.sqrt(2*GMB/r)+3*sg*24/AS*D; lo=np.where(k&np.isnan(lo),r,lo); hi=np.where(k,r,hi); ok|=k
    return ok,lo,hi
def tracklets(D,sign=1):
    """D = all detections of one sky patch. returns tracklet table + member index lists"""
    D=D.reset_index(drop=True); U=uv(D.ra.values,D.dec.values); out=[]; mem=[]; nights=D.night.values
    for nt in np.unique(nights):
        I=np.where(nights==nt)[0]; Oth=np.where(nights!=nt)[0]; obs=D.obs.values[I]; ut=D.iloc[I].groupby('obs').tm.first().sort_values()
        if len(ut)<2: continue
        if len(Oth): d,_=cKDTree(U[Oth]).query(U[I],distance_upper_bound=VETO/AS); keep=~np.isfinite(d)
        else: keep=np.ones(len(I),bool)
        J=I[keep]; J=J[(D.fl.values[J]&~3)==0]; ob=D.obs.values[J]; T={o:J[ob==o] for o in ut.index}; K={o:cKDTree(U[T[o]]) for o in ut.index if len(T[o])}
        ol=[o for o in ut.index if o in K]; tt=ut.to_dict(); seen=set()
        for a in range(len(ol)):
            for b in range(a+1,len(ol)):
                dt=(tt[ol[b]]-tt[ol[a]])*24
                if dt<.1: continue
                nb=K[ol[a]].query_ball_tree(K[ol[b]],RMAX_AS_H*min(dt,2.8)/AS)
                pa=[(p,q) for p,l in enumerate(nb) for q in l]
                if not pa: continue
                pa=np.array(pa); A=T[ol[a]][pa[:,0]]; B=T[ol[b]][pa[:,1]]; dU=U[B]-U[A]; dist=np.linalg.norm(dU,axis=1)*AS; sg=np.hypot(D.sig.values[A],D.sig.values[B]); k=(dist>3*sg)&(dist/dt>.6)&(abs(D.mag.values[A]-D.mag.values[B])<1.2+(D.band.values[A]!=D.band.values[B])*1.5); A,B,dU=A[k],B[k],dU[k]
                others=[o for o in ol if o not in (ol[a],ol[b])]; M=[[x,y] for x,y in zip(A,B)]
                for o in others:
                    fr=(tt[o]-tt[ol[a]])*24/dt; P=U[A]+dU*fr; sg=np.hypot(D.sig.values[A]*(1-fr),D.sig.values[B]*fr); d,j=K[o].query(P,distance_upper_bound=.9/AS); g=np.isfinite(d); jj=np.where(g,T[o][np.minimum(j,len(T[o])-1)],0); s2=np.hypot(sg,D.sig.values[jj]); g&=(d*AS<np.maximum(3.5*s2,.05))
                    for z in np.where(g)[0]: M[z].append(jj[z])
                for m in M:
                    if len(m)>=3 or (min(D.snr.values[m[0]],D.snr.values[m[1]])>=PSNR and abs(D.mag.values[m[0]]-D.mag.values[m[1]])<.35): seen.add(tuple(sorted(m)))
        # keep maximal sets
        S=sorted(seen,key=lambda s:-len(s)); used={}
        for s in S:
            if any(len(set(s)&set(z))>=2 for x in s for z in used.get(x,())): 
                continue
            if len(s)==2 and any(x in used for x in s): continue
            idx=np.array(s); t=D.tm.values[idx]; t0=t.mean(); h=(t-t0)*24; c=U[idx].mean(0); c/=np.linalg.norm(c); ra=np.degrees(np.arctan2(c[1],c[0]))%360; de=np.degrees(np.arcsin(c[2])); e=np.array([-c[1],c[0],0]); e/=np.linalg.norm(e); n=np.cross(c,e); X=(U[idx]@e)*AS; Y=(U[idx]@n)*AS; w=1/D.sig.values[idx]**2
            Sw,St,Stt=w.sum(),(w*h).sum(),(w*h*h).sum(); det=Sw*Stt-St**2; vx=(Sw*(w*h*X).sum()-St*(w*X).sum())/det; vy=(Sw*(w*h*Y).sum()-St*(w*Y).sum())/det; x0=(Stt*(w*X).sum()-St*(w*h*X).sum())/det; y0=(Stt*(w*Y).sum()-St*(w*h*Y).sum())/det; sv=np.sqrt(Sw/det); chi=((w*(X-x0-vx*h)**2).sum()+(w*(Y-y0-vy*h)**2).sum())/max(1,2*len(s)-4); v=np.hypot(vx,vy)
            if chi>CHI or v<NSIG*sv or v>RMAX_AS_H: continue
            # bridge check: does a stationary source explain it (same-night position spread)?
            for x in s: used.setdefault(x,[]).append(s)
            sy=D.syn.values[idx]; out.append((nt,t0,ra+np.degrees(x0/3600*np.pi/180)/np.cos(np.radians(de)),de+y0/3600,vx,vy,sv,chi,len(s),np.median(D.snr.values[idx]),(D.mag.values[idx]).mean(),''.join(D.band.values[idx]),sy[0] if (sy==sy[0]).all() else (-1 if (sy<0).all() else -2),np.ptp(t)*24)); mem.append(idx)
    if not out: return pd.DataFrame(),[]
    R=pd.DataFrame(out,columns='night t ra dec vx vy sv chi n snr mag bands syn span'.split()); ok=np.zeros(len(R),bool); lo=np.zeros(len(R)); hi=lo.copy()
    for nt,g in R.groupby('night'):
        o_,l,h_=allowed(g.ra.values,g.dec.values,g.vx.values,g.vy.values,g.sv.values,g.t.median(),sign); ok[g.index]=o_; lo[g.index]=l; hi[g.index]=h_
    R['rhi'],R['rlo']=lo,hi; R=R[ok]; mem=[mem[i] for i in R.index]; return R.reset_index(drop=True),mem
if __name__=='__main__':
    import time; E=pd.read_csv(sys.argv[1]); t=time.time(); E=E[E.target_name.isin(sys.argv[2].split(','))] if len(sys.argv)>2 else E; D=load(E); print(len(D),'detections',round(time.time()-t,1))
    for sg in (1,-1):
        t=time.time(); R,M=tracklets(D,sg); r=R[R.syn==-1]; print('sign',sg,'tracklets real',len(r),'synthetic',(R.syn>=0).sum(),'mixed',(R.syn==-2).sum(),round(time.time()-t,1)); print(r.sort_values('snr',ascending=False).head(25).round(3).to_string())
