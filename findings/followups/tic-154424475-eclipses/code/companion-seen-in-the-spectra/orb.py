"""TIC 154424475: single eclipse times (common symmetric shape), then Gaia velocities with the clock tied to the eclipses"""
import numpy as np,pandas as pd,json
from look import load,P as P0,T0
from scipy.optimize import least_squares
def cuts(rad=2.,q=.17):
    o=[]
    for s,n in((56,0),(57,1),(76,12),(77,13),(84,17)):
        t,l=load(s,rad);d=(t-T0-n*P0)*24;k=abs(d)<q*24;d,v=d[k],l[k];b=abs(d)>2.5;p=np.polyfit(d[b],v[b],2);v=v/np.polyval(p,d);o.append((s,n,d,v,1.48*np.median(abs(v[b]-1))))
    return o
g=np.linspace(0,2.45,15)
def times(rad,q):
    E=cuts(rad,q);S=np.diff(np.eye(15),2,axis=0)*30
    def f(p,full=False):
        t=p[:5];a=np.r_[1,p[5:9]];r=[]
        for (s,n,d,v,e),x,y in zip(E,t,a):r.append((1-y*np.interp(abs(d-x),g,np.r_[p[9:23],0],right=0)-v)/e)
        return r if full else np.concatenate(r+[S@np.r_[p[9:23],0]])
    p0=np.r_[np.zeros(5),np.ones(4),np.interp(g[:-1],[0,.3,2.2],[.25,.24,0])];r=least_squares(f,p0,loss='soft_l1');C=np.linalg.inv(r.jac.T@r.jac);R=f(r.x,True);out=[]
    for i,(s,n,d,v,e) in enumerate(E):c=np.mean(R[i][abs(d)<2.5]**2);out.append((rad,q,s,n,T0+n*P0+r.x[i]/24,60*C[i,i]**.5*max(1,c)**.5,r.x[9]*np.r_[1,r.x[5:9]][i],c))
    return out,r.x
if __name__=='__main__':
    A=[]
    for rad in(1.6,2.,2.6):
        for q in(.15,.2):A+=times(rad,q)[0]
    D=pd.DataFrame(A,columns='aperture window sector n t err_min depth chi2'.split());D.to_csv('times.csv',index=False,float_format='%.7f')
    for k,d in D.groupby(['aperture','window']):
        e=np.hypot(d.err_min,.05)/1440;c,V=np.polyfit(d.n,d.t-T0,1,w=1/e,cov='unscaled');r=(d.t-T0-np.polyval(c,d.n))*1440;print(k,'P %.6f+-%.6f T0 %.5f chi2 %.1f of 3'%(c[0],V[0,0]**.5,T0+c[1],((r/e/1440)**2).sum()),'late',r.round(2).tolist(),'err',d.err_min.round(2).tolist(),'depth',d.depth.round(3).tolist(),'chi',d.chi2.round(2).tolist())
