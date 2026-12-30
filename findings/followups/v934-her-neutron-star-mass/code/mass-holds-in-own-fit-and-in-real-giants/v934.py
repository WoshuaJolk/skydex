"""V934 Her: own joint fit of the raw Gaia passes, the Gaia speeds and the 172 ground speeds of Hinkle et al. 2019. The star's own orbit has size a1 (au); the speeds follow from it.
Free: period, e, time, two angles, tilt, a1, parallax, and a 420-day second period in the speeds. Position, motion and speed zero points are solved directly."""
import csv,numpy as np,sys
from scipy.optimize import least_squares
from orbit import reduce_epochs,kepler
csv.field_size_limit(10**9);I='4571810378118789760';KM=4.740470;ZP=.0517
def ld(i):d=reduce_epochs(list(csv.DictReader(open(f'ea/{i}.csv'))));d['ja']=0.;return d
def speeds():
    r=[(x['jd'],x['rv'],{'CfA':0,'Fair':1}.get(x['src'],2),0.) for x in csv.DictReader(open('hinkle_rv.csv'))]+[(2455197.5+float(x['obs_time_rv']),x['radial_velocity'],3,x['radial_velocity_error']) for x in csv.DictReader(open(f'rv_{I}.csv')) if x['radial_velocity'] and x['rv_validity_flag']=='True']
    a=np.array(r,float);a=a[np.isfinite(a).all(1)];return dict(t=(a[:,0]-2457936.875)/365.25,v=a[:,1],g=a[:,2].astype(int),s=a[:,3],j=np.array([1.,.6,.6,.4]))
def rvc(t,P,e,T,w,K):E=kepler(2*np.pi*((t-T)/P%1),e);nu=2*np.arctan2(np.sqrt(1+e)*np.sin(E/2),np.sqrt(1-e)*np.cos(E/2));return K*(np.cos(nu+w)+e*np.cos(w))
def sky(q,d):
    P,e,T,w,O,ci=np.exp(q[0]),*q[1:6];E=kepler(2*np.pi*((d['t']-T)/P%1),e);X,Y=np.cos(E)-e,np.sqrt(1-e*e)*np.sin(E);c,s,C,Z=np.cos(w),np.sin(w),np.cos(O),np.sin(O)
    return np.sin(d['psi'])*((c*Z+s*C*ci)*X+(-s*Z+c*C*ci)*Y)+np.cos(d['psi'])*((c*C-s*Z*ci)*X+(-s*C-c*Z*ci)*Y)
# q: lnP e T w O cos(tilt) a1 parallax | 420-day: P e T w K | Kfree factor
def parts(q,d,r,kf=1.,zp=ZP):
    o=sky(q,d)*q[6]*q[7];S,C=np.sin(d['psi']),np.cos(d['psi']);w=1/np.hypot(d['s'],d['ja']);A=np.array([S,C,S*d['t'],C*d['t']]).T*w[:,None];y=(d['y']-o-d['f']*(q[7]-zp))*w;p=np.linalg.lstsq(A,y,rcond=None)[0];r1=y-A@p
    P=np.exp(q[0]);K=2*np.pi*q[6]*np.sqrt(1-q[5]**2)/P/np.sqrt(1-q[1]**2)*KM*kf;v=r['v']-rvc(r['t'],P,q[1],q[2],q[3],K)-rvc(r['t'],q[8],q[9],q[10],q[11],q[12]);wv=1/np.hypot(r['s'],r['j'][r['g']]);z=np.zeros(4)
    for k in range(4):
        m=r['g']==k
        if m.any():z[k]=np.sum(wv[m]**2*v[m])/np.sum(wv[m]**2)
    return r1,(v-z[r['g']])*wv,p,K,z
LO=np.array([np.log(7),0,-99,-99,-99,-.99999,.1,.3,1.,0,-99,-99,0]);HI=np.array([np.log(25),.9,99,99,99,.99999,30,5,1.3,.9,99,99,3]);SC=[.02,.03,.1,.1,.1,.005,.1,.03,.002,.05,.05,.2,.1]
def fit(q,d,r,nf=60,kf=1.,zp=ZP,fix=None):
    def f(x):a=parts(x,d,r,kf,zp);return np.r_[a[0],a[1]]
    z=least_squares(f,np.clip(q,LO+1e-7,HI-1e-7),bounds=(LO,HI),x_scale=SC,max_nfev=nf);return 2*z.cost,z.x
def noise(q,d,r,sky_=True):
    if sky_:
        for j in np.r_[0,np.geomspace(.003,3,160)]:
            d['ja']=j
            if (parts(q,d,r)[0]**2).sum()<=len(d['y'])-9:break
    for k in range(4):
        m=r['g']==k
        for j in np.geomspace(.02,3,120):
            r['j'][k]=j
            if m.any() and (parts(q,d,r)[1][m]**2).sum()<=m.sum()-2:break
def m2(a1,P,M1):       # dark companion
    f=a1**3/P**2;m=1.5
    for _ in range(60):m=(f*(M1+m)**2)**(1/3)
    return m
def st(rng):return [np.log(12.02),.354,-2.244+0*rng.random(),np.radians(50.7),rng.uniform(0,6.28),rng.choice([-1,1])*rng.uniform(.95,.995),3.8,1.8,420.17/365.25,.33,(2457894.-2457936.875)/365.25,np.radians(237),.634]
def solve(d,r,n=8,seed=0):
    g=np.random.default_rng(seed);b=min((fit(st(g),d,r,40) for _ in range(n)),key=lambda z:z[0])
    for _ in range(3):noise(b[1],d,r);b=fit(b[1],d,r)
    return b
if __name__=='__main__':
    d=ld(I);r=speeds();print('passes',len(d['y']),'speeds',len(r['v']),np.bincount(r['g']),'median error %.3f mas'%np.median(d['s']));d['ja']=.15;c,q=solve(d,r,12);a=parts(q,d,r)
    k=abs(a[0])<5;print('passes beyond 5 errors',(~k).sum())
    for n in('t','psi','y','s','f'):d[n]=d[n][k]
    c,q=solve(d,r,4);a=parts(q,d,r);P=np.exp(q[0]);print('chi2 %.1f extra noise %.3f mas, speeds %s | P %.0f d e %.3f tilt %.2f a1 %.3f au = %.3f mas parallax (true) %.3f (%.0f pc) K %.2f | companion at 1.4 1.6 1.8: %.3f %.3f %.3f'%(c,d['ja'],np.round(r['j'],2),P*365.25,q[1],np.degrees(np.arccos(abs(q[5]))),q[6],q[6]*q[7],q[7],1000/q[7],a[3],*[m2(q[6],P,m) for m in(1.4,1.6,1.8)]))
    np.save('q.npy',q)
