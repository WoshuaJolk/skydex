"""Second method, no line fitting: straight continuum from side windows, sum the flux, narrow-line cores masked. Same [O III] scale."""
import csv,sys;from cand import *
ob=S;CS=list(csv.DictReader(open('data/cand.csv')));D={c['name']:c for c in csv.DictReader(open('data/candidates.csv'))}
WIN={'Hb':((4790,4935),((4740,4785),(5060,5130))),'Ha':((6470,6660),((6400,6450),(6760,6800)))}
def flux(f,v,L,z):
    (a,b),sd=WIN[L];w=W/(1+z);l0,_,mk=LINES[L];c=np.zeros(W.size,bool)
    for p,q in sd:c|=(w>p)&(w<q)
    c&=v>0;m=(w>a)&(w<b)
    good=m&(v>0)
    for x,h in mk: good&=abs(w-x)*C/x>h
    if c.sum()<40 or good.sum()<.5*m.sum(): return np.nan,np.nan
    A=np.c_[np.ones(c.sum()),w[c]-LINES[L][0]];r=lsq(A,f[c],v[c]);B=np.c_[np.ones(good.sum()),w[good]-LINES[L][0]];dw=.8/(1+z)
    F=(f[good]-B@r[0]).sum()*dw;g=B.sum(0)*dw;ch=max(1,r[2]/c.sum());return F,np.sqrt((1/v[good]).sum()*dw**2+g@r[1]@g*ch)
res=[]
for c in CS:
    d=D[c['name']];lab=int(c['lab']);L=c['line'];z=float(c['z'])
    n=next(k for k in np.where(T['lab']==lab)[0] if abs(S['MEAN_MJD'][T.i[k]]-float(c['mjd1']))<.01 and abs(S['MEAN_MJD'][T.j[k]]-float(c['mjd2']))<.01);t=T[n]
    f1,v1=spec(t.i);f2,v2=spec(t.j);k=t.k;a=flux(f1,v1,L,z);b=flux(f2*k,v2/k/k,L,z);sg=1 if d['direction']=='brighter' else -1
    df=b[0]-a[0];e=np.hypot(np.hypot(a[1],b[1]),.05*max(abs(a[0]),abs(b[0])));res.append((c['name'],d['doubt'],L,a[0],b[0],sg*df/e));
import pickle;pickle.dump(res,open('data/free.pkl','wb'))
g=[r for r in res if not r[1]];print('clear',len(g),'measurable',sum(np.isfinite(r[5]) for r in g),'same way >3sig',sum(r[5]>3 for r in g),'>5',sum(r[5]>5 for r in g));[print('weak',r) for r in g if not r[5]>3]
print('doubtful same way >3',sum(r[5]>3 for r in res if r[1]),'of',sum(bool(r[1]) for r in res))
