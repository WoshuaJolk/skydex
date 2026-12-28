"""Where the ultraviolet source lies against star A in the Hubble frames of 1999-02-04, and whether it has the blue glow of a white dwarf.
Needs files that are not in this folder: the seven G140L exposures o4gg01020 to o4gg010c0 (*_x2d.fits, programme 7741, from MAST) and BOSZ model spectra (Meszaros+ 2024, MAST), with their wavelength list wave.txt.
Usage: python measure_hubble.py <folder with *_x2d.fits> <folder with bosz*.txt.gz and wave.txt>
The slit is 2 arcsec wide, so a source off centre along the dispersion shows its lines at shifted wavelengths: across the slit the offset is read from the lines, along it from the rows."""
import sys,glob,gzip,numpy as np; from astropy.io import fits; from scipy.optimize import least_squares
ROW=24.6; DISP=.584; F=sorted(glob.glob(sys.argv[1]+'/*x2d.fits')); im=[]
for f in F:
    h=fits.open(f)
    for k in range(1,len(h),3): s=h[k].header; im.append(h[k].data.astype(float)); wl=s['CRVAL1']+(np.arange(im[-1].shape[1])+1-s['CRPIX1'])*s['CD1_1']
print(len(im),'exposures')
# 1. the emission lines of B: rows from A's trace (A removed with the mirror rows), and wavelength against the laboratory for a source moving at 32 km/s
L={'C III 1176':([1175.7],[1]),'N V 1240':([1238.82,1242.80],[2,1]),'C II 1335':([1334.53,1335.70],[1,1.6])}; al,ac=[],[]; spec=[]
res={n:[] for n in L}
for I in im:
    I=I/np.nanmax(I)*100; c0=int(np.nanargmax(np.nansum(I[:,(wl>1600)&(wl<1700)],1))); rr=np.arange(c0-8,c0+9); X,Y=[],[]; spec.append(np.nansum(I[c0-4:c0+5],0))
    for a in np.arange(1560,1720,20): p=np.nansum(I[rr][:,(wl>a)&(wl<a+20)],1); g=least_squares(lambda q:q[0]*np.exp(-.5*((rr-q[1])/q[2])**2)+q[3]-p,[p.max(),c0,1.5,0],loss='soft_l1',f_scale=p.max()*.05,x_scale=[p.max(),1,1,p.max()]).x; X.append(a+10); Y.append(g[1])
    tr=np.polyfit(np.array(X)-1450,Y,1)
    for n,(w0,rat) in L.items():
        m=abs(wl-np.mean(w0))<14; y0=np.polyval(tr,np.mean(w0)-1450); r=np.arange(int(y0)-16,int(y0)+13); Z=I[r][:,m]; w=wl[m]; R=r-y0; D=(Z-np.array([np.interp(-R,R,Z[:,j],left=0,right=0) for j in range(m.sum())]).T)[(R<-1.5)&(R>-12)]; RR=R[(R<-1.5)&(R>-12)]
        g=lambda q:sum(b*np.exp(-.5*((w-v*(1+32/299792.458)-q[1])/q[3])**2) for v,b in zip(w0,rat))[None]*q[0]*np.exp(-.5*((RR[:,None]-q[2])/q[4])**2)+q[5]
        b=least_squares(lambda q:(g(q)-D).ravel()/D.std(),[D.max(),-1.5,-4.4,.8,1.3,0],bounds=([0,-6,-9,.3,.6,-np.inf],[np.inf,4,-1.5,3,3,np.inf]),x_scale=[D.max(),1,1,.5,.5,D.std()]).x; res[n].append((-b[2]*ROW,b[1]))
