"""Other star masses; physical limit on long periods; planted orbits of 10, 13.4 and 30 years; speeds to come; points for the plot"""
import walk as W_,csv
from walk import *
def host(m):
    W_.PR=(m,.005);z=min((lsq(d,[np.r_[y[:6],y[6]+.62*(m-1.23),m]],1) for y in(x,TR[10.],TR[17.])),key=lambda v:v[0]);return m,z[0],np.exp(z[1][0]),z[1][6]
def free(P):      # sky orbit and speed orbit free of each other: ratio up to 1 only, or any
    o=[]
    for bs in((.8,.85,.9,.95,1.),(1.05,1.1,1.2,1.3,1.4)):
        q=[]
        for b in bs:
            l,h=LL.copy(),HH.copy();l[0]=np.log(P)-1e-5;h[0]=np.log(P)+1e-5
            q.append((min(2*least_squares(res,np.clip(y,l+1e-6,h-1e-6),bounds=(l,h),x_scale=[.05,.05,.2,.2,.1,.05,.1,.1],args=(d,'free',PR,.6,b),max_nfev=50).cost for y in(x,TR.get(P,x))),b))
        o.append(min(q))
    return P,o
def pl(a):
    P,s=a;y=TR[P];r=res(y,d,'dark',PR,full=True);g=np.random.default_rng(s);sv=np.hypot(d['sv'],d['jv']);e=dict(d);e['y']=d['y']-r[0]*d['s']+g.normal(0,1,len(d['s']))*d['s'];e['v']=d['v']-r[1]*sv+g.normal(0,1,len(sv))*sv
    z=min((lsq(e,[q],0,nf=30) for q in(TR[10.],TR[13.4],TR[20.],TR[30.])),key=lambda v:v[0]);return np.exp(z[1][0]),z[1][6],lsq(e,[TR[30.]],0,P=30.,nf=30)[0]-z[0]
d,x=data(0);TR={}
if __name__=='__main__':
    TR.update({P:lsq(d,[x]+starts(3,P),0,P=P)[1] for P in(10.,13.4,17.,20.,30.,60.)})
    with Pool(9) as p:
        print('star mass, chi2, period, companion:',' | '.join('%.1f %.1f %.1f %.2f'%z for z in p.map(host,(.6,.8,1.,1.23,1.5,1.7,1.9,2.2,2.6),chunksize=1)))
        Z=p.map(free,(9.,10.,13.4,17.,20.,30.,60.,200.),chunksize=1);c0=min(z[1][0][0] for z in Z);print('sky/speed ratio free, chi2 above best: '+' | '.join('P %g: ratio up to 1 %+.1f (%.2f), above 1 %+.1f (%.2f)'%(P,o[0][0]-c0,o[0][1],o[1][0]-c0,o[1][1]) for P,o in Z))
        for P in(10.,13.4,30.):
            B=np.array(p.map(pl,[(P,s) for s in range(54)],chunksize=2));print('planted P %.1f companion %.2f: found P %.1f (68%% %.1f to %.1f), companion %.2f (%.2f to %.2f), cost of 30 years at or above 10.6: %.0f%%'%(P,TR[P][6],*np.percentile(B[:,0],[50,16,84]),*np.percentile(B[:,1],[50,16,84]),100*np.mean(B[:,2]>=10.6)),flush=True)
    A=np.load('A1.npy');A=A[::max(1,len(A)//900)];tt=np.arange(2014.4,2033.01,.2)-2017.5;e=dict(d);e['tv']=tt;V=[]
    for a in A:r=res(a[:8],d,'dark',PR,full=True);V.append(model(a[:7],e,a[7])[1]+r[3])
    q=np.percentile(np.array(V),[16,50,84],0);csv.writer(open('curve.csv','w')).writerows([('year','low','mid','high')]+[(round(a+2017.5,2),*np.round(b,2)) for a,b in zip(tt,q.T)]);csv.writer(open('speeds.csv','w')).writerows([('year','speed','error')]+[(round(a+2017.5,3),round(b,2),round(c,2)) for a,b,c in zip(d['tv'],d['v'],d['sv'])])
    V=np.array(V);P=np.exp(A[:,0])
    for Y in(2027.2,2028.2,2029.2,2031.2):i=abs(tt+2017.5-Y).argmin();print('speed in %.1f: %.0f (68%% %.0f to %.0f); periods below 11: %.0f, above 16: %.0f'%(Y,q[1,i],q[0,i],q[2,i],np.median(V[P<11,i]),np.median(V[P>16,i])))
