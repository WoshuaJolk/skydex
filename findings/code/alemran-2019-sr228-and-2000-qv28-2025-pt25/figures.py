"""Scientific plots of calibrated data, in tangent-plane offsets from the nominal prediction."""
from measure import *
import matplotlib
matplotlib.use('Agg')
from matplotlib import pyplot as plt
from scipy.ndimage import gaussian_filter
import matplotlib as mpl
from matplotlib.patches import Circle
def north(sc):
 # 512 samples over 32 arcsec. No post-interpolation smoothing for the published cutouts.
 with fits.open(cache/('d'+sc['file']+'.fits')) as h:
  a=h[1];w=WCS(a.header);im=a.data.astype(float)
  p=w.all_world2pix([[float(sc['ra']),float(sc['dec'])]],0)[0];M=matrix(w,p)
  p+=register(sc,w,p,im,a.header['FWHM']/2.355,M)[0]
  y,x=np.mgrid[0:512,0:512];dx,dy=np.einsum('ij,jkl->ikl',np.linalg.inv(M),np.array([255.5-x,255.5-y])/16)
  data=map_coordinates(im,[p[1]+dy,p[0]+dx],order=1,output=float)
  return (data-np.nanmedian(data))/mad(data)
def plots():
 imgs=np.load('images.npz'); comp=np.load('comparisons.npz')
 v={r['file']:r for r in rows('image-inputs.csv')}
 meshes=[('240318_063623','240319_063237'),('240319_063237','240318_063623'),('240416_023223','240416_235734'),('221020_052819','221026_055433'),('221023_062022','221026_055351'),('221023_062105','221026_055515')]
 for f,_ in meshes[:3]:
  z=north(v[f])
  plt.imsave(f+'.webp',np.arcsinh(np.clip(z+1.6,0,None)/2),cmap='gray',vmin=0,vmax=np.arcsinh(7),format='webp',pil_kwargs={'quality':90})
 def fmt(r):
  s=r['utc'];return ['','Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'][int(s[5:7])]+' '+str(int(s[8:10]))+'   '+s[11:16]+'   '+r['band']
 for i,year in enumerate(['2024','2022']):
  fig,axes=plt.subplots(2,3,figsize=(9.3,6.85),facecolor='#fbfaf6')
  fig.subplots_adjust(left=.036,right=.964,top=.948,bottom=.087,wspace=.055,hspace=.29)
  for col,(a,b) in enumerate(meshes[i*3:i*3+3]):
   for row,im in enumerate([imgs[a],comp[a+'_'+b]]):
    ax=axes[row,col]
    res=gaussian_filter(im,1.8)
    ax.imshow(res,interpolation='nearest',cmap='gray',vmin=-.85,vmax=6 if i==0 else 1.75,extent=(-8,8,-8,8))
    ax.axis('off')
    lab=fmt(v[b if row else a]); ax.set_title(lab,pad=6,color='#192831',fontsize=11,fontweight='medium')
    ax.add_patch(Circle((0,0),2.9 if i==0 else 1.6,color='#f5bd54',fill=False,lw=1))
    ax.plot([5.1,7.1],[-6.83,-6.83],lw=1.5,color='w')
    if not row:ax.text(.5,-.075,f"Score  {imgs['controls_'+a][0]:.2f}",transform=ax.transAxes,ha='center',fontsize=10,color='#243c48')
  fig.savefig('comparison-'+year+'.png',dpi=148,facecolor='#fbfaf6',bbox_inches='tight',pad_inches=.07)
  plt.close(fig)
if __name__=='__main__':plots()