for n,v in res.items(): v=np.array(v); print('%-11s %.0f mas below A along the slit (scatter %.0f); lines shifted by %.2f A (scatter %.2f)'%(n,np.median(v[:,0]),v[:,0].std(ddof=1),np.median(v[:,1]),v[:,1].std(ddof=1))); al.append(np.median(v[:,0])); ac.append(np.median(v[:,1]))
# 2. the zero point: the same shift for star A itself, from six blends in its own spectrum against model spectra smeared by 246 km/s of spin
lam=np.loadtxt(sys.argv[2]+'/wave.txt'); m=(lam>1380)&(lam<1760); lam=lam[m]; lg=np.arange(np.log(1385),np.log(1755),6/299792.458); A=np.mean(spec,0)
def model(f):
    y=np.interp(lg,np.log(lam),np.array([float(l.split()[0]) for l in gzip.open(f,'rt')])[m]); v=np.arange(-42,43)*6/246.; k=np.where(abs(v)<1,.48*np.sqrt(np.clip(1-v*v,0,None))*2/np.pi/.8+.2*(1-v*v),0); y=np.convolve(y,k/k.sum(),'same')
    w=np.exp(lg)*(1+44/299792.458); g=np.arange(w[0],w[-1],.1); u=np.arange(-60,61)*.1; k=np.exp(-.5*(u/.8)**2)+.04*np.exp(-.5*(u/2.5)**2); return np.interp(wl,g,np.convolve(np.interp(g,w,y),k/k.sum(),'same'))
def centre(y,w0,hw): g=abs(wl-w0)<hw; x=wl[g]; Y=y[g]/np.median(y[g]); return least_squares(lambda q:q[0]+q[4]*(x-w0)-q[1]*np.exp(-.5*((x-w0-q[2])/q[3])**2)-Y,[1.2,.6,-.5,1.5,0],x_scale=[1,1,1,1,.1]).x[2]
M=[model(f) for f in sorted(glob.glob(sys.argv[2]+'/bosz*.txt.gz'))]; sh=[centre(A,w0,hw)-np.mean([centre(y,w0,hw) for y in M]) for w0,hw in((1561,5),(1657.2,6),(1670.8,5),(1533.4,4),(1526.7,3.5),(1574,4))]
print('star A itself is shifted by',np.round(sh,2),'A: mean %.2f +- %.2f'%(np.mean(sh),np.std(sh,ddof=1)/6**.5))
def place(a,c): t=np.radians(213.43); u=np.radians(123.43); e,n=a*np.sin(t)+c*np.sin(u),a*np.cos(t)+c*np.cos(u); return '%.0f mas along, %.0f mas across the slit: %.0f mas at %.0f degrees'%(a,c,np.hypot(e,n),np.degrees(np.arctan2(e,n))%360)
print('B from A with the nominal wavelength zero :',place(np.mean(al),-np.mean(ac)/DISP*ROW)); print('B from A measured against its own spectrum:',place(np.mean(al),-(np.mean(ac)-np.mean(sh))/DISP*ROW))
# 3. blue glow at B's rows minus the mirror rows, between the lines, against a white dwarf (black body) at 46.4 parsecs
bb=lambda l,t,r:np.pi*1.191043e-5/(l*1e-8)**5/(np.exp(1.438777/(l*1e-8*t))-1)*1e-8*(r*6.957e10/(46.4*3.0857e18))**2*1e15
for a,b in((1255,1290),(1415,1535)):
    d=[]
    for I in im: c0=int(np.nanargmax(np.nansum(I[:,(wl>1600)&(wl<1700)],1))); p=np.nanmean(I[:,(wl>a)&(wl<b)],1); q=np.interp(724.1-np.arange(-14,14.1,.25),np.arange(len(p)),p); g=np.arange(-14,14.1,.25); d.append((q[(g>2.2)&(g<6.2)].mean()-q[(g<-2.2)&(g>-6.2)].mean())*4*ROW/1e3*2*1e15)
    print('%d-%d A: glow at B minus mirror place %.2f +- %.2f e-15 erg/s/cm2/A; white dwarf of 14,500 K and 0.8 Suns would give %.0f, of 10,000 K and 1.2 Suns %.1f'%(a,b,np.mean(d),np.std(d,ddof=1)/len(d)**.5,bb((a+b)/2,14500,.0102),bb((a+b)/2,10000,.0062)))
