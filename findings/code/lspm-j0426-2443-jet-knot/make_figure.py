"""Draws figure.webp: distance of the knot from the protostar against year (positions.csv, published_places.csv), and two public images.
Needs the images in the folder given as first argument: frame-r.fits.bz2 (SDSS DR17 run 3512, camcol 2, field 34, r) and vr2019.fits.fz (DECam VR, 2019-12-23, NOIRLab Astro Data Archive).
uv run --with numpy,pandas,matplotlib,astropy,scipy,pillow python make_figure.py IMAGE_FOLDER output.webp"""
import sys,io,warnings,numpy as np,pandas as pd,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; warnings.filterwarnings('ignore')
from astropy.io import fits; from astropy.wcs import WCS; from scipy.ndimage import gaussian_filter,map_coordinates; from PIL import Image
INK,SEC,B,O='#191919','#666666','#257de0','#f47230'; plt.rcParams.update({'font.size':12,'text.color':INK,'axes.labelcolor':SEC,'xtick.color':SEC,'ytick.color':SEC,'axes.edgecolor':'#cccccc'})
J=sys.argv[1]+'/'; S=(66.734583,24.726472); c=np.cos(np.radians(S[1]))
t=pd.read_csv('positions.csv'); t=t[t.used=='yes']; p=pd.read_csv('published_places.csv'); A=np.c_[np.ones(len(t)),t.year-1950.94]
bx,by=(np.linalg.lstsq(A,t[f'centre_{k}_arcsec'].values,rcond=None)[0] for k in('east','north')); u=np.array([bx[1],by[1]])/np.hypot(bx[1],by[1])
at=lambda y:(bx[0]+bx[1]*(y-1950.94),by[0]+by[1]*(y-1950.94)); along=lambda q:q[0]*u[0]+q[1]*u[1]
fig=plt.figure(figsize=(11.5,9.6),facecolor='white'); g=fig.add_gridspec(2,2,height_ratios=[1,1.45],hspace=.3,wspace=.2)
a=fig.add_subplot(g[0,:]); y=np.array([1912,2026.]); a.axhline(0,color='#cccccc',lw=1,zorder=0); a.plot(y,along(at(y)),color=B,lw=2,alpha=.45,zorder=1)
a.scatter(t.year,along((t.centre_east_arcsec,t.centre_north_arcsec)),s=80,color=B,edgecolor='white',lw=1.5,zorder=3,label='our measurement, centre of light')
a.scatter(p.year,along(((p.ra_deg-S[0])*c*3600,(p.dec_deg-S[1])*3600)),s=95,marker='s',facecolor='none',edgecolor=O,lw=1.8,zorder=4,label='places published by others')
for yr,l in((1950.94,'Palomar 1950'),(1994.0,'Palomar 1989, 1994'),(2002.93,'SDSS 2002')): a.text(yr-4,along(at(yr))+3.2,l,fontsize=11,color=SEC,ha='right')
for yr,h,l,ha in((2011.5,35.5,'Pan-STARRS 2010','left'),(2014.8,47,'Calar Alto 2016','right'),(2022.8,42.5,'DECam 2019, 2020','left')): a.text(yr,h,l,fontsize=11,color=SEC,ha=ha)
a.text(1926,1,'protostar',fontsize=11,color=SEC); a.set_xlim(1912,2044); a.set_ylim(-4,54); a.set_xlabel('year'); a.set_ylabel('distance from the protostar\n(arcsec)'); a.spines[['top','right']].set_visible(False); a.legend(frameon=False,loc='upper left',fontsize=11,bbox_to_anchor=(.01,.99)); a.set_title('Seventy years on a straight line',fontsize=13,loc='left',color=INK)
def cut(f,e,sm,half=62,step=.25):
    h=fits.open(f)[e]; w=WCS(h.header); G=np.arange(-half,half+step/2,step); X,Y=np.meshgrid(G,G); x,y=w.all_world2pix(S[0]+X/c/3600,S[1]+Y/3600,0); return map_coordinates(gaussian_filter(h.data.astype(float),sm),[y,x],order=1,cval=np.nan)
box=dict(fc='white',ec='none',alpha=.8,pad=1.5)
for k,(z,ti,yr) in enumerate(((cut(J+'frame-r.fits.bz2',0,1.6),'SDSS, red light, December 2002',2002.93),(cut(J+'vr2019.fits.fz',1,2.2),'DECam, broad red, December 2019',2019.98))):
    a=fig.add_subplot(g[1,k]); lo,hi=np.nanpercentile(z,[8,99.75]); a.imshow(z,origin='lower',extent=(-62,62,-62,62),cmap='gray_r',vmin=lo,vmax=hi); a.set_xlim(60,-60); a.set_ylim(-60,60); a.plot(0,0,'+',color=O,ms=15,mew=2.5); a.text(-4,-9,'protostar',fontsize=11,bbox=box); q=at(yr); a.plot(*q,'o',mfc='none',mec=B,ms=34,mew=2); a.text(q[0]-10,q[1]+10,'knot',fontsize=11,bbox=box); q0=at(1950.94); a.plot(*q0,'x',color=B,ms=9,mew=2.5); a.text(q0[0]-3,q0[1]+3,'place in 1950',fontsize=11,bbox=box); a.set_title(ti,fontsize=13,loc='left',color=INK); a.set_xlabel('arcsec east of the protostar'); a.set_xticks([50,0,-50]); a.set_yticks([-50,0,50])
    if k==0: a.set_ylabel('arcsec north')
o=io.BytesIO(); fig.savefig(o,dpi=105,bbox_inches='tight',facecolor='white'); Image.open(o).convert('RGB').save(sys.argv[2],quality=80,method=6)
