"""Five halo stars: orbit from the raw Gaia passes, companion mass if dark, for several parallax corrections."""
import small as R
from small import *
E=[('h4','1523197786317099008',.588,.031,2589.),('h2','3200647944384063616',.634,.033,1130.4),('h3','5110226962947876096',.640,.032,1015.3),('h1','3557553645007308800',.745,.034,1017.8),('c','5136025521527939072',.80,.035,535.9)]
S.update({k:(i,m,p) for k,i,m,s,p in E});SM={e[0]:e[3] for e in E}
def best(k):
    d=load(k,True);P=S[k][2]/365.25;st=[[P*f,e,t*P] for f in(1.,.98,1.02) for e in(.2,.5,.8) for t in np.arange(0,1,.125)];nd=0
    c,q=fit(d,.05,st)
    while True:
        ja=0.
        while lin(q,d,ja)[0]>len(d['y'])-12:ja+=.004
        c,q=fit(d,ja,[q]);r=lin(q,d,ja)[2];j=abs(r).argmax()
        if abs(r[j])<4 or nd>8:break
        d={x:np.delete(v,j) for x,v in d.items()};nd+=1
    c,q=fit(d,ja,[q]+st);return d,ja,q,nd
def mass(q,d,ja,z,m1):_,p,_=lin(q,d,ja);a0,inc=size(p);return m2((a0/(p[4]+z))**3/q[0]**2,m1),a0,inc,p[4]
def one(a):
    k,d,ja,q,z,s=a;g=np.random.default_rng(s);n=len(d['y']);i=g.integers(0,n,n);e={x:v[i] for x,v in d.items()};c,x=fit(e,ja,[q],40);return mass(x,e,ja,z,max(g.normal(S[k][1],SM[k]),.3))[0]
def Kof(m,k,q,inc):P=q[0];a1=(P*P*(m+S[k][1]))**(1/3)*m/(m+S[k][1]);return 2*np.pi*4.74047*a1*np.sin(np.radians(inc))/P/np.sqrt(1-q[1]**2)
if __name__=='__main__':
    with Pool(9) as p:
        for (k,i,m1,_,_),(d,ja,q,nd) in zip(E,p.map(best,[e[0] for e in E],chunksize=1)):
            zt=-float(G[i]['tentative_parallax_bias']);o='%s %s passes %d dropped %d noise %.3f P %.1f e %.3f'%(k,i,len(d['y']),nd,ja,q[0]*365.25,q[1])
            for l,z in(('none',0.),('.050',.05),('table %.3f'%zt,zt)):
                m,a0,inc,plx=mass(q,d,ja,z,m1);B=np.array(p.map(one,[(k,d,ja,q,z,s) for s in range(160)],chunksize=5));o+='\n   correction %-11s companion %.2f, 68%% %.2f-%.2f, 95%% %.2f-%.2f, above 1.38: %.0f%%  K %.1f'%(l,m,*np.percentile(B,[16,84,2.5,97.5]),100*np.mean(B>1.38),Kof(m,k,q,inc))
            print(o+'\n   parallax %.3f size %.3f tilt %.1f'%(plx,a0,inc),flush=True)
