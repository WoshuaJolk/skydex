"""Do the TESS dips of Nov 2025 to Jan 2026 come back at the same place of the star's turn? Dip list, repeat test at all periods, random tests"""
import pandas as pd,numpy as np
P=4.7520;d=pd.read_csv('tess_ffi_hourly.csv');rng=np.random.default_rng(2)
def curve(s,Pw=P):
    y=d[d.sector==s].sort_values('mjd');y=y[y.background<y.background.median()*2.5];t=y.mjd.values;f=y.relative_flux.values
    A=np.c_[np.cos(2*np.pi*t/Pw),np.sin(2*np.pi*t/Pw),np.cos(4*np.pi*t/Pw),np.sin(4*np.pi*t/Pw),np.ones(len(t)),t-t.mean()];w=np.ones(len(t))
    for _ in range(40):c=np.linalg.lstsq(A*w[:,None],f*w,rcond=None)[0];e=f-A@c;w=np.where(e<-.006,.05,1.)
    return t,e
def grid(t,e,st=1/12):
    T=np.arange(t[0],t[-1],st);v=np.interp(T,t,pd.Series(e).rolling(5,center=True,min_periods=2).median());k=np.array([abs(t-x).min()<.1 for x in T]);v[~k]=np.nan;return T,v
def acf(v,lags):
    o=[]
    for L in lags:
        a,b=v[:-L],v[L:];k=np.isfinite(a)&np.isfinite(b);o.append(np.corrcoef(a[k],b[k])[0,1] if k.sum()>150 else np.nan)
    return np.array(o)
for s in(98,110):
    t,e=curve(s);T,v=grid(t,e);dm=v-np.nanmedian(v);hp=dm-pd.Series(dm).rolling(37,center=True,min_periods=12).median().values   # remove slow changes over 3 d
    lags=np.arange(20,150 if s==98 else 110)
    for nm,q in(('curve',np.clip(dm,-.05,.02)),('3-day trend removed',np.clip(hp,-.04,.02))):
        a=acf(q,lags);i=np.argsort(np.nan_to_num(a,nan=-1))[::-1];j=np.argmin(abs(lags/12-P));u=[]
        for k in i:
            if all(abs(lags[k]-x)>5 for x in u):u.append(lags[k])
        print(s,nm,'| match with itself after one turn %.2f; best shifts (d, match)'%a[j],[(round(x/12,2),round(float(a[x-lags[0]]),2)) for x in u[:5]],'two turns %.2f'%acf(q,[round(2*P*12)])[0])
t,e=curve(98);T,v=grid(t,e);G=v.copy();M=[]
while True:
    i=np.nanargmin(G)
    if G[i]>-.015:break
    M.append(T[i]);G[abs(T-T[i])<.5]=0
M=np.array(sorted(M));print('dips',len(M))
# statistic: mean distance of each dip to the nearest dip of ANOTHER turn, in phase
def near(M,p):
    f=(M/p)%1;D=abs((f[:,None]-f+.5)%1-.5);D[abs(M[:,None]-M)<.6*p]=9;return np.mean(np.minimum(D.min(1),.5))*p
PP=np.arange(3,8,.01);q=np.array([near(M,p) for p in PP]);n0=near(M,P);print('mean distance to a dip of another turn: %.3f d at the spin period; share of periods 3 to 8 d that do better %.3f; best %.2f d'%(n0,(q<=n0).mean(),PP[q.argmin()]))
gap=np.diff(M);cov=lambda x:np.nanmin(abs(T[np.isfinite(v)]-x))<.1;h=[]
while len(h)<4000:
    m=M[0]+np.r_[0,np.cumsum(rng.permutation(gap))];h.append(near(m,P))
print('random order of the gaps between dips: as good or better in %.4f'%np.mean(np.array(h)<=n0))
# strength of a repeat: match after one turn plus match after two turns, at all trial periods and in curves cut into pieces and put together in random order
hp=v-np.nanmedian(v);hp=np.clip(hp-pd.Series(hp).rolling(37,center=True,min_periods=12).median().values,-.04,.02)
def st(q,p):return acf(q,[round(p*12)])[0]+acf(q,[round(2*p*12)])[0]
PP=np.arange(3,7.0,1/12);S=np.array([st(hp,p) for p in PP]);s0=max(st(hp,x) for x in(P-1/12,P,P+1/12));print('one turn + two turns: %.2f; share of periods 3 to 7 d with more %.2f; best'%(s0,np.nanmean(S>=s0)),[(round(PP[i],2),round(S[i],2)) for i in np.argsort(-np.nan_to_num(S,nan=-9))[:6]])
B=18;n=len(hp)//B;blk=hp[:n*B].reshape(n,B);h=[]
for _ in range(1500):q=blk[rng.permutation(n)].ravel();h.append(max(st(q,x) for x in(P-1/12,P,P+1/12)))
print('pieces of 1.5 d in random order reach this in %.4f'%np.nanmean(np.array(h)>=s0))
