"""Three-body fit of TIC 34040424: Gaia catalogue rows + TESS eclipse times and distances of the entry. usage: fit.py N"""
import sys,time;from tri import *;from scipy.optimize import least_squares
K=.29821
TP=np.array([1361.908787,2091.8955,3197.281228,3927.245053,4281.754846])+B0;TS=np.array([1372.606831,2102.885367,3187.821496,3918.109531,4272.813609])+B0
BP=np.array([.8592,.7135,.2035,.2867,.5322]);VP=np.array([6.6421,6.7062,6.8032,6.8673,6.8984]);T=np.r_[TP,TS]
#           m1    m2   m3   P       e     i     Om    w      T      Po    eo   io   Omo   wo    To     R1
X0=np.array([1.034,.343,.160,20.8571,.3395,90.67,232.2,271.58,-2.331,302.1,.17,105.,235.1,277.,-124.,1.13]);SC=np.array([.08,.02,.015,.01,.009,2.4,3.3,2.2,.1,.8,.05,.96,1.2,11,9.7,.03])
def pair(dw,sw,dT,sT,r):
    a,b=dw/sw,dT/sT;return [a,(b-r*a)/np.sqrt(1-r*r)]
wr=lambda x:(x+180)%360-180
def gaia(p):
    m1,m2,m3,P,e,i,Om,w,T_,Po,eo,io,Omo,wo,To=p[:15];M=m1+m2;S=M+m3;AU=1731.4568;plx=5.3915
    a=(M*(P/365.25)**2)**(1/3)*m2/M;A=(S*(Po/365.25)**2)**(1/3)*m3/S
    k1=2*np.pi*a/P*AU*np.sin(i*D2)/np.sqrt(1-e*e);k3=2*np.pi*A/Po*AU*np.sin(io*D2)/np.sqrt(1-eo*eo)
    return np.array([(m1-1.0342)/.082,(k1-22.761)/.217,(k3-3.880)/.268,(A*plx-.5664)/.0164,(a*plx-.2077)/.015,   # masses
     (P-20.8571)/.0076,(e-.33949)/.00934,*pair(wr(w-271.579),2.21,T_+2.3307,.1026,.961),(i-90.67)/2.43,wr(Om-232.21)/3.26,
     (Po-302.061)/.805,(eo-.1807)/.0605,*pair(wr(wo-276.43),11.18,To+124.18,9.714,.98),(io-105.0)/.96,wr(Omo-235.09)/1.20,
     (Po-302.586)/1.883,(eo-.1095)/.0631,*pair(wr(wo-293.1),33.2,To+113.77,26.9,.99311)])
def res(x,h=.05):
    if min(x[:3])<.05 or not 0<x[4]<.7 or not 0<=x[10]<.6 or not .5<x[15]<2:return np.full(41,1e3)
    tc,b,v=line(traj(x,T,h),T);R=x[15]
    return np.r_[gaia(x),(tc-T)/np.r_[np.full(5,.0004),np.full(5,.0011)],(abs(b[:5])/R-BP)/.018,(v[:5]/R-VP)/.03]
def solve(seed):
    g=np.random.default_rng(seed);z=g.normal(size=16)*.7;x=X0+z*SC;x[14]=X0[14]+(x[13]-X0[13])*Po_(x)/360
    x[5]=90+g.uniform(-2.5,2.5)
    for soft in(300,30,3,None):   # first with loose eclipse times, then tight
        f=(lambda q:np.r_[(r:=res(X0+q*SC))[:21],r[21:31]/soft,r[31:]/min(soft,3)]) if soft else (lambda q:res(X0+q*SC))
        try:r=least_squares(f,(x-X0)/SC,x_scale='jac',max_nfev=60)
        except Exception:return 1e9,x
        x=X0+r.x*SC
    return 2*r.cost,x
Po_=lambda x:x[9]
if __name__=='__main__':
    import multiprocessing as mp;t0=time.time()
    with mp.Pool(10) as po:R=sorted(po.map(solve,range(int(sys.argv[1])),chunksize=1),key=lambda r:r[0])
    print('s',round(time.time()-t0),'chi2',[round(r[0],1) for r in R[:40]]);seen=[]
    for c,x in R:
        b=line(traj(x,T),T)[1][:5];k=tuple(np.sign(b))
        if k in seen or len(seen)>4:continue
        seen.append(k);r=res(x);print('chi2 %.1f Gaia %.1f times %.1f|%.1f b %.1f v %.1f'%(c,*[(q**2).sum() for q in np.split(r,[21,26,31,36])]),'b',b.round(3));print(' ',dict(zip(NAMES,x.round(4))));np.savetxt(f'best_{len(seen)}.txt',x,fmt='%.12g')
