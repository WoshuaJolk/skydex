"""Where can a second eclipse hide? Good nights of Gaia, ZTF, Pan-STARRS and ATLAS against the phase"""
from load import *
g=gaia();g=g[g.eg<.03];z=ztf();p=ps1();n=nights()
z=z.assign(n=np.floor(z.mjd)).groupby('n').agg(t=('mjd','mean'),dm=('dm','median'))
T=np.r_[g.mjd,z.t,p.obsTime];m=np.r_[g.g,z.dm,p.dm];S=np.array(['G']*len(g)+['Z']*len(z)+['P']*len(p))
A=n;At=A.t.values;Al=A.l.values;Ae=np.where(A.F=='o',.10,.06)
print('nights: Gaia %d ZTF %d PS1 %d ATLAS %d'%((S=='G').sum(),(S=='Z').sum(),(S=='P').sum(),len(A)))
f=np.arange(0,P,.05);wr=lambda x:(x+P/2)%P-P/2;tp=(T-T0)%P;ta=(At-T0)%P
def cover(w,depth):
    """share of phases where the middle 60% of an eclipse of length w has a normal night"""
    ex=np.zeros(len(f),bool);exa=ex.copy();lim=.3*depth;lo=1-10**(-.4*depth)
    for i,x in enumerate(f):
        d=abs(wr(tp-x));k=d<.3*w;ex[i]=(m[k]<lim).any()
        a=abs(wr(ta-x))<.3*w;exa[i]=ex[i] or (a.any() and ((Al[a]-(1-lo))/Ae[a]).sum()/a.sum()**.5>4)
    return ex,exa
for w in(.4,.6,.9,1.3,1.7):
    e,a=cover(w,.5);h=(f>.35*P)&(f<.65*P);print('length %.1f d: excluded at %.0f%% of phases (Gaia, ZTF, PS1), %.0f%% with ATLAS; phase 0.35 to 0.65: %.0f%%'%(w,100*e.mean(),100*a.mean(),100*a[h].mean()))
print('precise points over 0.12 mag faint, away from the main eclipse:')
for q in np.flatnonzero((m>.12)&(abs(wr(T-T0))>2)):
    k=(abs(wr(tp-tp[q]))<.4)&(np.arange(len(T))!=q);print('  %s %.2f phase %.4f %.2f mag | others within 0.4 d of this phase:'%(S[q],T[q],tp[q]/P,m[q]),[(S[j],round(float(wr(tp[j]-tp[q])),2),round(float(m[j]),2)) for j in np.flatnonzero(k)][:8])
print('the ATLAS night of 6 Dec 2026');x=(61380.233-T0)%P
for t,l,F,s in sorted(zip(At,Al,A.F,A.s)):
    if abs(wr((t-T0)%P-x))<1.2:print('  ATLAS %s %.2f off %+.2f light %.2f'%(F,t,wr((t-T0)%P-x),l))
for t,v,s in zip(T,m,S):
    if abs(wr((t-T0)%P-x))<1.2:print('  %s %.2f off %+.2f %.3f mag'%(s,t,wr((t-T0)%P-x),v))
c=A[(A.F=='c')];r=(c.l-1)/.060;print('c nights %d, below 0.85: %d, below 0.80: %d, above 1.20: %d, above 1.33: %d'%(len(c),(c.l<.85).sum(),(c.l<.8).sum(),(c.l>1.2).sum(),(c.l>1.33).sum()))
