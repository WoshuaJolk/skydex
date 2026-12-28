"""HD 37044: joint orbit from Gaia DR4 scan positions + Gaia speeds + the Hipparcos-Gaia mean motion (no CORAVEL).
Free: photocentre size apart from the giant's own orbit (from speeds), so the light share comes out."""
import csv,sys,numpy as np
csv.field_size_limit(10**9)
from orbit import reduce_epochs,kepler
from scipy.optimize import least_squares
AU_KMS=4.740470464
d=reduce_epochs(list(csv.DictReader(open('EA.csv'))))
V=[r for r in csv.DictReader(open('rv_2909176963869265536.csv')) if r['rv_validity_flag']=='True']
tv=np.array([2010+float(r['obs_time_rv'])/365.25 for r in V])-2017.5   # days since J2010
# file times may already be BTJD: decide by overlap with the scan times
print('scan times %.2f to %.2f, speed times %.2f to %.2f (yr from 2017.5)'%(d['t'].min(),d['t'].max(),tv.min(),tv.max()))
v=np.array([float(r['radial_velocity']) for r in V]);ev=np.array([float(r['radial_velocity_error']) for r in V])
S,C=np.sin(d['psi']),np.cos(d['psi'])
HG=np.array([-5.772,-2.413]);eHG=np.array([.027,.041]);T1,T2=1991.25-2017.5,2016.0-2017.5
def XY(t,P,e,Tp):
    E=kepler(2*np.pi*(((t-Tp)/P)%1),e);return np.cos(E)-e,np.sqrt(1-e*e)*np.sin(E),E
def model(p):
    P,e,Tp,K,w,g,i,O,q=p[:9]          # q = photocentre orbit / giant orbit
    a1=K*P*np.sqrt(1-e*e)/(2*np.pi*AU_KMS)/np.sin(i)   # AU
    return a1,q
def res(p,zp,jit,full=False,PP=None):
    P,e,Tp,K,w,g,i,O,q,plx,x0,y0,mx,my=p
    a1,_=model(p);a=a1*(plx+zp)*q
    A=a*(np.cos(w)*np.cos(O)-np.sin(w)*np.sin(O)*np.cos(i));B=a*(np.cos(w)*np.sin(O)+np.sin(w)*np.cos(O)*np.cos(i))
    F=a*(-np.sin(w)*np.cos(O)-np.cos(w)*np.sin(O)*np.cos(i));G=a*(-np.sin(w)*np.sin(O)+np.cos(w)*np.cos(O)*np.cos(i))
    X,Y,_=XY(d['t'],P,e,Tp);ra=B*X+G*Y;de=A*X+F*Y
    r1=(d['y']-(S*(x0+mx*d['t']+ra)+C*(y0+my*d['t']+de)+d['f']*plx))/np.hypot(d['s'],jit[0])
    X,Y,E=XY(tv,P,e,Tp);nu=np.arctan2(Y,X)
    r2=(v-(g+K*(np.cos(nu+w)+e*np.cos(w))))/np.hypot(ev,jit[1])
    X,Y,_=XY(np.array([T1,T2]),P,e,Tp);h=np.array([mx+(B*X[1]+G*Y[1]-B*X[0]-G*Y[0])/(T2-T1),my+(A*X[1]+F*Y[1]-A*X[0]-F*Y[0])/(T2-T1)])
    r=[r1,r2,(HG-h)/eHG]
    if PP:r.append([(P*365.25-PP[0])/PP[1]])
    return r if full else np.concatenate(r)
def fit(zp=0.,PP=None,jit=(0.,0.),fixq=None,n=40,seed=1):
    rng=np.random.default_rng(seed);best=None
    lo=[3.6,0,-60,1,-20,-50,0.02,-20,.0,.5,-50,-50,-40,-40];hi=[60,.9,60,40,20,60,3.12,20,1.6,4,50,50,40,40]
    if fixq is not None:lo[8],hi[8]=fixq-1e-6,fixq+1e-6
    for _ in range(n):
        P=rng.uniform(12,21) if not PP else PP[0]/365.25
        x=[P,rng.uniform(.05,.4),rng.uniform(-P/2,P/2),8.6,rng.uniform(-3,3),13,rng.choice([1.05,2.09]),rng.uniform(-3,3),.95 if fixq is None else fixq,2.15,0,0,-5.8,-2.4]
        try:s=least_squares(res,x,args=(zp,jit,False,PP),bounds=(lo,hi),x_scale=[1,.1,1,1,.3,1,.1,.3,.1,.1,1,1,1,1],max_nfev=300)
        except Exception as ex:continue
        if best is None or s.cost<best.cost:best=s
    return best
def show(name,s,zp,jit):
    J=s.jac;cov=np.linalg.pinv(J.T@J);e=np.sqrt(np.diag(cov));p=s.x;r=res(p,zp,jit,True)
    P,ec,Tp,K,w,g,i,O,q,plx=p[:10]
    print(f"{name}: chi2 {2*s.cost:.1f} | P {P*365.25:.0f}+-{e[0]*365.25:.0f} d e {ec:.3f}+-{e[1]:.3f} K {K:.2f}+-{e[3]:.2f} i {np.degrees(i):.1f}+-{np.degrees(e[6]):.1f} parallax {plx:.3f}+-{e[9]:.3f} photocentre/giant {q:.3f}+-{e[8]:.3f} | scan {np.sum(r[0]**2):.0f}/{len(r[0])} speed {np.sum(r[1]**2):.0f}/{len(r[1])} HG {np.sum(r[2]**2):.1f}",flush=True)
    return p,e
if __name__=='__main__':
    s=fit(n=30);r=res(s.x,0.,(0,0),True)
    print('raw scatter: scan',1.4826*np.median(np.abs(r[0])),'speed',np.std(r[1]),'median formal scan error',np.median(d['s']))
    # extra noise so that each data set has chi2 ~ N
    ja,jv=0.,0.
    for _ in range(4):
        r=res(s.x,0.,(ja,jv),True)
        sa,sv=r[0]*np.hypot(d['s'],ja),r[1]*np.hypot(ev,jv)
        f=lambda s_,x,m:[j for j in np.arange(0,1.5,.002) if np.sum(x**2/(s_**2+j**2))<=m][0]
        ja,jv=f(d['s'],sa,len(sa)-9),f(ev,sv,len(sv)-5);s=fit(jit=(ja,jv),n=6)
    print('extra noise: scan %.3f mas, speed %.3f km/s'%(ja,jv));np.savetxt('jit.txt',[ja,jv])
    show('free period',s,0.,(ja,jv))
