"""Test of the bend on real stars. From the Gaia passes alone (no speeds) fit the orbit and the light share F of the companion; compare with F known from the speeds (Gaia nss_masses).
Then planted copies of our star with known light."""
from bend import *
from orbit import reduce_epochs
import csv
csv.field_size_limit(10**9)
R=[r for r in csv.DictReader(open('real.csv'))]
def ld(i):d=reduce_epochs(list(csv.DictReader(open(f'ea/{i}.csv'))));d=dict(d,tv=np.zeros(1),v=np.zeros(1),sv=np.ones(1),zp=0.,ja=0.,jv=0.);return d
L1=np.r_[LO[:6],.05];H1=np.r_[HI[:6],8.];SX=[.005,.02,.05,.05,.03,.01,.05]
def rr(q,d,m1,plx,F,s,out=False):
    o1=model(q,d,m1)[0]*plx;u=-o1*(q[6]+m1)/q[6];w=1/np.hypot(d['s'],d['ja']);S,C=np.sin(d['psi']),np.cos(d['psi']);A=np.array([S,C,S*d['t'],C*d['t'],d['f']]).T*w[:,None];y=(d['y']-o1-place(u,F,s))*w;r=y-A@np.linalg.lstsq(A,y,rcond=None)[0];return (r,u) if out else r
def ft(q,d,m1,plx,F,s,nf=60):r=least_squares(rr,np.clip(q,L1+1e-6,H1-1e-6),bounds=(L1,H1),x_scale=SX,args=(d,m1,plx,F,s),max_nfev=nf);return 2*r.cost,r.x
Fs=np.array([0,.01,.02,.03,.045,.06,.08,.1,.13,.16,.2,.25,.3,.36])
def scan(q,d,m1,plx,s):
    c=[];a=q
    for F in Fs:
        b=np.array(a);z=min((ft(np.r_[a[:6],a[6]*k],d,m1,plx,F,s,40) for k in(1.,1.12)),key=lambda v:v[0]);c.append(z[0]);a=z[1]
    c=np.array(c);f=np.linspace(0,.36,1441);y=np.interp(f,Fs,c) if 0 else __import__('scipy.interpolate',fromlist=['x']).PchipInterpolator(Fs,c)(f);k=y.argmin();ok=f[y<y.min()+1];return f[k],ok.min(),ok.max(),c[0]-y.min(),y.min()
def star(a):
    r,seed=a;d=ld(r['id']);m1=float(r['m1']);P=float(r['P'])/365.25;g=np.random.default_rng(seed);k=[]
    for _ in range(14):k.append(ft([np.log(P),float(r['e']),g.uniform(-.5,.5)*P,g.uniform(0,6.28),g.uniform(0,6.28),g.uniform(-.8,.8),float(r['m2'])],d,m1,float(r['plx']),0.,45.,40))
    return min(k,key=lambda v:v[0])
def noise(q,d,m1,plx):
    for j in np.r_[0,np.geomspace(.003,3,150)]:
        d['ja']=j
        if (rr(q,d,m1,plx,0.,45.)**2).sum()<=len(d['y'])-12:break
def one(a):
    q,r,s=a;d=ld(r['id']);m1=float(r['m1']);plx=float(r['plx']);F0=max(float(r['fluxratio']),0);F0=F0/(1+F0);b=min((ft(np.r_[q[:6],q[6]*k],d,m1,plx,F0,45.) for k in(1.,1.2)),key=lambda v:v[0]);r_=rr(b[1],d,m1,plx,F0,45.)
    for j in np.r_[0,np.geomspace(.003,3,150)]:      # extra noise set at the known light
        d['ja']=j
        if (rr(b[1],d,m1,plx,F0,45.)**2).sum()<=len(d['y'])-12:break
    u=rr(b[1],d,m1,plx,F0,45.,True)[1];return *scan(q,d,m1,plx,s),d['ja'],np.sqrt(np.mean(u*u)),abs(u).max(),len(d['y'])
def pl(a):
    z,d,F,seed,s=a;q=z[:7];o1=model(q,d,z[7])[0]*z[8];u=-o1*(q[6]+z[7])/q[6];g=np.random.default_rng(seed);e=dict(d);e['y']=o1+place(u,F,s)+g.normal(0,1,len(u))*np.hypot(d['s'],d['ja']);e['ja']=d['ja'];return scan(q,e,z[7],z[8],45.)[:4]
if __name__=='__main__':
    with Pool(9) as p:
        B=p.map(star,[(r,s) for r in R for s in(1,2,3)],chunksize=1);B=[min(B[3*i:3*i+3],key=lambda v:v[0]) for i in range(len(R))]
        for s in(45.,52.,60.):
            O=p.map(one,[(b[1],r,s) for b,r in zip(B,R)],chunksize=1);print('image width',s)
            q=[o[0]/(float(r['fluxratio'])/(1+float(r['fluxratio']))) for r,o in zip(R,O) if r['kind']=='light'];print('  shining stars: found / known, median %.2f, 16-84%% %.2f to %.2f'%(np.median(q),*np.percentile(q,[16,84])))
            for r,o in zip(R,O):
                F=[max(float(r[k]),0)/(1+max(float(r[k]),0)) for k in('fluxratio','low','high')];print('  %-20s %-5s known %.3f (%.3f-%.3f) | from the bend %.3f (%.3f-%.3f), no light costs %.1f | extra noise %.3f, distance rms %.0f max %.0f mas, passes %d'%(r['id'],r['kind'],*F,*o[:4],*o[5:]),flush=True)
