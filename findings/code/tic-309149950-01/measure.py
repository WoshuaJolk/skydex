import numpy as np, pandas as pd
mad=lambda a:1.4826*np.median(abs(a-np.median(a)))
def prep(t,f,q,s,d,dep):
 k=np.isfinite(t+f)&(q==0);t,f=t[k],f[k]
 if len(t)<200:return None
 o=np.argsort(t);t,f=t[o],f[o];dt=np.median(np.diff(t));W=max(.6,4*d)
 y=(1-f/pd.Series(f).rolling(max(11,int(W/dt)//2*2+1),center=True,min_periods=5).median().values)*1e6
 brk=np.r_[True,np.diff(t)>.3];edge=np.zeros(len(t),bool)
 st=t[brk]
 for a in st:edge|=(t>=a)&(t<a+.25)      # ramp after each gap
 k=np.isfinite(y)&~edge;t,y=t[k],y[k];sig=mad(y);k=(y>-4*sig)&(y<max(6*sig,2.5*dep+3*sig));t,y=t[k],y[k];sig=mad(y)
 # red-noise factor on transit time scale
 b=np.floor(t/d).astype(int);n=np.bincount(b-b.min());m=np.bincount(b-b.min(),weights=y);g=n>=max(2,.6*d/dt);beta=max(1,mad(m[g]/n[g])/(sig/np.sqrt(np.median(n[g])))) if g.sum()>20 else 1
 return np.array([t,y,np.full(len(t),1/(sig*beta)**2),np.full(len(t),s),np.full(len(t),dt)])
def ph(t,P,T0):n=np.rint((t-T0)/P);return n,t-T0-n*P
def meas(A,P,T0,d,k=None):
 n,x=ph(A[0],P,T0);g=abs(x)<d/2-0*A[4]
 if k is not None:g&=k
 if not g.any():return None
 w=A[2][g];a=np.average(A[1][g],weights=w);e=w.sum()**-.5
 # out-of-transit local base
 o=(abs(x)>.75*d)&(abs(x)<2.5*d)
 if k is not None:o&=k
 b=np.average(A[1][o],weights=A[2][o]) if o.sum()>3 else 0
 return dict(ppm=round(a-b),err=round(e),snr=round((a-b)/e,1),ntr=len(set(n[g])))
def second(A,P,T0,d):
 nb=int(round(6*P/d));u=((A[0]-T0)/P)%1;j=np.rint(u*nb).astype(int)%nb;r=lambda h:sum(np.roll(np.bincount(j,weights=h,minlength=nb),i) for i in range(-2,4))
 W=r(A[2]);Y=r(A[1]*A[2]);p=((np.arange(nb)-.5)%nb)/nb;o=np.argsort(p);p,W,Y=p[o],W[o],Y[o];S=Y/np.sqrt(W);W0=np.median(W);g=(p>1.5*d/P)&(p<1-1.5*d/P)&(W>.3*W0);i=np.argmax(np.where(g,S,-9))
 _,x=ph(A[0],P,T0+P/2);hc=abs(x)<d/2;wc=A[2][hc];h_ppm=round(np.average(A[1][hc],weights=wc));h_err=round(wc.sum()**-.5)
 hb=meas(A,P,T0+P/2,d)
 return p,S,dict(max_phase=round(float(p[i]),3),max_ppm=round(float(Y[i]/W[i])),max_snr=round(float(S[i]),1),half_ppm=h_ppm,half_err=h_err,half_base_ppm=hb['ppm'],half_base_err=hb['err'],half_base_snr=hb['snr'],sigma_S=round(float(mad(S[g])),2))
