"""Why does the 2012 speed disagree? Shining companion, one bad pass or speed, chance (planted orbits), and the speeds to expect in 2027."""
from pp import *
from two import KIN
from astropy.time import Time
def setup():
    d=load('k');d['jv']=.5;d['ja']=.001;d['zp']=.055;x=np.load('best.npy');c,x=fit(d,[x],'dark',MH['k']);d['plx']=res(x,d,'dark',MH['k'],full=True)[2][4];return d,c,x
def add(d,v=VL,e=EL):return dict(d,tv=np.r_[d['tv'],TL],v=np.r_[d['v'],v],sv=np.r_[d['sv'],e])
def ST(x):return [x]+[np.r_[x[0]+a,x[1]+b,x[2]+t,x[3:]] for a in(-.004,.004,.008) for b,t in((0,0),(-.12,.01),(-.12,-.01))]
def cost(a):
    d,x=a;pr=MH['k'];c0,x0=fit(d,ST(x),'dark',pr,nf=60);c1,x1=fit(add(d,*d.get('lam',(VL,EL))),ST(x0),'dark',pr,nf=60);return c1-c0,x1[6],np.exp(x1[0])*365.25,x1[1]
def cut(a):
    d,x,w,i=a;e=dict(d);n=len(d['y'])
    for k in d:
        if isinstance(d[k],np.ndarray) and len(d[k])==(n if w=='pass' else len(d['v'])) and (w=='pass')==(k not in('tv','v','sv')):e[k]=np.delete(d[k],i)
    return cost((e,x))
def plant(a):
    seed,d,xc=a;g=np.random.default_rng(seed);f=add(d);r=res(xc,f,'dark',MH['k'],full=True);sa,sv=np.hypot(d['s'],d['ja']),np.hypot(f['sv'],f['jv']);v=f['v']-r[1]*sv+g.normal(0,1,len(sv))*sv;e=dict(d,y=d['y']-r[0]*sa+g.normal(0,1,len(sa))*sa,v=v[:-1]);e['lam']=(v[-1],EL);return cost((e,xc))[0]
if __name__=='__main__':
    d,c0,x0=setup();pr=MH['k'];f=add(d)
    with Pool(9) as p:
        c,m,P,e=cost((d,x0));print('LAMOST point costs %.1f; joint orbit P %.2f e %.2f companion %.2f'%(c,P,e,m))
        cj,xj=fit(f,ST(x0)+[np.r_[np.log(P/365.25),e,x0[2:]]],'dark',pr,nf=100);print('-- with LAMOST, other companions against dark')
        for lab,k,W in KIN:
            cc,y=fit(f,[np.r_[xj[:6],m_,xj[7]] for m_ in(1.2,1.8,2.3,2.8)],k,pr,W);print('   %-30s %+.1f companion %.2f host %.2f ratio %.2f'%(lab,cc-cj,y[6],y[7],res(y,f,k,pr,W,full=True)[5]))
        for lab,D in(('Gaia only',d),('with LAMOST',f)):
            B=np.arange(.4,1.81,.1);Z=[];y=xj if D is f else x0
            for b in B:cc,y=fit(D,[y,x0,xj],'free',pr,b=b);Z.append(cc)
            Z=np.array(Z);print('   sky/speed ratio,',lab,' '.join('%.1f:%+.1f'%(b,z-Z.min()) for b,z in zip(B,Z)))
        a=np.array(p.map(cut,[(d,x0,'pass',i) for i in range(len(d['y']))]));b=np.array(p.map(cut,[(d,x0,'speed',i) for i in range(len(d['v']))]));print('drop one pass: cost %.1f to %.1f, companion %.2f to %.2f; drop one speed: cost %.1f to %.1f'%(a[:,0].min(),a[:,0].max(),a[:,1].min(),a[:,1].max(),b[:,0].min(),b[:,0].max()))
        for v,s in((-31.,4.4),(-28.2,6.5),(-24.,6.5),(-32.1,3.6),(-41.7,6.3)):print('   LAMOST value %.1f +- %.1f costs %.1f'%(v,s,cost((dict(d,lam=(v,s)),x0))[0]))
        q=np.array(p.map(plant,[(s,d,xj) for s in range(200)],chunksize=4));print('planted joint orbit, 200 sets: LAMOST point costs %.1f or more in %d; median %.1f'%(c,(q>=c).sum(),np.median(q)))
    A,B=np.load('gaia.npy'),np.load('lam_31.npy');r=np.random.default_rng(3);jd0=2457936.875;print('next closest approach and speeds (Gaia only | with LAMOST)')
    def peri(Z,n):return (Z[:,2]+n*np.exp(Z[:,0]))*365.25+jd0
    tt=Time('2027-03-10').jd
    for Z,l in((A,'Gaia only'),(B,'with LAMOST')):
        n=np.round((tt-peri(Z,0))/(np.exp(Z[:,0])*365.25));t=np.percentile(peri(Z,n),[16,50,84]);print('  ',l,'closest approach',[Time(u,format='jd').iso[:10] for u in t])
    rows=[]
    for day in('2027-01-15','2027-02-01','2027-02-10','2027-02-20','2027-03-01','2027-03-05','2027-03-10','2027-03-15','2027-03-20','2027-03-25','2027-04-01','2027-04-15','2027-05-15'):
        o=[]
        for Z in(A,B):
            v=[]
            for z in Z[r.integers(0,len(Z),400)]:
                g=res(z[:8],d if Z is A else f,'dark',pr,full=True)[3];e=dict(d,tv=np.array([(Time(day).jd-jd0)/365.25]));v.append(g+model(z[:7],e,z[7])[1][0])
            o.append(np.percentile(v,[50,16,84]))
        print('  ',day,'%.0f (%.0f to %.0f) | %.0f (%.0f to %.0f)'%(*o[0],*o[1]))
