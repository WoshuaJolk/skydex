"""Draws figure.webp from pixels.json and decam.csv (needs numpy, scipy, matplotlib, pillow). usage: python make_figure.py out.webp"""
import csv,io,json,os,sys,numpy as np
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from scipy.ndimage import map_coordinates; from PIL import Image
out=os.path.abspath(sys.argv[1] if len(sys.argv)>1 else 'figure.webp'); os.chdir(os.path.dirname(os.path.abspath(__file__)))
LB=1.550519768e-8; tdb=lambda m:m-(m-43144.0003725)*LB; EPH={'J1221-0633':(.3863495385*(1-LB),tdb(57906.1230476)),'J2047+1053':(.1242894711*(1-LB),tdb(55582.4535832))}
BL,OR,INK,SUB='#257de0','#f47230','#191919','#666666'
plt.rcParams.update({'font.size':10.5,'font.family':'DejaVu Sans','axes.edgecolor':'#b5b5b5','axes.labelcolor':INK,'xtick.color':SUB,'ytick.color':SUB,'text.color':INK,'axes.linewidth':.8})
V=json.load(open('pixels.json'))['frames']; T={'c4d_190402_032201':'2 April 2019','c4d_190403_032448':'3 April 2019','c4d_190730_030648':'30 July 2019','c4d_190729_043314':'29 July 2019'}
fig=plt.figure(figsize=(10.6,8.0),dpi=120); g=np.arange(-5,5.001,.08); E,N=np.meshgrid(g[::-1],g)
def draw(ax,v):
    J=np.linalg.inv(np.array(v['cd'])); im=map_coordinates(np.array(v['image'],float),[v['y']+J[1,0]*E+J[1,1]*N,v['x']+J[0,0]*E+J[0,1]*N],order=1,mode='nearest'); ax.imshow(im,origin='lower',extent=[5,-5,-5,5],cmap='gray_r',vmin=-2*v['sky_noise'],vmax=9*v['sky_noise']); ax.add_patch(plt.Circle((0,0),.95,fill=False,ec=BL,lw=2)); ax.set_xticks([]); ax.set_yticks([]); ax.set_title(f"{T[v['frame']]}\norbital phase {v['phase']:.2f}",fontsize=10.5)
R=[r for r in csv.DictReader(open('decam.csv')) if np.isfinite(float(r['flux_uJy'])) and float(r['chi'])<5]
for k,(p,f,fn) in enumerate((('J1221-0633','VR','wide green-red filter (VR)'),('J2047+1053','r','red filter (r)'))):
    y0=.56-.5*k; fig.text(.03,y0+.405,f'PSR {p}'.replace('-','\u2212')+f', {fn}',fontsize=11.5,weight='bold')
    for i,v in enumerate([v for v in V if v['psr']==p]): draw(fig.add_axes([.03+.225*i,y0+.025,.21,.278]),v)
    ax=fig.add_axes([.56,y0+.03,.42,.345]); P,T0=EPH[p]
    for r in R:
        if r['psr']!=p or r['filter']!=f: continue
        ph=((float(r['bjd_tdb'])-T0)/P)%1; F=float(r['flux_uJy'])-float(r['blank_median']); e=max(float(r['err_formal']),float(r['err_blank'])); old=int(r['frame'][4:6])<(19 if k==0 else 24); ax.errorbar([ph],[F],[e],fmt='o' if old else 's',ms=7 if e>.2 or k else 9,color=BL if old else OR,mec='white',mew=.9,elinewidth=1.3,zorder=3 if old else 4)
    for c,m,l in ((BL,'o','2014 and 2016' if k==0 else '2019'),(OR,'s','2019 (long exposures)' if k==0 else '2024 and 2025')): ax.plot([],[],m,color=c,mec='white',ms=8,label=l)
    ax.axhline(0,color='#d5d5d5',lw=.8,zorder=0); ax.set_xlim(0,1); ax.set_ylabel('Brightness, microjansky'); ax.legend(loc='upper left',frameon=False,fontsize=10); ax.set_ylim((-1.5,4.6) if k==0 else (-1.5,8.8)); ax.set_xlabel('Orbital phase from the radio timing')
    for s in ('top','right'): ax.spines[s].set_visible(False)
fig.text(.03,.012,'Images: 10 arcsec wide, north up, east left. Rings: radio positions of the pulsars.',fontsize=9.5,color=SUB)
b=io.BytesIO(); fig.savefig(b,format='png',facecolor='white'); Image.open(b).convert('RGB').save(out,'WEBP',quality=84,method=6); print(out.split('/')[-1],os.path.getsize(out)//1000,'kB')
