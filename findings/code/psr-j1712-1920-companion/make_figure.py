"""Draws figure.webp from pixels.json, decam.csv and ztf.csv (needs numpy, scipy, matplotlib, pillow). usage: python make_figure.py out.webp"""
import csv,io,json,os,sys,numpy as np
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from scipy.ndimage import map_coordinates; from PIL import Image
out=os.path.abspath(sys.argv[1] if len(sys.argv)>1 else 'figure.webp'); os.chdir(os.path.dirname(os.path.abspath(__file__)))
P,T0=1/6.309608043e-5/86400,60084.88545055; BL,GR,INK,SUB='#257de0','#9a9a9a','#191919','#666666'
plt.rcParams.update({'font.size':10.5,'font.family':'DejaVu Sans','axes.edgecolor':'#b5b5b5','axes.labelcolor':INK,'xtick.color':SUB,'ytick.color':SUB,'text.color':INK,'axes.linewidth':.8})
O=json.load(open('pixels.json')); fig=plt.figure(figsize=(10.6,8.3),dpi=120)
F=[('c4d_140630_024148','30 June 2014, 02:39 UT'),('c4d_140630_050025','30 June 2014, 04:58 UT'),('c4d_240714_013342','14 July 2024'),('c4d_240715_012932','15 July 2024')]
g=np.arange(-6,6.001,.08); E,N=np.meshgrid(g[::-1],g); fig.text(.045,.968,'Red-light images, 12 arcsec wide, north up, east left. Ring: Gaia position of the star',fontsize=11.5,weight='bold')
for i,(f,t) in enumerate(F):
    v=O['frames'][f]; J=np.linalg.inv(np.array(v['cd'])); x=v['x']+J[0,0]*E+J[0,1]*N; y=v['y']+J[1,0]*E+J[1,1]*N; im=map_coordinates(np.array(v['image'],float),[y,x],order=1,mode='nearest')*v['ujy']/.263**2
    ax=fig.add_axes([.045+i*.238,.615,.222,.2835]); ax.imshow(im,origin='lower',extent=[6,-6,-6,6],cmap='gray_r',vmin=-1.5,vmax=13); ax.add_patch(plt.Circle((0,0),.95,fill=False,ec=BL,lw=2)); ax.set_xticks([]); ax.set_yticks([]); ax.set_title(f"{t}\norbital phase {v['phase']:.2f}",fontsize=10.5,color=INK)
    if i==0: ax.annotate('neighbour,\nconstant',(1.95+.7,-.35),(5.7,-4.9),fontsize=9.5,color=INK,arrowprops=dict(arrowstyle='-',color=INK,lw=.8))
ax=fig.add_axes([.075,.085,.40,.41]); R=[r for r in csv.DictReader(open('decam.csv')) if r['filter']=='r' and float(r['exptime_s'])>100]
for r in R:
    ph=((float(r['bjd_tdb'])-T0)/P)%1; y=float(r['flux_uJy'])-float(r['blank_median']); e=max(float(r['err_formal']),float(r['err_blank'])); m='o' if r['frame'].startswith('c4d_14') else 's'; ax.errorbar([ph],[y],[e],fmt=m,ms=8.5,color=BL,mec='white',mew=1,elinewidth=1.6,zorder=3); ax.plot([ph],[float(r['neighbour_uJy'])/20],m,ms=6.5,color=GR,mec='white',mew=.8,zorder=2)
ax.axhline(0,color='#d5d5d5',lw=.8,zorder=0); ax.set_xlim(0,1); ax.set_ylim(-2,20.5); ax.set_xlabel('Orbital phase from the radio timing'); ax.set_ylabel('Red light, microjansky'); ax.set_title('The star follows the radio orbit',loc='left',fontsize=11.5,weight='bold')
ax.text(.33,18.0,'neighbour, divided by 20',color=SUB,fontsize=10); ax.text(.33,9.2,'the star\n(circles 2014, squares 2024)',fontsize=10)
ax=fig.add_axes([.565,.085,.415,.41]); Z=list(csv.DictReader(open('ztf.csv')))
def bins(star,nb=10):
    a=np.array([[float(r['bjd_tdb_minus_2400000.5']),float(r['mag']),float(r['err'])] for r in Z if r['star']==star and r['band']=='r']); f=10**(-.4*(a[:,1]-np.median(a[:,1]))); s=1.4826*np.median(abs(f-1)); k=abs(f-1)<5*s; e=np.hypot(.921*a[k,2],.005); f=f[k]/np.average(f[k],weights=1/e**2); ph=((a[k,0]-T0)/P)%1; q=(ph*nb).astype(int); w=1/e**2
    A=np.c_[np.ones(len(f)),np.cos(2*np.pi*ph),np.sin(2*np.pi*ph)]/e[:,None]; c=np.linalg.lstsq(A,f/e,rcond=None)[0]; return (np.arange(nb)+.5)/nb,np.array([np.average(f[q==i],weights=w[q==i]) for i in range(nb)]),np.array([np.sqrt(np.average((f[q==i]-np.average(f[q==i],weights=w[q==i]))**2,weights=w[q==i])/((q==i).sum()-1)) for i in range(nb)]),c
x,y,e,c=bins('blend'); X=np.linspace(0,1,200); ax.plot(X,100*(c[0]+c[1]*np.cos(2*np.pi*X)+c[2]*np.sin(2*np.pi*X)-1),color=BL,lw=2,alpha=.55); ax.errorbar(x,100*(y-1),100*e,fmt='o',ms=8.5,color=BL,mec='white',mew=1,elinewidth=1.6,label='neighbour + star (blended in ZTF)',zorder=3)
x,y,e,c=bins('comp1'); ax.errorbar(x+.015,100*(y-1),100*e,fmt='s',ms=6.5,color=GR,mec='white',mew=.8,elinewidth=1.3,label='a comparison star',zorder=2)
ax.axhline(0,color='#d5d5d5',lw=.8,zorder=0); ax.set_xlim(0,1); ax.set_ylim(-2.3,2.3); ax.set_xlabel('Orbital phase from the radio timing'); ax.set_ylabel('Change in red light, percent'); ax.set_title('ZTF, 2018 to 2025: the blend does too',loc='left',fontsize=11.5,weight='bold'); ax.legend(loc='lower left',frameon=False,fontsize=10)
for a in fig.axes[4:]:
    for s in ('top','right'): a.spines[s].set_visible(False)
b=io.BytesIO(); fig.savefig(b,format='png',facecolor='white'); Image.open(b).convert('RGB').save(out,'WEBP',quality=84,method=6); print(out.split('/')[-1],os.path.getsize(out)//1000,'kB')
