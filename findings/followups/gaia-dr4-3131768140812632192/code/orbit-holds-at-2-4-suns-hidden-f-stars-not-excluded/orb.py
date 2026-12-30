"""Orbit with and without the 2012 LAMOST speed (measured again, on the Gaia scale): best fits, light ratio, kinds of companion, all orbits that fit"""
from fit1 import *
V12=(46.6,2.4);T12=2012.152-2017.5
LL,HH=LO.copy(),HI.copy();LL[0]=np.log(3);HH[0]=np.log(60);HH[6]=12
def dat(a,zp=None,v=V12):
    d=getd();d['plx']=.5977;d['ja'],d['jv']=.0,.35
    if zp is not None:d['zp']=zp
    if a:d['tv']=np.r_[d['tv'],T12];d['v']=np.r_[d['v'],v[0]];d['sv']=np.r_[d['sv'],v[1]]
    return d
def job(a):
    lab,d,k,W,b,P,pr,seeds,ms=a;l,h=LL.copy(),HH.copy();B=None
    if P:l[0],h[0]=np.log(P)-1e-5,np.log(P)+1e-5
    for s in seeds:
        for m in ms or [s[6]]:
            q=np.r_[s[:6],m,s[7]];r=least_squares(res,np.clip(q,l+1e-6,h-1e-6),bounds=(l,h),x_scale=[.05,.05,.2,.2,.1,.05,.1,.1],args=(d,k,pr,W,b),max_nfev=40)
            if B is None or 2*r.cost<B[0]:B=(2*r.cost,r.x)
    f=res(B[1],d,k,pr,W,b,full=True);return lab,B[0],B[1],f[4],f[5],f[1][-1],f[2][4]
if __name__=='__main__':
    x=np.load('best.npy');S=[x]+starts(3);J=[]
    for a in(0,1):
        d=dat(a);J.append(('%d dark'%a,d,'dark',.6,None,None,PR,[x]+starts(10),None))
        J+=[('%d ratio %.1f'%(a,b),d,'free',.6,b,None,PR,S,None) for b in(.6,.7,.8,.9,1.,1.1,1.2,1.3,1.4)]
        J+=[('%d period %.1f'%(a,P),d,'dark',.6,None,P,PR,S,None) for P in(5.5,6,6.5,7,7.5,8,9,10)]
        J+=[('%d %s'%(a,n),d,k,W,None,None,PR,[x],(1.9,2.2,2.6,3.)) for n,k,W in(('two equal normal','pair',.6),('three equal normal','three',.6),('normal+0.6 WD','wdms',.6),('normal+1.0 WD','wdms',1.),('normal+1.3 dark','wdms',1.3))]
    J+=[('1 dark, parallax shift .050',dat(1,.05),'dark',.6,None,None,PR,S,None),('1 dark, no shift',dat(1,0.),'dark',.6,None,None,PR,S,None),('1 dark, star 1.05',dat(1),'dark',.6,None,None,(1.05,.01),S,None),('1 dark, star 1.45',dat(1),'dark',.6,None,None,(1.45,.01),S,None),('1 dark, entry speed 44.42+-4.42',dat(1,None,(44.42,4.42)),'dark',.6,None,None,PR,S,None)]
    with Pool(8) as p:
        c0={}
        for lab,c,y,K,b,r12,pl in p.imap(job,J,chunksize=1):
            c0.setdefault(lab[0],c);print('%-32s chi2 %6.1f %+6.1f | P %.2f e %.2f tilt %.0f K %.1f companion %.2f star %.2f ratio %.2f last speed off %+.1f sigma'%(lab,c,c-c0[lab[0]],np.exp(y[0]),y[1],np.degrees(np.arccos(y[5])),K,y[6],y[7],b,r12),flush=True)
