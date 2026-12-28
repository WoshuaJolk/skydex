"""One wide orbit for everything? Gaia light centre (share x separation, its motion), proper motions 1991/1991-2016/2017 and dip times 1990-2024"""
import sys
from multiprocessing import Pool
from ctl import *
g=addfov(target(),'EA.dat');t=g['t'];S,C=np.sin(g['psi']),np.cos(g['psi']);u=1/g['F']-1;v=g['fov'];c0,c1,p0,_=run(g)
w=1/np.hypot(g['s'],.1);d=S*(p0[0]+p0[2]*t)+C*(p0[1]+p0[3]*t);A=np.c_[B(g,1),(v>0)*d*d/1e3,(v<0)*d*d/1e3];q=orbit.lsq(A,g['y']-d*u,w)[0];pmG=q[3:5];PLX=2.90
m=pd.read_csv('par/minimum_times.csv');Y=m.year.values;OC=m.minutes_late.values;eOC=np.hypot(m.error_minutes.values,5)
def rel(p,y):  # separation third minus pair: E,N mas; z au (away)
    P,e,ci,om,O,ph=p[:6];e=np.clip(e,0,.95);M=p[8];a=(M*P*P)**(1/3)
    Mn=(2*np.pi*((y-2017.5)/P-ph)+np.pi)%(2*np.pi)-np.pi;E=Mn+e*np.sin(Mn)
    for _ in range(25):E=E-(E-e*np.sin(E)-Mn)/(1-e*np.cos(E))
    X,Yy=a*(np.cos(E)-e),a*np.sqrt(1-e*e)*np.sin(E);x=X*np.cos(om)-Yy*np.sin(om);yy=X*np.sin(om)+Yy*np.cos(om);si=np.sqrt(1-ci*ci)
    n=x*np.cos(O)-yy*np.sin(O)*ci;ea=x*np.sin(O)+yy*np.cos(O)*ci;return ea*PLX,n*PLX,yy*si
def res(p,parts=0):
    f3,F3=p[6],p[7];y1,y2=2015.5,2019.5;yy=np.array([y1,y2,1991.0,1991.5,1991.25,2016.0,2016.,2019.]);E,N,_=rel(p,yy);o=[]
    for k,y in((0,y1),(1,y2)):T=y-2017.5;o+=[(F3*E[k]-p0[0]-p0[2]*T)/2.,(F3*N[k]-p0[1]-p0[3]*T)/1.2]
    k=F3-f3;b=p[9:11];pm=lambda i,j:np.array([(E[j]-E[i])*k/(yy[j]-yy[i]),(N[j]-N[i])*k/(yy[j]-yy[i])])+b
    o+=list((pm(2,3)-[5.2,.56])/.45)+list((pm(4,5)-[3.221,.544])/.03)+list((pm(6,7)-pmG)/.15)
    z=-f3*rel(p,Y)[2]*499.005/60;r=OC-z;AA=np.c_[np.ones(len(Y)),Y-2017];W=1/eOC;c=np.linalg.lstsq(AA*W[:,None],r*W,rcond=None)[0];tr=(r-AA@c)*W
    pr=[(p[8]-9)/3,(F3-.55)/.12]
    return (np.array(o),tr,np.array(pr)) if parts else np.r_[o,tr,pr]
lo=[15,0,-.999,-7,-7,-1.5,.1,.35,3,-20,-20];hi=[400,.95,.999,14,14,1.5,.75,.92,18,20,20]
def one(s):
    R=np.random.default_rng(s);x=[np.exp(R.uniform(np.log(18),np.log(200))),R.uniform(0,.8),R.uniform(-.95,.95),R.uniform(0,6.28),R.uniform(0,6.28),R.uniform(-.5,.5),R.uniform(.2,.6),R.uniform(.45,.75),R.uniform(5,13),3,.5]
    f=least_squares(res,x,bounds=(lo,hi),x_scale=[20,.2,.3,1,1,.2,.1,.1,2,1,1],max_nfev=120);return 2*f.cost,f.x
if __name__=='__main__':
    print('light centre motion in Gaia %.2f %.2f mas/yr'%tuple(pmG));r=OC;W=1/eOC
    for d_ in(1,2):
        A_=np.vander(Y-2010,d_+1);c=np.linalg.lstsq(A_*W[:,None],r*W,rcond=None)[0];print('dip times, polynomial',d_,'chi2 %.0f of %d'%((((r-A_@c)*W)**2).sum(),len(Y)))
    with Pool(9) as P_:o=sorted(P_.map(one,range(500),chunksize=5),key=lambda z:z[0])
    print('data 27 numbers, 13 free; best fits:')
    for c,x in o[:12]:
        a,b,pr=res(x,1);print('chi2 %.1f (sky %.1f times %.1f prior %.1f) P %.0f yr e %.2f i %.0f f3 %.2f share %.2f M %.1f a %.0f au'%(c,(a**2).sum(),(b**2).sum(),(pr**2).sum(),x[0],x[1],np.degrees(np.arccos(x[2])),x[6],x[7],x[8],(x[8]*x[0]**2)**(1/3)),'sep 1991 %.0f 2017.5 %.0f 2027 %.0f mas'%tuple(np.hypot(*rel(x,np.array([y]))[:2])[0] for y in(1991.25,2017.5,2027)))
    good=[x for c,x in o if c<o[0][0]+6];print(len(good),'fits within 6: P %.0f-%.0f'%(min(x[0] for x in good),max(x[0] for x in good)),'sep 2027 %.0f-%.0f'%(min(np.hypot(*rel(x,np.array([2027.]))[:2])[0] for x in good),max(np.hypot(*rel(x,np.array([2027.]))[:2])[0] for x in good)))
