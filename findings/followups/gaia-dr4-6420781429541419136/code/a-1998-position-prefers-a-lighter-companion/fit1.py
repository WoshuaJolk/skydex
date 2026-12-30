"""Joint orbit of 6420781429541419136 from the raw Gaia passes and speeds, companion dark or free light ratio; period scan"""
from lit import *
from multiprocessing import Pool
import warnings,sys;warnings.filterwarnings('ignore')
ID['s']='6420781429541419136';AG['s']=.15;G['s']=12.600;P0['s']=12.;jf.S['s']=(ID['s'],1.,.1,12.);PR=(1.25,.07)
def starts(n,P=None):r=np.random.default_rng(2);return [[np.log(P or r.uniform(6,25)),r.uniform(.02,.5),r.uniform(-.5,.5)*12,r.uniform(0,6.28),r.uniform(0,6.28),r.uniform(-.4,.4),2.,1.25] for _ in range(n)]
def fitl(d,st,kind='dark',b=None,P=None,W=.6,nf=60):
    l,h=LO.copy(),HI.copy()
    if P:l[0]=np.log(P)-1e-5;h[0]=np.log(P)+1e-5
    B=None
    for q in st:
        r=least_squares(res,np.clip(q,l+1e-6,h-1e-6),bounds=(l,h),x_scale=[.05,.05,.2,.2,.1,.05,.1,.1],args=(d,kind,PR,W,b),max_nfev=nf)
        if B is None or 2*r.cost<B[0]:B=(2*r.cost,r.x)
    return B
def one(a):return fitl(*a)
def getd():d=jf.load('s');d['k']='s';d['zp']=.055;d['jv']=0.;d['ja']=0.;return d
if __name__=='__main__':
    d=getd();print('passes',len(d['y']),'speeds',len(d['v']),'zp',d['zp'],'median errors %.4f mas %.1f km/s'%(np.median(d['s']),np.median(d['sv'])))
    with Pool(9) as p:
        o=min(p.map(one,[(d,[s]) for s in starts(54)],chunksize=2),key=lambda x:x[0]);x=o[1];r=res(x,d,'dark',PR,full=True);d['plx']=r[2][4]
        print('dark: chi2 %.1f passes %.1f speeds %.1f | P %.2f y e %.3f tilt %.1f K %.2f companion %.2f plx %.4f g %.2f'%(o[0],(r[0]**2).sum(),(r[1]**2).sum(),np.exp(x[0]),x[1],np.degrees(np.arccos(x[5])),r[4],x[6],r[2][4],r[3]))
        print('speed residuals beyond 2.5 sigma',[(round(float(d['tv'][i]+2017.5),2),round(float(d['v'][i]),1),round(float(r[1][i]),1)) for i in np.where(abs(r[1])>2.5)[0]])
        J=[];Ps=(6,7,8,9,10,11,12,13.35,15,18,22,30,45)
        for P in Ps:J.append((d,[x]+starts(5,P),'dark',None,P))
        for P,z in zip(Ps,p.map(one,J,chunksize=1)):y=z[1];print('  P %5.1f chi2 %+.1f e %.2f K %.1f companion %.2f tilt %.0f'%(P,z[0]-o[0],y[1],res(y,d,'dark',PR,full=True)[4],y[6],np.degrees(np.arccos(y[5]))))
        Bs=(.5,.6,.7,.8,.9,1.,1.1,1.2,1.3,1.5)
        for b,z in zip(Bs,p.map(one,[(d,[x]+starts(5),'free',b) for b in Bs],chunksize=1)):y=z[1];print('  sky/speed ratio %.1f chi2 %+.1f P %.1f companion %.2f K %.1f'%(b,z[0]-o[0],np.exp(y[0]),y[6],res(y,d,'free',PR,b=b,full=True)[4]))
        for lab,k,W in(('two equal normal','pair',0),('three equal','three',0),('one normal','single',0),('normal+.6 WD','wdms',.6),('normal+1.0 WD','wdms',1.)):
            z=min(p.map(one,[(d,[s[:6]+[m,1.25]],k,None,None,W) for m in(.6,.9,1.2,1.5,1.8,2.1) for s in [list(x)]+starts(2)],chunksize=1),key=lambda v:v[0]);y=z[1];rr=res(y,d,k,PR,W,full=True);print('  %-18s chi2 %+.1f P %.1f companion %.2f star %.2f ratio %.2f'%(lab,z[0]-o[0],np.exp(y[0]),y[6],y[7],rr[5]))
    np.save('best.npy',x)
