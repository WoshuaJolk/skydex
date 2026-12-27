"""Amendment 2. Outcome classes and the three meanings of 'correct'. Replaces classify() in grouping.py; group() and slope() there are unchanged.
One tolerance for all: an entry passes if its motion differs from Gaia's by at most max(15 % of the speed, 30 mas/yr) and its error per axis is at most max(speed/5, 20 mas/yr), i.e. the motion would be
significant at 5 sigma. For a slow control the speed in both limits is that of the fast star it is paired with, so both are held to the same absolute accuracy."""
import math,collections,numpy as np; from common import *; from grouping import group,slope
def passes(s,e,v):
    q=[e['pmra'],e['pmdec'],e['pmraerr'],e['pmdecerr']]
    return e['ndet']>=3 and bool(np.isfinite(q).all()) and math.hypot(q[0]-s['pmra'],q[1]-s['pmdec'])<=max(.15*v,30) and math.hypot(q[2],q[3])/math.sqrt(2)<=max(v/5,20)
def judge(s,E,v,near=None):
    """E: entries holding at least one on-path detection: dict(non, ndet, pmra, pmdec, pmraerr, pmdecerr, dx, dy = mean position minus the star's 2016.0 position). near: the entry nearest that position,
    the star's or not (defaults to the nearest of E). v in mas/yr. Returns (class, any, largest, nearest); the last three are True when correct in that sense."""
    if not E: return 'absent',False,False,False
    big=max(E,key=lambda e:(e['non'],e['ndet'])); nr=near or min(E,key=lambda e:math.hypot(e['dx'],e['dy'])); own=[e for e in E if 2*e['non']>=e['ndet']]; n=sum(e['non'] for e in E)
    a=any(passes(s,e,v) for e in own); l=big in own and passes(s,big,v); r=passes(s,nr,v)
    if a: c='correct'
    elif n<6: c='too few detections'
    elif big['non']<.8*n: c='split'
    else: c='wrong' if np.isfinite([big['pmra'],big['pmdec']]).all() else 'none'
    return c,a,l,r
def simulate(s,mjd,ex,ey,expo,eps,rng,draws=25,joined=False):
    """chance of loss in each of the three senses, and mean number of entries with 2 or more detections"""
    px,py=path(s,mjd); sx,sy=np.hypot(ex,SYS),np.hypot(ey,SYS); t=mjd/YR; v=math.hypot(s['pmra'],s['pmdec']); R=[]; nf=0; nan=(float('nan'),)*2
    for _ in range(draws):
        x=px+rng.normal(0,sx); y=py+rng.normal(0,sy); L=group(x,y,ex,ey,expo,eps,joined); E=[]
        for k in set(L):
            m=L==k; n=int(m.sum()); a,b=(slope(t[m],x[m],sx[m]),slope(t[m],y[m],sy[m])) if n>1 else (nan,nan); E.append(dict(non=n,ndet=n,pmra=a[0],pmdec=b[0],pmraerr=a[1],pmdecerr=b[1],dx=np.average(x[m],weights=1/ex[m]**2),dy=np.average(y[m],weights=1/ey[m]**2)))
        R.append(judge(s,E,v)[1:]); nf+=sum(e['non']>=2 for e in E)
    return 1-np.mean(R,0),nf/draws
if __name__=='__main__':   # synthetic entries only
    s=dict(pmra=600.,pmdec=0.); e=lambda non,ndet,p,err,dx=0.,q=0.:dict(non=non,ndet=ndet,pmra=p,pmdec=q,pmraerr=err,pmdecerr=err,dx=dx,dy=0.); nan=float('nan'); J=lambda *E:judge(s,list(E),600)
    assert J()==('absent',False,False,False); assert J(e(9,9,650,5))==('correct',True,True,True); assert J(e(9,9,650,150))[0]=='wrong'; assert J(e(9,9,480,5))[0]=='wrong'; assert J(e(9,9,nan,nan))[0]=='none'
    assert J(e(5,5,600,5,1.),e(4,4,0,5,.1))==('correct',True,True,False); assert J(e(4,4,600,5),e(5,5,0,5,1.))==('correct',True,False,True); assert J(e(4,4,0,5),e(5,5,0,5))[0]=='split'; assert J(e(3,3,0,5))[0]=='too few detections'
    c=dict(pmra=5.,pmdec=0.); assert judge(c,[e(9,9,60,5)],600)[1] and not judge(c,[e(9,9,60,5)],150)[1]; print('class checks passed')
