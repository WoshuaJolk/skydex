"""Scene fit on ZTF science cut-outs: all Gaia stars within 50 arcsec, radial halo of the G 9.6 star, sky plane, target, and empty places at the same separation -> out/ztf_phot.csv"""
import sys,glob,warnings,numpy as np,pandas as pd; warnings.filterwarnings('ignore')
from astropy.io import fits; from astropy.wcs import WCS; from scipy.optimize import least_squares
B=sys.argv[1]; pick=sys.argv[2] if len(sys.argv)>2 else ''; sys.argv=['x',B]; exec(open(B+'/measure/sx_fit3_expected.py').read().split("rel={}")[0])
S=G[(G.r<75)&(G.Gmag<21.2)].reset_index(drop=True); br=S[S.Source=='509914602045552768'].iloc[0]; iT=int(S.index[S.Source=='509914494660083584'][0]); iB=int(S.index[S.Source=='509914602045552768'][0])
r0=np.hypot(br.a,br.d); C=[]
for pa in range(0,360,12):
    a,d=br.a+r0*np.sin(np.radians(pa)),br.d+r0*np.cos(np.radians(pa)); s=np.hypot(S.a-a,S.d-d)
    if (s[S.Gmag<20.6]>3.5).all(): C.append((pa,a,d))
P=tsv(B+'/data/ps1.tsv'); P['a']=(P.RAJ2000-RA)*cd*3600; P['d']=(P.DEJ2000-DE)*3600
j=[np.hypot(P.a-a,P.d-d).values.argmin() for a,d in zip(S.a,S.d)]; sep=np.array([np.hypot(P.a[k]-a,P.d[k]-d) for k,a,d in zip(j,S.a,S.d)])
out=[]; ctl=[]
for f in sorted(glob.glob(B+'/data/ztf/*%s*.fits'%pick)):
    h=fits.open(f)[0]; H=h.header; im=h.data.astype(float); w=WCS(H); dt=(H['OBSMJD']-57388.5)/365.25; ny,nx=im.shape
    ra=S.RA_ICRS+S.pmRA*dt/3.6e6/cd; de=S.DE_ICRS+S.pmDE*dt/3.6e6; p=w.all_world2pix(np.c_[ra,de],0); pc=w.all_world2pix([[RA+a/3600/cd,DE+d/3600] for _,a,d in C],0)
    Y,X=np.mgrid[0:ny,0:nx]; x0,y0=p[iT]; xb,yb=p[iB]; rb=np.hypot(X-xb,Y-yb); fn=H['FILTER'] if 'FILTER' in H else ''
    sat=im>0.6*H['SATURATE']; from scipy.ndimage import binary_dilation; sat=binary_dilation(sat,iterations=3)
    m=(np.hypot(X-x0,Y-y0)<46)&(rb>9)&np.isfinite(im)&(im>-1e3)&~sat&~((abs(X-xb)<4)&(rb<60)&(im>0)&False)
    yy,xx=Y[m].astype(float),X[m].astype(float); z=im[m]; sk=np.median(z); gain=H['GAIN']; var=np.maximum(z,sk*.5)/gain+(H['READNOI']/gain)**2+(.02*np.maximum(z-sk,0))**2
    near=[k for k in range(len(S)) if k!=iB and np.hypot(p[k,0]-x0,p[k,1]-y0)<52]; r=rb[m]; e=np.r_[9,12,16,21,27,35,45,60,80]; hb=np.array([np.interp(np.log(r),np.log(e),np.eye(len(e))[k]) for k in range(len(e))]).T
    base=np.c_[np.ones(len(z)),(xx-x0)/50,(yy-y0)/50,hb[:,:-2]]
    def mof(q,xs,ys):
        fw,be,e1,e2=np.exp(q[0]),1.5+np.exp(q[1]),q[2],q[3]; al=fw/2/np.sqrt(2**(1/be)-1); dx,dy=xx-xs,yy-ys; rr=(dx*dx*(1+e1)+dy*dy*(1-e1)+2*e2*dx*dy)/al**2; return (be-1)/np.pi/al**2*np.sqrt(max(1-e1*e1-e2*e2,.1))*(1+rr)**-be
    def solve(q,extra=None,W=None):
        A=[mof(q,p[k,0]+q[4],p[k,1]+q[5]) for k in near]; 
        if extra is not None: A+=[mof(q,x+q[4],y+q[5]) for x,y in extra]
        A=np.c_[np.array(A).T,base]; sw=1/np.sqrt(var) if W is None else W; As=A*sw[:,None]; NN=As.T@As; NN+=np.diag(np.diag(NN)*1e-9+1e-12); c=np.linalg.solve(NN,As.T@(z*sw)); return A,c,sw
    def res(q): A,c,sw=solve(q); v=(z-A@c)*sw; return np.arctan(v/6)*6
    q0=[np.log(H['SEEING']/1.012),np.log(1.8),0,0,0,0]; s=least_squares(res,q0,x_scale=[.05,.2,.05,.05,.1,.1],diff_step=1e-3,max_nfev=12); q=s.x
    A,c,sw=solve(q); v=(z-A@c)*sw; sg=1.4826*np.median(abs(v)); W=np.where(abs(v)<6*sg,sw,sw*.01); A,c,_=solve(q,W=W); N=np.linalg.pinv((A*W[:,None]).T@(A*W[:,None])); er=np.sqrt(np.diag(N))*sg
    for n,k in enumerate(near): out.append(dict(f=f.split('/')[-1],mjd=H['OBSMJD'],fil=f.split('_z')[1][0],k=k,G=S.Gmag[k],col=S.col[k] if 'col' in S else np.nan,rt=S.r[k],rb=np.hypot(S.a[k]-br.a,S.d[k]-br.d),flux=c[n],err=er[n],zp=H['MAGZP'],cc=H['CLRCOEFF'],sep=sep[k],**{x:P[x+'mag'][j[k]] for x in 'griz'},fw=np.exp(q[0]),sg=sg))
    A2,c2,_=solve(q,extra=pc,W=W); N2=np.linalg.pinv((A2*W[:,None]).T@(A2*W[:,None])); e2=np.sqrt(np.diag(N2))*sg
    for n,(pa,a,d) in enumerate(C): ctl.append(dict(f=f.split('/')[-1],mjd=H['OBSMJD'],fil=f.split('_z')[1][0],pa=pa,flux=c2[len(near)+n],err=e2[len(near)+n],zp=H['MAGZP'],tflux=c2[near.index(iT)]))
    k=near.index(iT); print(f.split('/')[-1][4:30],'fwhm %.2f shift %.2f %.2f chi %.2f target zp-mag %.3f +- %.3f'%(np.exp(q[0]),q[4],q[5],sg,H['MAGZP']-2.5*np.log10(max(c[k],1)),1.0857*er[k]/max(c[k],1)),flush=True)
pd.DataFrame(out).to_csv(B+f'/out/ztf_phot{pick}.csv',index=False); pd.DataFrame(ctl).to_csv(B+f'/out/ztf_ctl{pick}.csv',index=False)
