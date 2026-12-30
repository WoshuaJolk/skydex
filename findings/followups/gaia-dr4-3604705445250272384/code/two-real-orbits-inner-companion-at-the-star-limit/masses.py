"""Errors of the two orbits from redrawn passes, and the masses for companions that shine like normal dwarfs or not at all"""
from two import *
import re
D=365.25;Q0=[1985.2/D,.30,None,162.6/D,.12,None]
def bestq():
    J=[([1985/D,.3,f*5.4,162.6/D,.12,g*.445],.02) for f in(0,.25,.5,.75) for g in(0,.25,.5,.75)]
    return min((fitn(*j) for j in J),key=lambda x:x[0])
def red(a):
    import two;q,s_=a;g=np.random.default_rng(s_);i=g.integers(0,N,N);o={k:getattr(two,k) for k in('d','t','psi','y','s','S_','C_')}
    two.d={k:v[i] for k,v in o['d'].items()};two.t,two.psi,two.y,two.s,two.S_,two.C_=[o[k][i] for k in('t','psi','y','s','S_','C_')]
    try:c,x=two.fitn(np.ravel(q),.02);p=two.sol(x,.02)[1]
    finally:
        for k,v in o.items():setattr(two,k,v)
    return out(x,p)
def out(x,p):r=[];[r.extend([x[i][0]*D,x[i][1],*size(np.r_[p[:5],p[5+4*i:9+4*i]])]) for i in(0,1)];return r+[p[4]]
def tab(c):       # light and mass of normal dwarfs (Pecaut & Mamajek), column c counted from the end or the start
    T=[]
    for l in open('mam.txt'):
        w=l.split()
        if len(w)>25 and re.match(r'^[KM][\d.]+V ',l) and w[-2]!='...' and w[c]!='...' and .076<float(w[-2])<.8:T.append((float(w[-2]),float(w[c])))
    return np.array(sorted(T)).T
MT={'G':tab(13),'K':tab(22)}
def L(m,b):return np.where(m<.077,0,10**(-.4*np.interp(m,*MT[b])))
if __name__=='__main__':
    c,q=bestq();x0=out(q,sol(q,.02)[1]);print('best chi2 %.1f'%c,np.round(x0,3))
    with Pool(9) as pp:B=np.array(pp.map(red,[(q,s) for s in range(200)],chunksize=5))
    np.save('b.npy',np.vstack([x0,B]));print('redrawn passes: middle, 16%, 84%\n',np.percentile(B,[50,16,84],axis=0).round(3))
    r=sol(q,.02)[2];w=r/np.hypot(s,.02);print('largest misfit %.1f sigma'%abs(w).max(),'| no extra noise chi2 %.1f'%sol(q,0)[0]);print(MT['G'],MT['K'])
