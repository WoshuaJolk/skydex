"""ZTF alone: does the tilt of the pair change? Only the eclipse clock comes from TESS."""
import numpy as np,pandas as pd,sys
from scipy.optimize import least_squares
T0,P,PH2=1713.4058,1.800740,.5001        # entry, mean clock
x,w=np.polynomial.legendre.leggauss(24);x=(x+1)/2;w=w/2;X=x*x*(3-2*x);WX=w*6*x*(1-x)
def lost(k,d,u1,u2):
    """share of light lost by a limb-darkened disc of radius 1 behind a disc of radius k at offset d (array)"""
    d=np.atleast_1d(d).astype(float);o=np.zeros(len(d));j=np.where(d<1+k)[0]
    if len(j)==0:return o
    D=np.maximum(d[j],1e-6);nrm=np.pi*(1-u1/3-u2/6)
    def seg(a,b):
        a=np.asarray(a);b=np.maximum(b,a);q=a[:,None]+(b-a)[:,None]*X;ww=(b-a)[:,None]*WX;c=(q*q+D[:,None]**2-k*k)/(2*q*D[:,None]+1e-12);an=np.arccos(np.clip(c,-1,1));mu=np.sqrt(np.clip(1-q*q,0,1));return (ww*2*an*q*(1-u1*(1-mu)-u2*(1-mu)**2)).sum(1)
    kn=np.minimum(np.maximum(k-D,0),1);lo=np.maximum(np.abs(D-k),0);lo=np.minimum(np.where(k>D,kn,lo),1);o[j]=(seg(np.zeros(len(D)),np.where(k>D,kn,0))+seg(lo,np.minimum(1,D+k)))/nrm;return o
def ztf(f='ztf.csv'):
    z=pd.read_csv(f);z=z[(z.catflags==0)&(z.magerr<.05)].copy();z['t']=z.hjd-2457000+69.2/86400;z['yr']=2014+(z.t+341.5)/365.25;z['s']=np.floor(z.yr-.15).astype(int);z=z[z.filtercode.isin(['zg','zr','zi'])];z['b']=z.filtercode.str[1];z['f']=10**(-.4*(z.mag-z.groupby('oid').mag.transform('median')));z['ef']=z.magerr*.921;return z.sort_values('t').reset_index(drop=True)
UD=dict(g=(.55,.25),r=(.45,.28),i=(.28,.32),T=(.25,.30))
def curve(t,ci,ra,rb,lb,b):
    """relative light; ra, rb over the orbit size, lb = light share of star B, ci = |cos i| at each time"""
    ph=(t-T0)/P;ph-=np.round(ph);a=2*np.pi*ph;out=np.ones(len(t));
    k=np.abs(ph)<.1;d=np.sqrt(np.sin(a[k])**2+(ci[k]*np.cos(a[k]))**2);out[k]-=(1-lb)*lost(rb/ra,d/ra,*UD[b])
    p2=(t-T0)/P-PH2;p2-=np.round(p2);a=2*np.pi*p2;k=np.abs(p2)<.1;d=np.sqrt(np.sin(a[k])**2+(ci[k]*np.cos(a[k]))**2);out[k]-=lb*lost(ra/rb,d/rb,*UD[b]);return out
def model(p,z,var='slope'):
    ra,rb=p[0],p[1];lb=dict(zip('gri',p[2:5]));tt=z.yr.values-2021.5
    if var=='slope':ci=np.abs(p[5]+p[6]*tt)
    elif var=='flat':ci=np.full(len(z),abs(p[5]))
    else:ci=np.abs(p[5:][z.si.values])
    M=np.ones(len(z))
    for b in 'gri':
        k=(z.b==b).values
        if k.any():M[k]=curve(z.t.values[k],ci[k],ra,rb,lb[b],b)
    return M
def base(z,R):
    """season- and field-wise level plus spot waves (two harmonics) fitted to flux/model"""
    out=np.ones(len(z))
    for _,j in z.groupby(['oid','s']).indices.items():
        a=2*np.pi*(z.t.values[j]/P);n=len(j);A=[np.ones(n)]+([np.cos(a),np.sin(a)] if n>25 else [])+([np.cos(2*a),np.sin(2*a)] if n>40 else []);A=np.array(A).T;W=1/z.sg.values[j];c=np.linalg.lstsq(A*W[:,None],R[j]*W,rcond=None)[0];out[j]=A@c
    return out
def prior(p):return [(p[0]+p[1]-.1475)/.01,(p[0]/p[1]-1.22)/.15,(p[2]-.40)/.08,(p[3]-.42)/.06,(p[4]-.42)/.06]
def res(p,z,var):
    M=model(p,z,var);return np.r_[(z.f.values/M-base(z,z.f.values/M))*M/z.sg.values,prior(p)]
def fit(z,var,p0):return least_squares(res,p0,args=(z,var),x_scale=np.r_[.005,.005,.03,.03,.03,np.full(len(p0)-5,.005)],loss='soft_l1',f_scale=2.5,max_nfev=40,diff_step=1e-4)
def cov(q):return np.sqrt(np.diag(np.linalg.pinv(q.jac.T@q.jac)))
P0=[.081,.066,.40,.42,.42,.060]
def prep(z):
    z=z.copy();z['si']=pd.factorize(z.s,sort=True)[0];z['sg']=z.ef
    M=model(P0+[-.0031],z);r=z.f/M;r=r-base(z,r.values)
    z['sg']=z.b.map({b:1.48*np.median(abs(r[z.b==b])) for b in 'gri'});return z,r
if __name__=='__main__':
    z,r=prep(ztf());print(len(z),z.groupby('b').sg.first().round(4).to_dict());ph=((z.t-T0)/P+.25)%1-.25;print('in eclipse (|dt|<1.2 h): main',(abs(ph)*P*24<1.2).sum(),'second',(abs(ph-.5)*P*24<1.2).sum())
    a=fit(z,'slope',P0+[-.0031]);b=fit(z,'flat',P0);s=fit(z,'free',P0+[.06]*(z.si.max()));n=np.sort(z.s.unique())
    print('slope',a.x.round(4),cov(a).round(4),2*a.cost);print('flat',b.x.round(4),2*b.cost,'delta chi2 %.1f'%(2*b.cost-2*a.cost));e=cov(s);print('season cos i');
    for i,y in enumerate(n):print(y,s.x[5+i].round(4),e[5+i].round(4),'n',(z.s==y).sum(),'mean t %.2f'%z.yr[z.s==y].mean())
