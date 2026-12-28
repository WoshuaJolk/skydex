"""Where does the light vanish? The lost light is fitted with a star image at any place; the star image is measured from the TESS image itself"""
from look import *
from scipy.optimize import least_squares
t,F,b,q,x,y,pc=load(44);h=(t-2509.308)*24;n=len(NB);yy,xx=np.mgrid[:15,:15];fl=10**(-.4*(NB.rp.fillna(NB.g-.5)-12.65)).values
def lost(tc,hw=1.,a=3.,b_=9.):
    k=(t-tc)*24;i=abs(k)<hw;o=(abs(k)>a)&(abs(k)<b_)
    if i.sum()<8 or (k[o]<0).sum()<15 or (k[o]>0).sum()<15:return None
    X=np.c_[np.ones(len(t)),k,pc-pc[o].mean(0)];c=np.linalg.lstsq(X[o],F[o].reshape(o.sum(),-1),rcond=None)[0];return (X[i]@c-F[i].reshape(i.sum(),-1)).mean(0).reshape(15,15),c[0].reshape(15,15)
from scipy.special import erf
def psf(px,py,s1,s2):g=lambda u,s:.5*(erf((u+.5)/s/2**.5)-erf((u-.5)/s/2**.5));return g(xx-px,s1)*g(yy-py,s2)
D,I=lost(2509.308);m=(abs(xx-7.86)<3.1)&(abs(yy-7.56)<3.1)
ne=np.std([lost(c)[0][m] for c in np.arange(2501,2524,.35) if abs(c-2509.308)>.6 and lost(c) is not None],0).mean();print('noise per pixel',ne)
def fit(D):
    r=least_squares(lambda p:((p[0]*psf(p[1],p[2],p[3],p[4])-D)[m])/ne,[60,7.8,7.6,.8,.8],bounds=([-1e3,4,4,.4,.4],[1e3,11,11,1.6,1.6]));C=np.linalg.pinv(r.jac.T@r.jac)*max(1,2*r.cost/(m.sum()-5));return r.x,np.sqrt(np.diag(C)),2*r.cost
p,e,c=fit(D);tx,ty=x[NB.sep.argmin()],y[NB.sep.argmin()];print('lost light: %.1f +- %.1f e/s at (%.3f +- %.3f, %.3f +- %.3f), width %.2f %.2f, chi2 %.0f/%d; from the target %.2f px = %.1f arcsec'%(p[0],e[0],p[1],e[1],p[2],e[2],p[3],p[4],c,m.sum()-5,np.hypot(p[1]-tx,p[2]-ty),21*np.hypot(p[1]-tx,p[2]-ty)))
T=10**(-.4*(12.65-10))*15000;print('light of the target expected from Gaia RP: %.0f e/s; true depth about %.3f'%(T,p[0]/T))
for nm,a in(('target',(-1,1)),('47 arcsec neighbour, G 14.5',(47,48)),('25 arcsec neighbour, G 16.3',(24,26)),('58 arcsec neighbour, G 15.2',(58,59)),('15 arcsec neighbour, G 17.2',(14,15.5))):
    j=NB.index[NB.sep.between(*a)][0];gx,gy=x[j],y[j];q_=least_squares(lambda p:((p[0]*psf(gx+p[3],gy+p[4],p[1],p[2])-D)[m])/ne,[60,.8,.8,0,0],bounds=([-1e3,.4,.4,-.15,-.15],[1e3,1.6,1.6,.15,.15]));print('dip at the %s (place free by 0.15 px): chi2 %.0f'%(nm,2*q_.cost))
