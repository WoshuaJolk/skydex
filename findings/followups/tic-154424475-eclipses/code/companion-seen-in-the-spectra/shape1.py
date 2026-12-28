"""TIC 154424475: sizes from the one kind of eclipse, for a range of size ratios; light ratio from the spectra"""
import numpy as np,pandas as pd,sys
from orb import cuts,times
from scipy.optimize import least_squares
P=45.094343;MUg=np.sqrt(1-((np.arange(400)+.5)/400));U=(1-.3*(1-MUg)-.25*(1-MUg)**2);RG=np.sqrt((np.arange(400)+.5)/400);U/=U.sum()
def lost(z,k):   # light lost by a limb-darkened disc of radius 1 behind a disc of radius k: exact arc of each of 400 equal-area rings
    z=np.maximum(np.asarray(z,float)[:,None],1e-9);c=(z*z+RG**2-k*k)/(2*z*RG);return (np.arccos(np.clip(c,-1,1))/np.pi)@U
def sky(dt,ci,e,w,main=True):
    f0=(np.pi/2 if main else -np.pi/2)-w;E=2*np.arctan(np.sqrt((1-e)/(1+e))*np.tan(f0/2));M=E-e*np.sin(E)+2*np.pi*np.asarray(dt)/P;E=np.array(M)
    for _ in range(60):E=E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    f=2*np.arctan2(np.sqrt(1+e)*np.sin(E/2),np.sqrt(1-e)*np.cos(E/2));r=(1-e*e)/(1+e*np.cos(f));return r*np.sqrt(1-np.sin(f+w)**2*(1-ci**2))
def data(rad):
    H,V,S=[],[],[];_,p=times(rad,.2);a=np.r_[1,p[5:9]]*p[9]
    for (s,n,d,v,e),t,dp in zip(cuts(rad,.2),p[:5],a):H.append(d-t);V.append(1-(1-v)*np.mean(a)/dp);S.append(np.full(len(d),e))
    H,V,S=map(np.concatenate,(H,V,S));b=np.round(abs(H)/.08);u=np.unique(b[abs(H)<3.5]);return np.array([abs(H)[b==i].mean() for i in u]),np.array([np.average(V[b==i],weights=S[b==i]**-2) for i in u]),np.array([(S[b==i]**-2).sum()**-.5 for i in u])
def run(D,k,l2,e,w,K,dil=0.):
    h,v,s=D;A=K*P*.0197675*np.sqrt(1-e*e);b=None
    def f(p):
        ra=p[0]/(1+k);z=sky(h/24,p[1],e,w);return (p[2]-lost(z/ra,k)*(1-l2)*(1-dil)-v)/np.hypot(s,5e-4)
    for s0,c0 in((.028,.02),(.03,.035),(.033,.045)):
        r=least_squares(f,[s0,c0,1.],x_scale=[.002,.005,.001],diff_step=1e-5,bounds=([.01,0,.98],[.15,.4,1.02]))
        if b is None or r.cost<b.cost:b=r
    p=b.x;q=np.arccos(p[1]);a=A/np.sin(q);z2=sky(0,p[1],e,w,False);return 2*b.cost,len(h)-3,a*p[0]/(1+k),a*p[0]*k/(1+k),np.degrees(q),z2/p[0],float(sky(0,p[1],e,w))/p[0]
if __name__=='__main__':
    KS=np.arange(.5,1.21,.05);O=[]
    for rad in(1.6,2.):
        D=data(rad);print('aperture',rad,'depth %.3f'%(1-D[1].min()))
        for e,w,l2 in((.641,114.7,.22),(.665,114.7,.22),(.615,114.7,.22),(.641,111.,.22),(.641,118.,.22),(.641,114.7,.17),(.641,114.7,.27)):
            R=[run(D,k,l2,e,np.radians(w),97.8) for k in KS];c=np.array([r[0] for r in R]);i=c.argmin();ok=[j for j in range(len(KS)) if c[j]<c[i]*(1+9/42)];print('  e %.3f w %.1f light %.2f: best ratio %.2f chi2 %.1f of %d R1 %.2f R2 %.2f tilt %.2f; second eclipse misses by %.2f x sum of radii; allowed ratios %.2f-%.2f R1 %.2f-%.2f R2 %.2f-%.2f'%(e,w,l2,KS[i],*R[i][:6],KS[ok[0]],KS[ok[-1]],min(R[j][2] for j in ok),max(R[j][2] for j in ok),min(R[j][3] for j in ok),max(R[j][3] for j in ok)));print('     chi2 by ratio',c.round(0).astype(int).tolist())
