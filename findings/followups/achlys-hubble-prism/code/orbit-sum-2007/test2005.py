"""First test: the two direct ACS/HRC images of 2005 must give back the moon near 0.22", PA 321."""
import numpy as np, os, psf
from astropy.io import fits
from scipy.ndimage import map_coordinates
H=os.path.dirname(os.path.abspath(__file__)); n=45; fr=[];mk=[];CD=[];pos=[]
for k,(f,x,y) in enumerate((("j9fs07s4q",515,517),("j9fs07saq",513,515))):
    with fits.open(H+"/dati/"+f+"_flt.fits") as h:
        d=h[1].data.astype(float); q=h[3].data; s=h[1].header; e=h[2].data
    i,j=x,y; u,v=np.unravel_index(np.where(q[i-8:i+9,j-8:j+9]==0,d[i-8:i+9,j-8:j+9],0).argmax(),(17,17)); i+=u-8; j+=v-8
    st=(slice(i-n//2,i+n//2+1),slice(j-n//2,j+n//2+1)); print(f,"peak",i,j,d[i,j],"unit",s["BUNIT"],"sky",np.median(d[st]))
    fr.append(d[st]); mk.append((q[st]&~np.int32(2048|4096|8192|32|64))==0); CD.append(3600*np.array([[s["CD1_1"],s["CD1_2"]],[s["CD2_1"],s["CD2_2"]]]))
fr=np.array(fr); mk=np.array(mk); CD=np.array(CD)
class HRC(psf.Cam):
    """skewed pixels: image on a square fine grid of (E,N), then sampled at the pixel places"""
    def __init__(s,CD):
        super().__init__(.0265,[500,540,580,620,660,700],[.8,1,1,1,.9,.5],n+16,obsc=.33,spid=.022,diff=1.,os=3)
        y,x=np.mgrid[:n,:n]-(n-1)/2; o=(np.arange(3)-1)/3; s.pts=[np.tensordot(CD,np.array([x+a,y+b]),1) for a in o for b in o]; s.CD=CD; s.nb=n
    def image(s,opd,dx,dy,jit=.006):
        e,nn=s.CD@[dx,dy]; I=0
        for l,w,M,k in zip(s.lam,s.wl,s.M,s.norm):
            t=lambda d:np.exp(1j*np.pi*psf.D/l*d/psf.AS*s.g); U=M@((s.P*np.exp(2j*np.pi*opd*1e-9/l))*t(nn)[:,None]*t(e)[None,:])@M.T; I=I+w*k*(U.real**2+U.imag**2)
        I=np.fft.ifft2(np.fft.fft2(I)*s.disc*np.exp(-2*np.pi**2*s.f2*jit**2)).real; h=s.scale/s.os; c=(len(I)-1)/2
        return sum(map_coordinates(I,[p[1]/h+c,p[0]/h+c],order=3,mode="nearest") for p in s.pts)/9*abs(np.linalg.det(s.CD))/h**2
cam=HRC(CD[0]); sky=5**2+10.
both=fr[0]/np.nansum(fr[0])-fr[1]/np.nansum(fr[1])
ft=psf.fit(cam,fr,sky,mk,its=12,sys=.02,verbose=True)
for _ in range(2):
    sg=np.sqrt(sky+np.clip(ft["model"],0,None)+(.05*ft["model"])**2); F=ft["q"][:,2]; mk&=np.abs(fr-ft["model"])<5*sg+.008*F[:,None,None]; ft=psf.fit(cam,fr,sky,mk,its=8)
print("chi2",ft["chi2"],"flux",ft["q"][:,2],"pos",ft["q"][:,:2]); F=ft["q"][:,2]; r=fr-ft["model"]
star=ft["model"]-ft["q"][:,3][:,None,None]; sig=np.sqrt(sky+np.clip(star,0,None)+(.03*star)**2); g=np.arange(-.5,.51,.02); A=np.zeros((2,len(g),len(g)));V=A.copy()
for f in range(2):
    opd=np.tensordot(ft["z"],cam.Z,1)+ft["q"][f,4]*cam.Z[1]; iv=np.linalg.inv(CD[f])
    for a,e in enumerate(g):
        for b,nn in enumerate(g):
            d=iv@[e,nn]; t=F[f]*cam.image(opd,*(ft["q"][f,:2]+d)); w=mk[f]/sig[f]**2; V[f,a,b]=(t*t*w).sum(); A[f,a,b]=(t*w*r[f]).sum()/V[f,a,b]
np.savez(H+"/test2005.npz",A=A,V=V,g=g,r=r,sig=sig,mk=mk)
E,N=np.meshgrid(g,g,indexing="ij"); rr=np.hypot(E,N); pa=np.degrees(np.arctan2(E,N))%360; B=(A*V).sum(0)/V.sum(0); Z=B*np.sqrt(V.sum(0))
for a in np.arange(.1,.5,.04):
    m=(rr>=a)&(rr<a+.04); Z[m]/=max(1,1.4826*np.median(np.abs(Z[m]-np.median(Z[m]))))
Z[(rr<.1)|(rr>.5)]=0; L=(Z>=np.roll(Z,1,0))&(Z>=np.roll(Z,-1,0))&(Z>=np.roll(Z,1,1))&(Z>=np.roll(Z,-1,1)); print("strongest peaks: S/N, sep, PA, brightness ratio image 1, image 2, mag difference")
for i,j in sorted(zip(*np.where(L)),key=lambda q:-Z[q])[:8]: print("%.1f  %.3f  %5.1f  %.4f %.4f  %.2f"%(Z[i,j],rr[i,j],pa[i,j],A[0,i,j],A[1,i,j],-2.5*np.log10(max(B[i,j],1e-6))))
p=(np.abs(rr-.22)<.025)&(np.abs(pa-321)<8); print("at published place: max S/N %.1f, ratio %.4f"%(Z[p].max(),B[p][Z[p].argmax()]))
# both images must show it: weaker amplitude of the two, corrected for the part of a moon that the fit of the primary swallows
def tpl(f,e,nn):
    opd=np.tensordot(ft["z"],cam.Z,1)+ft["q"][f,4]*cam.Z[1]; d=np.linalg.inv(CD[f])@[e,nn]; return F[f]*cam.image(opd,*(ft["q"][f,:2]+d))
def amp(x,e,nn): return np.array([(x[f]*(t:=tpl(f,e,nn))*(w:=mk[f]/sig[f]**2)).sum()/(t*t*w).sum() for f in range(2)])
def both(e,nn):
    t=np.array([tpl(f,e,nn) for f in range(2)]); k=amp(psf.absorb(ft,t),e,nn); return amp(r,e,nn)/k,k
print("\nring at 0.22 in steps of 15 deg from PA 321: corrected ratio in image 1, image 2 (throughput)"); best=[]
for k in range(24):
    b,t=max((both(.22*np.sin(q),.22*np.cos(q)) for q in np.radians(321+15*k+np.array([-4,0,4]))),key=lambda z:z[0].min()); best.append(b.min()); print("PA %5.1f  %.4f %.4f (%.2f)"%((321+15*k)%360,*b,t.mean()))
b=np.array(best); print("weaker value at the moon %.4f; rank among 24 angles: %d; scatter of the others %.4f"%(b[0],1+(b[1:]>=b[0]).sum(),1.4826*np.median(np.abs(b[1:]-np.median(b[1:])))))
fine=[(both(s*np.sin(np.radians(p)),s*np.cos(np.radians(p)))[0].mean(),s,p) for s in np.arange(.17,.281,.01) for p in range(309,335,3)]
m,s,p=max(fine); print("best place near the published one: %.3f arcsec, PA %.0f, ratio %.4f = %.2f mag"%(s,p,m,-2.5*np.log10(m)))
