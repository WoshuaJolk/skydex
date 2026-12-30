# is the Gaia neighbour visible in the VISTA images of June 2011? star minus scaled reference stars of the same exposure; planted real stars show what should be seen
import glob,numpy as np,warnings; warnings.filterwarnings('ignore')
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import shift,map_coordinates
T=np.array([[float(x) if x.strip() else 99 for x in l.split('\t')] for l in open('tm.tsv').read().split('\n')[3:] if l.strip()]); C=np.cos(np.radians(13.24))
t=2011.44-2017.5; RA=173.708663-.285348*t/3600/C; DE=-13.242358-.068777*t/3600; R=20
def cut(im,x,y,r=R):
    i,j=int(round(x)),int(round(y))
    if min(i-r-3,j-r-3)<0 or i+r+4>im.shape[1] or j+r+4>im.shape[0]: return None
    c=im[j-r-2:j+r+3,i-r-2:i+r+3].astype(float); return shift(c,(j-y,i-x),order=1,mode='nearest')[2:-2,2:-2]
MAPS=[]; yy,xx=np.mgrid[-R:R+1,-R:R+1]; rr=np.hypot(xx,yy)
def centre(c):  # half-turn symmetry of the ring 5..14 pixels
    best=(1e99,0,0)
    for st in(1,.4,.15):
        x0,y0=best[1:]
        for a in range(-4,5):
            for b in range(-4,5):
                dx,dy=x0+a*st,y0+b*st; s=map_coordinates(c,[(2*dy-yy)+R,(2*dx-xx)+R],order=1,mode='nearest'); d=np.hypot(xx-dx,yy-dy); m=(d>8)&(d<15); v=np.mean(abs(np.log(np.clip(c[m],1,None))-np.log(np.clip(s[m],1,None))))
                if v<best[0]: best=(v,dx,dy)
    return best
for f,b in((g,fits.getheader(g).get('FILTER') or fits.getheader(g).get('HIERARCH ESO INS FILT1 NAME')) for g in sorted(glob.glob('im/ADP*.fits'))):
    col={'Y':2,'J':2,'H':3,'Ks':4}[b]; h=fits.open(f,memmap=False); S=[]; tgt=None; faint=[]
    for k,x in enumerate(h):
        if x.data is None or np.ndim(x.data)!=2: continue
        w=WCS(x.header); im=x.data; q=w.all_world2pix(np.r_[[[RA,DE]],T[:,:2]],0,quiet=True); bg=np.median(im[::17,::17])
        for n,(px,py) in enumerate(q):
            if not(30<px<im.shape[1]-30 and 30<py<im.shape[0]-30): continue
            mg=None if n==0 else T[n-1,col]
            if n and np.hypot((T[n-1,0]-RA)*C,T[n-1,1]-DE)*3600<8: hostmag=mg; continue
            if n and not(mg<9 or 11.4<mg<12.2): continue
            c=cut(im-bg,px,py)
            if c is None: continue
            _,dx,dy=centre(c); c=cut(im-bg,round(px)+dx,round(py)+dy) if mg is None or mg<9 else cut(im-bg,px,py)
            if c is None: continue
            if n==0: tgt=(c,w,k)
            elif mg<9: S.append((mg,c))
            else: faint.append((mg,c))
    if tgt is None: print(b,'target missing'); continue
    c,w,k=tgt; ring=(rr>9)&(rr<15); cd=w.pixel_scale_matrix*3600; off=np.linalg.solve(cd,[1.69,1.64]); print('\n',b,f[-28:-5],'host mag',hostmag,'references',[round(s[0],2) for s in S],'offset px',off.round(2),'sep px %.1f'%np.hypot(*off))
    near=[s for s in S if abs(s[0]-hostmag)<1.6]
    if not near: continue
    ref=np.median([s[1]*np.median(c[ring]/np.clip(s[1][ring],1,None)) for s in near],0); res=c-ref
    # map: mean leftover light in an aperture of 2.2 pixels at every place 1.9 to 4.5 arcsec from the star, minus the median and over the scatter of its own ring
    pred=np.linalg.solve(cd,[1.69,1.64]); g=np.arange(-4.6,4.61,.2); M=np.full((len(g),len(g)),np.nan); A=lambda p:res[np.hypot(xx-p[0],yy-p[1])<2.2].mean()
    for i,n_ in enumerate(g):
        for j,e_ in enumerate(g):
            r=np.hypot(e_,n_)
            if 1.9<r<4.5:
                p=np.linalg.solve(cd,[e_,n_]); an=np.arctan2(p[1],p[0])+np.radians(np.arange(30,331,20)); q_=np.array([A(np.hypot(*p)*np.array([np.cos(z),np.sin(z)])) for z in an]); M[i,j]=(A(p)-np.median(q_))
    an=np.arctan2(pred[1],pred[0])+np.radians(np.arange(40,321,20)); q_=np.array([A(np.hypot(*pred)*np.array([np.cos(z),np.sin(z)])) for z in an]); ex=A(pred)-np.median(q_); sc=q_.std(ddof=1)
    mf=np.median([s_[1][rr<2.2].mean()*10**(.4*s_[0]) for s_ in faint]); i,j=np.unravel_index(np.nanargmax(M),M.shape)
    print('  leftover at the neighbour %.0f, scatter of 15 other angles %.0f, ratio %.1f, rank %d of 16 | magnitude %.2f | brightest place E %.1f N %.1f'%(ex,sc,ex/sc,1+(q_>A(pred)).sum(),-2.5*np.log10(max(ex,1)/mf),g[j],g[i])); MAPS.append((b,M/mf*1e5)); 

g=np.arange(-4.6,4.61,.2)
for nm,b_ in(('H',['H']),('Ks',['Ks']),('H and Ks',['H','Ks'])):
    L=[m for b,m in MAPS if b in b_]
    if L: m=np.mean(L,0); i,j=np.unravel_index(np.nanargmax(m),m.shape); n=m.copy(); E,N=np.meshgrid(g,g); far=np.isfinite(m)&(np.hypot(E-1.69,N-1.64)>1.4); d=np.nanargmin(np.hypot(E-1.69,N-1.64)); print(nm,len(L),'frames: brightest place E %.1f N %.1f (Gaia: 1.7, 1.6); value there %.2f, at Gaia place %.2f, brightest elsewhere %.2f, scatter elsewhere %.2f'%(g[j],g[i],m[i,j]*1e0,m.flat[d],m[far].max(),m[far].std()))
np.save('maps.npy',np.array([m for _,m in MAPS]))
