# is it an eclipse (sharp, one place) or a smooth wave? more harmonics, folded profile, trapezoid against smooth shapes
from asas import *
from scipy.optimize import minimize
def harm(t,N): return np.array([h(2*np.pi*n*t/P) for n in range(3,N+1) for h in(np.cos,np.sin)]).T.reshape(len(t),-1)
def res(A,f,s): W=A/s[:,None]; Q=np.linalg.qr(W)[0]; y=f/s; return y-Q@(Q.T@y),Q
def trap(t,Tm,w,ing): x=abs((t-Tm)/P-np.round((t-Tm)/P))*P; return np.clip((w/2+ing/2-x)/ing,0,1)
if __name__=='__main__':
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; fig,ax=plt.subplots(2,1,figsize=(13,10)); csvo=[]
    for q,band in enumerate(('g','V')):
        t,f,e,c=data(band); A,s,k,p=clean(t,f,e,c); t,f=t[k],f[k]
        print(band,'points',len(t))
        for N in(2,3,4,5,6,8):
            B=np.c_[A,harm(t,N)] if N>2 else A; y,Q=res(B,f,s); c0=(y@y); o=scan(t,f,s,B,[.75],D*.9)[0]; ph=np.arange(0,1,.01); S=scan(t,f,s,B,ph,D*.9); far=np.minimum(abs(ph-.75),abs(ph-.25))>.06; z=S[:,0]/S[:,1]; print('  waves up to %d per orbit: chi2 %.1f; eclipse %.2f+-%.2f %% (z %.1f); elsewhere z rms %.2f, max %.1f'%(N,c0,100*o[0],100*o[1],o[0]/o[1],z[far].std(),z[far].max()))
        # eclipse model, time and width free
        def c2(x):
            Tm,w=Ta+.75*P+x[0]/1440,x[1]/1440
            if not(8<x[1]<70 and abs(x[0])<30): return 1e9
            b=trap(t,Tm,w,8/1440)/s; b=b-Q2@(Q2.T@b); return c00-(b@y2)**2/(b@b)
        y2,Q2=res(A,f,s); c00=y2@y2; G=np.array([[c2((a,w)) for w in range(10,66,4)] for a in range(-24,28,4)]); i,j=np.unravel_index(G.argmin(),G.shape); ok=np.argwhere(G<G.min()+2.3); print('  eclipse alone: best chi2 %.1f (gain %.1f, 3 numbers) shift %d min, width %d min; within 68%%: shift %d to %d, width %d to %d'%(G.min(),c00-G.min(),-24+4*i,10+4*j,-24+4*ok[:,0].min(),-24+4*ok[:,0].max(),10+4*ok[:,1].min(),10+4*ok[:,1].max()))
        # folded profile with the waves fitted outside the window
        x=((t-Ta)/P)%1; out=abs(x-.75)>.05; pp=np.linalg.lstsq(A[out]/s[out,None],f[out]/s[out],rcond=None)[0]; r=f-A@pp
        E_=np.r_[np.arange(0,.65,.05),np.arange(.65,.851,.0125),np.arange(.9,1.01,.05)]; mid=(E_[1:]+E_[:-1])/2; w=1/s**2; m=np.array([((r*w)[(x>=a)&(x<b)]).sum()/w[(x>=a)&(x<b)].sum() for a,b in zip(E_[:-1],E_[1:])]); er=np.array([w[(x>=a)&(x<b)].sum()**-.5 for a,b in zip(E_[:-1],E_[1:])]); ax[q].errorbar(mid,100*m,100*er,fmt='o'); ax[q].axvspan(.75-D/2/P,.75+D/2/P,alpha=.2); ax[q].set_title(band); csvo+=[(band,round(a,5),round(100*b,3),round(100*d,3)) for a,b,d in zip(mid,m,er)]
    csv.writer(open('profile.csv','w')).writerows([('band','phase','brightness_percent','error_percent')]+csvo); plt.savefig('/tmp/claude-1000/-home-avi--t3-scratch-2026-12-24-read-https-skydex-org-audit-e7568ea4/ae9858aa-33ef-4cbb-abfe-ab16e7ed62ad/scratchpad/c.png',dpi=55)
