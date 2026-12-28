"""Radii and tilt of TIC 358108126 from both eclipse shapes; orbit shape fixed from velocities and gap"""
import sys;sys.argv=['x','g'];import numpy as np
from times import *
from scipy.optimize import least_squares
e0,w0=.5435,np.radians(102.01);g_=(np.arange(40)+.5)/40;TH=np.linspace(0,2*np.pi,61)[:-1]+.05;RR=np.sqrt(g_);X=(RR[:,None]*np.cos(TH)).ravel();Y=(RR[:,None]*np.sin(TH)).ravel();MU=np.sqrt(1-X**2-Y**2);I=1-.27*(1-MU)-.25*(1-MU)**2;I/=I.sum()
lost=lambda z,k:((X-z[:,None])**2+Y**2<k*k)@I
AS=(49.52+55.84)*P*.0197675*np.sqrt(1-e0**2)   # a sin i, Suns
def orb(dt,inc,frontA):   # sky distance / a, time in days from mid-eclipse (closest approach)
    f0=(np.pi/2 if frontA else -np.pi/2)-w0;E=2*np.arctan(np.sqrt((1-e0)/(1+e0))*np.tan(f0/2));M=E-e0*np.sin(E)+2*np.pi*dt/P;E=M.copy()
    for _ in range(40):E-=(E-e0*np.sin(E)-M)/(1-e0*np.cos(E))
    f=2*np.arctan2(np.sqrt(1+e0)*np.sin(E/2),np.sqrt(1-e0)*np.cos(E/2));r=(1-e0**2)/(1+e0*np.cos(f));return r*np.sqrt(1-np.sin(f+w0)**2*np.sin(inc)**2)
def model(D,W,p):   # sum of radii, ratio B/A, cos i, surface ratio B/A, third light, shifts
    s,k,ci,J,l3=p[:5];ra=s/(1+k);rb=s-ra;L=1+J*k*k;o=np.zeros(len(D));inc=np.arccos(ci);z=np.linspace(0,s*1.03,260);LA=lost(z/ra,rb/ra)/L*(1-l3);LB=lost(z/rb,ra/rb)*J*k*k/L*(1-l3)
    for w,A,sh in((1,MA,p[5]),(2,not MA,p[6])):   # A = star A is behind
        q=W==w
        for u in(-.02,0,.02):o[q]+=np.interp(orb((D[q]+u-sh/60)/24,inc,A),z,LA if A else LB,right=0)/3
    return 1-o
def data(rad):
    D=pd.read_csv('times_g.csv');q=D[D.aperture==rad].set_index(['which','n']);H_,V_,W_,S_=[],[],[],[]
    for e in cuts(rad):
        if (e['w'],e['n']) not in q.index or e['exp']>.1:continue
        z=q.loc[(e['w'],e['n'])]
        if z.err_min>1:continue
        H_.append(e['D']-z.late_min/60);V_.append(e['V']);W_.append(np.full(len(e['D']),e['w']));S_.append(np.full(len(e['D']),e['sg']))
    H,V,W,S=map(np.concatenate,(H_,V_,W_,S_));k=abs(H)<np.where(W==1,4.2,13.);H,V,W,S=H[k],V[k],W[k],S[k];b=np.round(H/.08).astype(int)+10000*W;u=np.unique(b)   # 5-minute bins
    return np.array([H[b==i].mean() for i in u]),np.array([np.average(V[b==i],weights=S[b==i]**-2) for i in u]),np.array([(S[b==i]**-2).sum()**-.5 for i in u]),u//10000+(u%10000>5000)
def job(a):
    global MA
    h,v,s,w,rad,MA,k0,c0,l3=a
    def f(p):return (model(h,w,np.r_[p[0],p[1],p[2],p[3],l3,p[4:]])-v)/np.hypot(s,3e-4)
    try:r=least_squares(f,[.075,k0,c0,1.,0,0],bounds=([.03,.2,0,.2,-10,-10],[.2,5,.12,5.,10,10]),x_scale=[.002,.02,.003,.02,1,1],diff_step=1e-3,max_nfev=40)
    except Exception as e:return None
    p=r.x;i=np.arccos(p[2]);A=AS/np.sin(i);C=np.linalg.pinv(r.jac.T@r.jac)*2*r.cost/len(h);sd=np.sqrt(np.diag(C));return rad,MA,k0,c0,l3,2*r.cost,len(h)-6,A*p[0]/(1+p[1]),A*p[0]*p[1]/(1+p[1]),A*p[0],A*sd[0],p[1],sd[1],np.degrees(i),p[3],p[3]*p[1]**2
if __name__=='__main__':
    from multiprocessing import Pool
    for a in(True,False):print('star 1 behind' if a else 'star 2 behind','distance / a %.3f'%((1-e0**2)/(1+e0*np.cos((np.pi/2 if a else -np.pi/2)-w0))))
    J=[]
    for rad in(1.6,2.6):d=data(rad);J+=[(*d,rad,True,k,c,l) for k in(.5,.8,1.3,2.) for c in(.005,.02) for l in((0.,) if rad==1.6 else (0.,.02))]
    print(len(J),'fits, points',len(J[0][0]),flush=True)
    with Pool(9) as p:R=[r for r in p.map(job,J,1) if r]
    for r in sorted(R,key=lambda r:(r[0],r[4],r[5])):
        print('aperture %.1f %s start %.1f %.3f third light %.2f chi2 %.0f of %d R1 %.3f R2 %.3f sum %.3f+-%.3f ratio %.3f+-%.3f tilt %.2f surface 2/1 %.3f light 2/1 %.3f'%r)
