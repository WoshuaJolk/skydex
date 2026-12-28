"""Wave period against the VSX period for the stars where the two do not differ by a factor of 2: variance explained by a 6-harmonic curve at each candidate orbit, all ZTF bands together (own mean per band; one shape, amplitude scaled per band is not attempted: each band fitted by itself)."""
import sys; sys.path.insert(0,'code'); import numpy as np,pandas as pd; from lsmany import load
s=pd.read_csv('stars.csv').set_index('gaia_dr3')
def ex(q,P,K=6):
    t,m,e,b=q; a=c=0
    for x in np.unique(b):
        u=b==x
        if u.sum()<60: continue
        A=np.column_stack([np.ones(u.sum())]+[g(2*np.pi*k*t[u]/P) for k in range(1,K+1) for g in (np.cos,np.sin)]); w=1/e[u]; r=(m[u]-A@np.linalg.lstsq(A*w[:,None],m[u]*w,rcond=None)[0])*w; y=(m[u]-np.average(m[u],weights=w**2))*w; a+=(r**2).sum(); c+=(y**2).sum()
    return 1-a/c
for g in (1369582817777214464,3438805358417414656,3837464978744086784,3044203245234426112,1135838087505633280,1003859892892230144):
    r=s.loc[g]; q=load(r.desi_targetid,clip=12); w=r.wave_period_d; v=r.vsx_period_d; T=np.ptp(q[0]); C={'wave':w,'2 wave':2*w,'VSX':v,'VSX/2':v/2,'2 VSX':2*v}
    if g==1369582817777214464: C['alias 1/(1/P+3)']=1/(1/(v/2)+3)
    print(g,r.vsx_type,'n',len(q[0]),'days',round(T))
    for k,P in C.items():
        if P<.05: continue
        f=1/P+np.linspace(-1,1,81)*1/T; e=[ex(q,1/x) for x in f]; i=int(np.argmax(e)); print('   %-16s %.5f d: explained %.3f (best near %.5f)'%(k,P,max(e),1/f[i]))
