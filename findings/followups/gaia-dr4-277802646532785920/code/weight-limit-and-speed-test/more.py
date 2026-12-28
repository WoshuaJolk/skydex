"""Which APOGEE speeds carry the limit (mode apo a|b), and the speeds in 2027.0 that each weight allows (mode speed)."""
from runs import *
def chain(a):
    m,d,x0,C=a;out=[];x=np.array(x0)
    o,z,z2=resid(x,2.,m,C,True);v0=star(x,2.,m,np.array([2027.]))[2][0]+z2[0];v=np.round(v0*4)/4
    for i in range(16):
        r=warm((m,[x],C,v))
        if r[3] is None:break
        c=r[2];x=r[3];out.append((m,float(v),c))
        if c>105:break
        v+=d*.25
    return out,v0
if __name__=='__main__':
    t0=time.time()
    with mp.Pool(5) as po:
        if sys.argv[1]=='apo':
            L=[('no 2023 speed',dict(noyr=(2023.1,))),('no 2012 speeds',dict(noyr=(2012.78,))),('no 2023, Gaia offset free',dict(noyr=(2023.1,),gz=50.)),('APOGEE releases may differ by 0.5 km/s',dict(dz=.5)),('APOGEE releases may differ by 1.0 km/s',dict(dz=1.)),('period at most 60 yr',dict(pmax=60.))]
            for nm,C in L[slice(0,3) if sys.argv[2]=='a' else slice(3,6)]:
                C={**CFG,**C};r=pf_(po,2.,C);c0=np.array([x[2] for x in r]);q=r[10];z2=resid(q[3],2.,q[1],C,True)[2]
                print(f'{nm:40s} best chi2 {c0.min():.1f}; at least {lim(r,3.84):.1f} (95%), {lim(r,8.8):.1f} (99.7%); extra chi2',dict(zip(SM.tolist(),(c0-c0.min()).round(1).tolist())),'| weight 12: P %.0f, 2027.0 %.1f km/s'%(np.exp(q[3][0]),star(q[3],2.,q[1],np.array([2027.]))[2][0]+z2[0]),round(time.time()-t0),flush=True)
        else:
            B=json.load(open('best.json'));K=(3.,6.,8.5,12.,18.);r=pf_(po,2.,{**CFG,'pmax':60.},3,K);S60={x[1]:x[3] for x in r}   # second start: best orbit of at most 60 yr
            J=po.map(chain,[(m,d,x0,CFG) for m in K for x0 in(B[str(m)],S60[m]) for d in(1,-1)],chunksize=1);c0=min(x[2] for j,_ in J for x in j);out=[]
            for m in K:
                s_=sorted({v:min(x[2] for j,_ in J for x in j if x[0]==m and x[1]==v) for v in {x[1] for j,_ in J for x in j if x[0]==m}}.items());ok=[v for v,c in s_ if c-c0<4+(min(c for _,c in s_)-c0)];ab=[v for v,c in s_ if c-c0<9]
                print('weight %.1f: best 2027.0 speed %.2f; within 4 of its own best %.2f to %.2f; within 9 of the overall best %s'%(m,min(s_,key=lambda t:t[1])[0],min(ok),max(ok),(min(ab),max(ab))),[(v,round(float(c-c0),1)) for v,c in s_]);out+=[[m,v,c-c0] for v,c in s_]
            json.dump(out,open('speed2.json','w'));print(round(time.time()-t0))
