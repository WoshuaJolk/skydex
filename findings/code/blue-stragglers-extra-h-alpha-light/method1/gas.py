"""Second stage, fixed after plant_dil.py showed that companion light alone can pass the flag: the H-alpha residual is fitted with (a) a free share of extra light (the predicted line shape itself) and (b) the same plus one Gaussian of emission (centre -150 to 150, sigma 80 to 240 km/s). t = emission equivalent width over its error (errors scaled to the wing scatter). Threshold from planted dilution. usage: gas.py <ha.parquet> <out.csv>"""
import sys,numpy as np,pandas as pd
O=pd.read_parquet(sys.argv[1]).reset_index(drop=True); z=np.load(sys.argv[1].replace('.parquet','.npz')); Y,P,V,vg=[z[k].astype(float) for k in('Y','P','V','vg')]; sc='SN_R' if 'SN_R' in O else 'snMedian'; W=np.abs(vg)<2200; G=[(c,s,np.exp(-.5*((vg-c)/s)**2)) for c in(-150,-75,0,75,150) for s in(80,120,170,240)]; G=[(c,s,g/(g.sum()*2)) for c,s,g in G]
def fit(Y,P,V):
    R=Y-P; g=np.isfinite(R)&(V<8)&(V>0)&W; w=np.where(g,1/(np.where(g,V,1)+.008**2),0); R=np.where(g,R,0); q=1-P; one=np.ones_like(q); o=np.zeros((len(Y),4)); o[:,0]=-99
    def sol(cols):
        A=np.stack(cols,2); M=np.einsum('nvi,nv,nvj->nij',A,w,A)+1e-9*np.eye(A.shape[2]); b=np.einsum('nvi,nv,nv->ni',A,w,R); C=np.linalg.inv(M); x=np.einsum('nij,nj->ni',C,b); r=R-np.einsum('nvi,ni->nv',A,x); return x,C,(w*r**2).sum(1),r
    n=np.maximum(g.sum(1)-3,1); b0=sol([q,one])[2]; best=np.full(len(Y),np.inf)
    for c,s,t in G:
        x,C,ch,r=sol([q,one,np.repeat(t[None],len(Y),0)]); f=np.sqrt(np.maximum(ch/n,1)); tt=x[:,2]/np.sqrt(C[:,2,2])/f; k=np.abs(tt)>np.abs(np.where(np.isfinite(best),o[:,0],0)); best[k]=ch[k]; o[k]=np.c_[tt,x[:,2],np.full(len(tt),c),np.full(len(tt),s)][k]
    return o
def many(Y,P,V): return np.concatenate([fit(Y[i:i+2000],P[i:i+2000],V[i:i+2000]) for i in range(0,len(Y),2000)])
if __name__=='__main__':
    ok=np.isfinite(O.Z.values); A=np.full((len(O),4),np.nan); A[ok]=many(Y[ok],P[ok],V[ok]); O['gasT'],O['gE'],O['gc'],O['gs']=A.T; sn=O[sc].values; r=np.random.default_rng(3); base=np.flatnonzero((O.grp=='BS')&(O.Z.abs()<2)&(O.FEH>-3.5)&(O.gasT.abs()<90)); q=O[(O.grp=='BS')&(O.FEH>-3.5)&(O.VRAD.abs()<590)]
    print('threshold: BS above / below (absorption side) at t'); 
    for t in(4,5,6,7,8): print('  ',t,(q.gasT>t).sum(),(q.gasT<-t).sum(),'of',len(q))
    for s in(0,.1,.2,.3,.4):
        i=r.choice(base,3000); o=fit(1-(1-Y[i])*(1-s),P[i],V[i]) if len(i)<=2000 else many(1-(1-Y[i])*(1-s),P[i],V[i]); print('  extra light %.0f %%: share with t>5 %.2f %%, t>6 %.2f %%, t>7 %.2f %%'%(100*s,*[100*((o[:,0]>t)&(o[:,1]>.4)).mean() for t in(5,6,7)]))
    for ew in(.5,1,2,4):
        i=r.choice(base,1500); g=np.exp(-.5*((vg[None]-r.normal(0,60,len(i))[:,None])/149)**2); g/=g.sum(1,keepdims=True)*2; o=many(Y[i]+ew*g,P[i],V[i]); h=np.digitize(sn[i],[20,40,80]); print('  planted gas %.1f A: found (t>6) by S/N <20, 20-40, 40-80, >80: '%ew,[round(100*(o[h==k,0]>6).mean()) for k in range(4)])
    O.drop(columns=[c for c in O if c.startswith('f_')]).to_csv(sys.argv[2],index=False) if len(O)<200 else O[['TARGETID','gasT','gE','gc','gs']+(['specObjID'] if 'specObjID' in O else [])].to_csv(sys.argv[2],index=False)
