"""Depth of the eclipse of V344 Cen above the smooth wave, survey by survey and year by year"""
from load import *
from scipy.optimize import minimize_scalar
T=data();Y=lambda b:2000+(b-2451544.5)/365.25;H=2.0
def base(t,P,t0):
    f=((t-t0)/P+.5)%1-.5;w=2*np.pi*f;return f,np.column_stack([np.cos(w),np.sin(w),np.cos(2*w),np.sin(2*w)])
W=.075
tri=lambda f:np.clip(1-np.abs(f)/W,0,1)**1.3
def fit(t,y,P,t0,groups=None,clip=4,sin=False):
    f,B=base(t,P,t0);g=np.zeros(len(t),int) if groups is None else pd.factorize(groups)[0]
    A=np.column_stack([(g==i)*1. for i in range(g.max()+1)]+[B,tri(f),tri(((f+1)%1)-.5)]);k=np.ones(len(t),bool)
    for _ in range(6):
        c=np.linalg.lstsq(A[k],y[k],rcond=None)[0];r=y-A@c;s=1.48*np.median(abs(r[k]));k=abs(r)<clip*s
    C=np.linalg.pinv(A[k].T@A[k])*s*s;e=np.sqrt(np.diag(C));return dict(D=c[-2],eD=e[-2],D2=c[-1],eD2=e[-1],ell=-c[-4],eell=e[-4],s=s,n=k.sum(),chi=((r[k])**2).sum())
if __name__=='__main__':
    n=pd.read_csv('asassn.csv');n=n[(n.quality==0)&(n.detected==1)&(n.mag_err<.05)].copy();n['t']=n.bjd
    G=n[n.band=='g'];V=n[n.band=='V']
    # time of mid-eclipse for each data set with P=1.89191
    P=1.89191;ref=2458601.49;ph={}
    for k,(t,y) in {**{k:T[k][:2] for k in('TESS 11','TESS 64','TESS 100','ASAS-3 V','Gaia g','plates')},'ASAS-SN g':(G.t.values,(G.mag-G.groupby('camera').mag.transform('median')).values),'ASAS-SN V':(V.t.values,(V.mag-V.groupby('camera').mag.transform('median')).values)}.items():
        q=abs(y)<(1.5 if k=='plates' else .3);t,y=t[q],y[q];m=np.median(t);t1=ref+P*np.round((m-ref)/P);s=np.linspace(-.12,.12,97) if k!='plates' else np.linspace(-.5,.5,201)
        x=[fit(t,y,P,t1+d,clip=50)['chi'] for d in s];i=int(np.argmin(x));dl=(min(x)/len(t));w=np.flatnonzero(np.array(x)<min(x)+dl*1);ph[k]=(t1+s[i],(s[w[-1]]-s[w[0]])/2+.0012,round((t1-ref)/P));print('%-10s year %.1f mid-eclipse %.4f +- %.4f cycle %d'%(k,Y(m),*ph[k]))
    K=[k for k in ph if k!='plates'];x=np.array([ph[k][2] for k in K]);y=np.array([ph[k][0] for k in K]);e=np.array([max(ph[k][1],.002) for k in K]);A=np.c_[np.ones(len(x)),x]/e[:,None];c=np.linalg.lstsq(A,y/e,rcond=None)[0];C=np.sqrt(np.diag(np.linalg.inv(A.T@A)));P,t0=c[1],c[0];print('modern clock: P %.6f +- %.6f, t0 %.4f; misfit in days:'%(P,C[1],t0),dict(zip(K,np.round(y-c[0]-c[1]*x,4))),'chi2 %.1f'%(((y-c[0]-c[1]*x)/e)**2).sum())
    d=ph['plates'][0]-t0;print('plates: offset from the modern clock %.3f d (phase %.3f)'%(((d/P+.5)%1-.5)*P,((d/P+.5)%1-.5)))
    out=[]
    def show(nm,r,yr):
        q=r['D']/r['ell'];eq=abs(q)*np.hypot(r['eD']/r['D'],r['eell']/r['ell']);out.append((nm,yr,r['D'],r['eD'],r['D2'],r['eD2'],r['ell'],r['eell']));print('%-16s %.1f main %.4f(%.0f) second %.4f(%.0f) wave %.4f(%.0f) main/wave %.2f +- %.2f, scatter %.3f n %d'%(nm,yr,r['D'],1e4*r['eD'],r['D2'],1e4*r['eD2'],r['ell'],1e4*r['eell'],q,eq,r['s'],r['n']))
    for k in('TESS 11','TESS 64','TESS 100'):
        t,y,_=T[k];q=abs(t-np.median(t))<99;show(k,fit(t,y,P,t0,groups=(t>np.median(t)).astype(int)),Y(t.mean()))
    t,y,_=T['ASAS-3 V'];fl=pd.read_csv('v344_cen_asas3.csv').field.values
    show('ASAS-3 all',fit(t,y,P,t0,groups=fl),Y(t.mean()))
    for a,b in((2000,2003),(2003,2006),(2006,2010)):
        q=(Y(t)>=a)&(Y(t)<b);show('ASAS-3',fit(t[q],y[q],P,t0,groups=fl[q]),Y(t[q].mean()))
    t,y,_=T['Gaia g'];show('Gaia g',fit(t,y,P,t0),Y(t.mean()))
    show('ASAS-SN V',fit(V.t.values,V.mag.values,P,t0,groups=V.camera.values),Y(V.t.mean()))
    yy=Y(G.t)
    for a in np.arange(2018.0,2026.9,1.):
        q=((yy>=a)&(yy<a+1)).values
        if q.sum()>60:show('ASAS-SN g',fit(G.t.values[q],G.mag.values[q],P,t0,groups=G.camera.values[q]),yy[q].mean())
    x=np.array([o[1:] for o in out if o[0]=='ASAS-SN g'])
    for i,nm in((1,'main'),(3,'second'),(5,'wave')):
        w=1/x[:,i+1]**2;A=np.c_[np.ones(len(x)),x[:,0]-2022]*w[:,None]**.5;c=np.linalg.lstsq(A,x[:,i]*w**.5,rcond=None)[0];C=np.linalg.inv(A.T@A)**1;r=((x[:,i]-c[0]-c[1]*(x[:,0]-2022))/x[:,i+1]);print('ASAS-SN g trend %s: %.4f in 2022, %+.5f +- %.5f mag per year (%.1f%% per year), chi2 %.1f for %d years; flat chi2 %.1f'%(nm,c[0],c[1],C[1,1]**.5,100*c[1]/c[0],(r**2).sum(),len(x),(((x[:,i]-(x[:,i]*w).sum()/w.sum())/x[:,i+1])**2).sum()))
