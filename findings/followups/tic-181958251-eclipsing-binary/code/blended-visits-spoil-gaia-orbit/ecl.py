"""Eclipse shape in TESS sector 51 -> radii, tilt, true masses, and brightness check"""
import glob,numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from scipy.optimize import least_squares
P,T0=4.0458068,2705.24363;RA,DE=218.157125,-0.793115
f=fits.open(glob.glob('tc/s51/*.fits')[0]);h=f[1].data;x,y=WCS(f[2].header).all_world2pix(RA,DE,0);t=np.array(h['TIME'],float);F=np.array(h['FLUX'],float);g=(h['QUALITY']==0)&np.isfinite(t)&np.isfinite(F).all((1,2));t,F=t[g],F[g];yy,xx=np.indices(F.shape[1:]);r=np.hypot(xx-x,yy-y);m=np.median(F,0)
gg=(np.arange(50)+.5)/50;TH=np.linspace(0,2*np.pi,61)[:-1]+.05;RR=np.sqrt(gg);X=(RR[:,None]*np.cos(TH)).ravel();Y=(RR[:,None]*np.sin(TH)).ravel();MU=np.sqrt(1-X**2-Y**2);I=1-.29*(1-MU)-.23*(1-MU)**2;I/=I.sum()
def lost(z,k):return ((X-z[:,None])**2+Y**2<k*k)@I
def lc(rad):
    k=(r>3.5)&(m<np.percentile(m[r>3.5],35));b=np.median(F[:,k],1);l=((F-b[:,None,None])*np.clip(rad+.5-r,0,1)).sum((1,2));H,V,W,N=[],[],[],[]
    for off,w in((0,1),(.5,2)):
        for n in range(-4,5):
            d=(t-T0-(n+off)*P)*24;a=abs(d)<5;o=a&(abs(d)>1.8)
            if o.sum()<12 or (abs(d)<1.2).sum()<9 or min((d[o]<0).sum(),(d[o]>0).sum())<4:continue
            c=np.polyfit(d[o],l[o],1);H.append(d[a]);V.append(l[a]/np.polyval(c,d[a]));W.append(np.full(a.sum(),w));N.append(np.full(a.sum(),n+off))
    return map(np.concatenate,(H,V,W,N))
def model(H,W,p,exp=1/6):   # rs=(R1+R2)/a, k=R2/R1, ci=cos i, S = surface brightness of star 2 over star 1; star 1 hidden at W=1
    rs,k,ci,S=p[:4];r1=rs/(1+k);r2=rs-r1;L=S*k*k;o=np.ones(len(H))*0
    zz=np.linspace(0,rs*1.02,120);A=lost(zz/r1,k)/(1+L);B=lost(zz/r2,1/k)*L/(1+L)
    for q in(np.arange(5)-2)/5*exp:
        ph=2*np.pi*(H+q-p[4]/60)/24/P;z=np.hypot(np.sin(ph),ci*np.cos(ph));o+=np.where(W==1,np.interp(z,zz,A,right=0),np.interp(z,zz,B,right=0))/5
    return 1-o
if __name__=='__main__':
    asini=.0197675/1*(80.7+87.3)*P    # Suns: P K/2pi
    for rad in(1.6,2.6):
        H,V,W,N=lc(rad);s=1.48*np.median(abs(V[abs(H)>1.8]-1));print('aperture %.1f: %d points, scatter %.5f, eclipses %d + %d'%(rad,len(H),s,len(set(N[W==1])),len(set(N[W==2]))))
        for k in(.75,.8,.85,.9,.95,1.,1.05):
            B=min((least_squares(lambda p:(V-p[4]-model(H,W,[p[0],k,p[1],p[2],p[3]])+1)/s,[.2,c,.9,0,1.],bounds=([.1,0,.3,-20,.98],[.35,.3,1.5,20,1.02]),x_scale=[.01,.01,.05,1,.001],diff_step=1e-3) for c in(.06,.12)),key=lambda q:q.cost);p=B.x;i=np.arccos(p[1]);a=asini/np.sin(i);L=p[2]*k*k/(1+p[2]*k*k);print('  R2/R1 %.2f chi2 %.0f sum of radii %.3f a = %.2f Suns, R %.2f %.2f, tilt %.2f deg, 1/sin3i %.3f, light share of star 2 %.3f'%(k,2*B.cost,p[0],p[0]*a,p[0]*a/(1+k),p[0]*a*k/(1+k),np.degrees(i),1/np.sin(i)**3,L))
    d=1000/5.2094;print('absolute G %.2f (no dust); Sun 4.67 -> total light %.2f Suns'%(10.382-5*np.log10(d/10),10**(.4*(4.67-10.382+5*np.log10(d/10)))))
