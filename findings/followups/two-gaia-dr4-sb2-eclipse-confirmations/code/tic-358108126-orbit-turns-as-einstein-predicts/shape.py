"""Radii and tilt of TIC 358108126 from both eclipse shapes; orbit shape fixed from velocities and gap"""
import sys;sys.argv=['x','d'];import numpy as np
from times import *
from scipy.optimize import least_squares
e0,w0=.4243,np.radians(31.29);g_=(np.arange(40)+.5)/40;TH=np.linspace(0,2*np.pi,61)[:-1]+.05;RR=np.sqrt(g_);X=(RR[:,None]*np.cos(TH)).ravel();Y=(RR[:,None]*np.sin(TH)).ravel();MU=np.sqrt(1-X**2-Y**2);I=1-.27*(1-MU)-.25*(1-MU)**2;I/=I.sum()
lost=lambda z,k:((X-z[:,None])**2+Y**2<k*k)@I
AS=(67.68+67.21)*P*.0197675*np.sqrt(1-e0**2)   # a sin i, Suns
def orb(dt,inc,frontA):   # sky distance / a, time in days from mid-eclipse (closest approach)
    f0=(np.pi/2 if frontA else -np.pi/2)-w0;E=2*np.arctan(np.sqrt((1-e0)/(1+e0))*np.tan(f0/2));M=E-e0*np.sin(E)+2*np.pi*dt/P;E=M.copy()
    for _ in range(40):E-=(E-e0*np.sin(E)-M)/(1-e0*np.cos(E))
    f=2*np.arctan2(np.sqrt(1+e0)*np.sin(E/2),np.sqrt(1-e0)*np.cos(E/2));r=(1-e0**2)/(1+e0*np.cos(f));return r*np.sqrt(1-np.sin(f+w0)**2*np.sin(inc)**2)
def model(D,W,p):   # sum of radii, ratio B/A, cos i, surface ratio B/A, third light, shifts
    s,k,ci,J,l3=p[:5];ra=s/(1+k);rb=s-ra;L=1+J*k*k;o=np.zeros(len(D));inc=np.arccos(ci);z=np.linspace(0,s*1.03,150);LA=lost(z/ra,rb/ra)/L*(1-l3);LB=lost(z/rb,ra/rb)*J*k*k/L*(1-l3)
    for w,A,sh in((1,MA,p[5]),(2,not MA,p[6])):   # A = star A is behind
        q=W==w
        for u in(-.02,0,.02):o[q]+=np.interp(orb((D[q]+u-sh/60)/24,inc,A),z,LA if A else LB,right=0)/3
    return 1-o
def data(rad):
    D=pd.read_csv('times_d.csv');q=D[D.aperture==rad].set_index(['which','n']);H_,V_,W_,S_=[],[],[],[]
    for e in cuts(rad):
        if (e['w'],e['n']) not in q.index or e['exp']>.1:continue
        z=q.loc[(e['w'],e['n'])]
        if z.err_min>1:continue
        H_.append(e['D']-z.late_min/60);V_.append(e['V']);W_.append(np.full(len(e['D']),e['w']));S_.append(np.full(len(e['D']),e['sg']))
    H,V,W,S=map(np.concatenate,(H_,V_,W_,S_));k=abs(H)<3.2;H,V,W,S=H[k],V[k],W[k],S[k];b=np.round(H/.08).astype(int)+1000*W;u=np.unique(b)   # 5-minute bins
    return np.array([H[b==i].mean() for i in u]),np.array([np.average(V[b==i],weights=S[b==i]**-2) for i in u]),np.array([(S[b==i]**-2).sum()**-.5 for i in u]),u//1000+(u%1000>500)
def job(a):
    global MA
    h,v,s,w,rad,MA,kf,l3=a;b=None
    for c in(.02,.045):
        r=least_squares(lambda p:(model(h,w,np.r_[p[0],kf,p[1:3],l3,p[3:]])-v)/np.hypot(s,3e-4),[.085,c,1.,0,0],bounds=([.04,0,.3,-10,-10],[.2,.12,3.,10,10]),x_scale=[.005,.005,.05,1,1],diff_step=1e-3,max_nfev=25)
        if b is None or r.cost<b.cost:b=r
    p=b.x;i=np.arccos(p[1]);A=AS/np.sin(i);return rad,MA,kf,l3,2*b.cost,len(h)-5,A*p[0]/(1+kf),A*p[0]*kf/(1+kf),A*p[0],np.degrees(i),p[2],p[2]*kf**2
if __name__=='__main__':
    from multiprocessing import Pool
    for a in(True,False):print('A behind' if a else 'B behind','distance at mid eclipse / a %.3f'%((1-e0**2)/(1+e0*np.cos((np.pi/2 if a else -np.pi/2)-w0))))
    J=[]
    for rad in(1.6,2.6):
        d=data(rad);J+=[(*d,rad,True,k,0.) for k in(.75,.85,.92,1.,1.08,1.16,1.3)]+([(*d,rad,False,1.,0.),(*d,rad,True,1.,.05)] if rad==2.6 else [])
    print(len(J),'fits, points',len(J[0][0]),flush=True)
    with Pool(9) as p:
        for r in p.imap(job,J):print('aperture %.1f A behind at main %s ratio B/A %.2f third light %.2f chi2 %.0f of %d radii %.3f %.3f sum %.3f tilt %.2f surface ratio %.3f light ratio %.3f'%r,flush=True)
