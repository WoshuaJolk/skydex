"""The same yearly eclipse depths in ASAS-SN g for steady eclipsing stars of the entry's list"""
import numpy as np,pandas as pd,sys,os,warnings;warnings.filterwarnings('ignore')
from multiprocessing import Pool
def des(t,P,t0,W,g):
    f=((t-t0)/P+.5)%1-.5;w=2*np.pi*f;tr=lambda f:np.clip(1-abs(f)/W,0,1)**1.3
    return np.column_stack([(g==i)*1. for i in range(g.max()+1)]+[np.cos(w),np.sin(w),np.cos(2*w),np.sin(2*w),tr(f),tr((f%1)-.5)])
def fit(t,y,P,t0,W,g,clip=4):
    A=des(t,P,t0,W,g);k=np.ones(len(t),bool)
    for _ in range(6):
        c=np.linalg.lstsq(A[k],y[k],rcond=None)[0];r=y-A@c;s=1.48*np.median(abs(r[k]));k=abs(r)<clip*s
    return c,np.sqrt(np.diag(np.linalg.pinv(A[k].T@A[k])))*r[k].std()
def star(a):
    nm,f,P0=a
    try:
        n=pd.read_csv(f);n=n[(n.quality==0)&(n.detected==1)&(n.mag_err<.05)&(n.band=='g')].copy();n['y']=n.mag-n.groupby('camera').mag.transform('median')
        if len(n)<1200:return nm,None,'few points'
        t=n.bjd.values;y=n.y.values;m=2459800.
        # period: smallest spread in phase bins
        dp=P0*P0/3000*.02;ps=P0+np.arange(-400,401)*dp;best=None
        def sp(p):
            b=(((t-m)/p)%1*60).astype(int);c=np.bincount(b,minlength=60);u=np.bincount(b,y,60)/np.maximum(c,1);return ((y-u[b])**2).sum()
        S=[sp(p) for p in ps];P=ps[int(np.argmin(S))];b=(((t-m)/P)%1*60).astype(int);u=np.array([np.median(y[b==i]) if (b==i).any() else -9 for i in range(60)]);t0=m+P*(u.argmax()+.5)/60
        g=pd.factorize(n.camera)[0];o=[]
        for W in(.03,.045,.06,.075,.09,.11,.14):
            for d in np.linspace(-.02,.02,9):
                c=np.linalg.lstsq(des(t,P,t0+d*P,W,g),y,rcond=None);r=y-des(t,P,t0+d*P,W,g)@c[0];o.append((np.abs(r).sum(),W,d))
        _,W,d=min(o);t0+=d*P;yy=2000+(t-2451544.5)/365.25;R=[]
        for a in range(2018,2027):
            q=(yy>=a)&(yy<a+1);f=((t[q]-t0)/P+.5)%1-.5
            if q.sum()<100 or (abs(f)<W*.6).sum()<8:continue
            c,e=fit(t[q],y[q],P,t0,W,pd.factorize(g[q])[0]);R.append((yy[q].mean(),c[-2],e[-2]))
        x=np.array(R);D=np.average(x[:,1],weights=x[:,2]**-2.);A=np.c_[np.ones(len(x)),x[:,0]-2022];e=np.hypot(x[:,2],.01*D);c=np.linalg.lstsq(A/e[:,None],x[:,1]/e,rcond=None)[0];C=np.sqrt(np.diag(np.linalg.inv((A/e[:,None]).T@(A/e[:,None]))));chi=(((x[:,1]-A@c)/e)**2).sum();s=max(1,(chi/max(len(x)-2,1))**.5)
        return nm,(c[0],100*c[1]/c[0],100*C[1]*s/c[0],len(x),W,P,t0),np.round(x[:,1],3).tolist()
    except Exception as E:return nm,None,repr(E)[:80]
if __name__=='__main__':
    L=[('V344 Cen','asassn.csv',1.891924)]+[(l.split(',')[0],'ctl/'+l.split(',')[0].replace(' ','_')+'.csv',float(l.split(',')[2])) for l in open('ctl3.txt') if os.path.exists('ctl/'+l.split(',')[0].replace(' ','_')+'.csv')]
    with Pool(8) as p:R=p.map(star,L)
    z=[]
    for n,r,x in R:
        if r is None:print(n,x);continue
        print('%-10s depth %.3f trend %+.2f +- %.2f %% per year, %d years, half width %.3f, P %.6f'%(n,*r[:6]),x)
        if n!='V344 Cen' and r[2]<1.5 and r[3]>=6:z.append(r[1])
    z=np.array(z);print('controls with error under 1.5%% per year: %d, median %+.2f, scatter %.2f (robust %.2f), range %+.2f to %+.2f'%(len(z),np.median(z),z.std(),1.48*np.median(abs(z-np.median(z))),z.min(),z.max()))
