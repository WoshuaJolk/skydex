"""Real interstellar laws (Cardelli, Clayton and Mathis 1989) instead of a single power, gaps of the 2020 curve, leave-one-out"""
import io,contextlib,numpy as np
with contextlib.redirect_stdout(io.StringIO()):
    from same import *
def ccm(l,Rv):
    x=1000/l
    if x<1.1:a,b=.574*x**1.61,-.527*x**1.61
    else:
        y=x-1.82;a=np.polyval([.32999,-.77530,.01979,.72085,-.02427,-.50447,.17699,1],y);b=np.polyval([-2.09002,5.30260,-.62251,-5.38434,1.07233,2.28305,1.41338,0],y)
    return a+b/Rv
def run(k,D=D,w=w20,free=True):
    P=lambda b,t,S,A:A*np.interp(t+S,t0,T)*k(lam[b])/k(lam['r'])
    f=lambda p:np.array([(m-P(b,t,p[0],p[1] if free else 1.))/e for b,t,m,e in D]+[(m-P(b,t,0,1))/e for b,t,m,e in w])
    y=least_squares(f,[2336,1.] if free else [2336.]);return 2*y.cost,y.x
print('gaps over 15 days in the 2020 r curve:',[(int(a),int(b)) for a,b in zip(R[:-1,0],R[1:,0]) if b-a>15 and 59040<b<59400])
print('times of the 2014 points on the 2020 curve:',sorted({int(t+2336.2) for b,t,m,e in D}))
for nm,k in(('grey',lambda l:1.),('power 1.0 (fine soot)',lambda l:l**-1.),('interstellar R 3.1',lambda l:ccm(l,3.1)),('interstellar R 5.5',lambda l:ccm(l,5.5))):
    a=run(k);b=run(k,free=False);c=run(k,nw,[]);print('%-22s chi2 %.1f, depth ratio %.2f | equal depth %.1f | without WISE %.1f, ratio %.2f, shift %.1f'%(nm,a[0],a[1][1],b[0],c[0],c[1][1],c[1][0]))
k=lambda l:l**-1.1;days=sorted({round(t) for b,t,m,e in nw})
for x in days:
    s=[v for v in nw if round(v[1])!=x];y=run(k,s,[]);p=[(v[0],round(float(v[2]),2),round(float(y[1][1]*np.interp(v[1]+y[1][0],t0,T)*k(lam[v[0]])/k(lam['r'])),2)) for v in nw if round(v[1])==x];print('leave out %d: shift %.1f, depth %.2f; left-out measured, predicted %s'%(x,*y[1],p))
# only points where ZTF has data within 6 days
ok=[v for v in nw if abs(F[:,0]-v[1]-2336.2).min()<7];print('points with a ZTF night within 7 days: %d of %d; fit on them: chi2 %.1f shift %.1f depth %.2f'%(len(ok),len(nw),*[(lambda y:(y[0],*y[1]))(run(k,ok,[]))][0]))
