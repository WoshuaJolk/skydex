"""Amendment 2. Main number X: the speed at which a fitted smooth curve reaches 10 percentage points of loss above the controls.
Model: loss of a control = c; loss of a fast star = c + (1-c) A F((ln v - m)/w), F the cumulative normal, 0<=A<=1, 0.05<=w<=1.5. Maximum likelihood, pairs only, each star once.
Interval: 95 % percentile bootstrap over 15 degree sky cells, pairs kept together. X above the top of the fitted range (1.2 arcsec/yr) is reported as 'above 1.2'; below 0.1 as 'below 0.1'."""
import numpy as np; from scipy.optimize import minimize; from scipy.special import ndtr,ndtri,expit
def fit(v,y,yc,w=None,p0=None):
    """v speed arcsec/yr; y loss of the star (0/1 or a chance); yc loss of its control; w weights"""
    w=np.ones(len(v)) if w is None else w; lv=np.log(v); W=w.sum(); sc=(w*yc).sum()
    def f(q):
        c=expit(q[0])*.6+1e-6; p=np.clip(c+(1-c)*expit(q[1])*ndtr((lv-q[2])/np.exp(q[3])),1e-6,1-1e-6); return -((w*(y*np.log(p)+(1-y)*np.log(1-p))).sum()+sc*np.log(c)+(W-sc)*np.log(1-c))/W
    best=min((minimize(f,x,method='L-BFGS-B',bounds=[(-12,5),(-6,8),(np.log(.03),np.log(4)),(np.log(.05),np.log(1.5))]) for x in ([p0] if p0 is not None else [[-3,0,np.log(m),np.log(.5)] for m in(.2,.5,.9)])),key=lambda r:r.fun); return best.x
def speed(q,ex=.1):
    k=(1-(expit(q[0])*.6+1e-6))*expit(q[1]); return float(np.exp(q[2]+np.exp(q[3])*ndtri(ex/k))) if k>ex else 99.
def cells(ra,dec): return np.floor(np.asarray(ra)/15).astype(int)*100+np.floor((np.sin(np.radians(dec))+1)*6).astype(int)
def main_number(v,y,yc,cell,B=2000,seed=0,ex=.1):
    q=fit(v,y,yc); u,inv=np.unique(cell,return_inverse=True); rng=np.random.default_rng(seed); X=[]
    for _ in range(B): X.append(speed(fit(v,y,yc,np.bincount(rng.integers(0,len(u),len(u)),minlength=len(u))[inv].astype(float),q),ex))
    return speed(q,ex),np.percentile(X,[2.5,97.5]),q
