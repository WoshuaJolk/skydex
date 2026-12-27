"""Draws figure.webp from the three count tables in this folder.
uv run --with numpy,pandas,matplotlib,healpy,pillow python make_figure.py [output.webp]"""
import sys,io,numpy as np,pandas as pd,healpy as hp,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap,LogNorm
from PIL import Image
INK,SEC,BLUE,ORANGE,GRID='#191919','#666666','#257de0','#f47230','#e4e4e4'
plt.rcParams.update({'font.size':12,'text.color':INK,'axes.labelcolor':SEC,'xtick.color':SEC,'ytick.color':SEC,'axes.edgecolor':'#cccccc'})
STARS=[('Alpha Sextantis',151.98445,-0.37172,'right',9),('Rho Herculis A',260.92032,37.14595,'left',0),('Sigma Ceti',38.02146,-15.24521,'left',0),('Eta Capricorni',316.10108,-19.85521,'right',0),('17 Sextantis',152.53127,-8.40816,'right',-9)]
sky=pd.read_csv('counts_sky.csv').set_index('healpix4_nested').stars; mag=pd.read_csv('counts_brightness.csv'); dif=pd.read_csv('counts_difference.csv')
fig=plt.figure(figsize=(11.5,10.2),facecolor='white'); g=fig.add_gridspec(2,2,height_ratios=[1.35,1],hspace=.24,wspace=.22)
# sky, Galactic coordinates, stars per square degree
a=fig.add_subplot(g[0,:],projection='mollweide'); x=np.linspace(-np.pi,np.pi,1100); y=np.linspace(-np.pi/2,np.pi/2,550); X,Y=np.meshgrid(x,y)
rot=hp.Rotator(coord=['G','C']); th,ph=rot(np.pi/2-Y.ravel(),-X.ravel()); m=sky.reindex(range(3072),fill_value=0).values[hp.ang2pix(16,th,ph,nest=True)].reshape(X.shape)/hp.nside2pixarea(16,degrees=True)
cm=LinearSegmentedColormap.from_list('b',['#e3effc','#257de0','#0b2f5c']); cm.set_bad('#ffffff'); im=a.pcolormesh(X,Y,np.where(m>0,m,np.nan),cmap=cm,norm=LogNorm(.07,200),rasterized=True,shading='auto')
r2=hp.Rotator(coord=['C','G'])
for n,ra,de,side,up in STARS:
    t,p=r2(np.radians(90-de),np.radians(ra)); lx=-((p+np.pi)%(2*np.pi)-np.pi); by=np.pi/2-t; a.plot(lx,by,'o',ms=9,color=ORANGE,mec='white',mew=1.5,zorder=5)
    a.annotate(n,(lx,by),xytext=(9 if side=='left' else -9,up),textcoords='offset points',ha='left' if side=='left' else 'right',va='center',fontsize=11,zorder=6,bbox=dict(fc='white',ec='none',alpha=.8,pad=1.5))
a.set_xticks([]); a.set_yticks([]); a.set_title('Where the 142,246 entries are (Milky Way along the middle)',loc='left',fontsize=13,pad=12)
cb=fig.colorbar(im,ax=a,shrink=.6,pad=.02); cb.set_label('entries per square degree'); cb.outline.set_visible(False); cb.ax.minorticks_off(); cb.set_ticks([.1,1,10,100]); cb.set_ticklabels(['0.1','1','10','100'])
a=fig.add_subplot(g[1,0]); a.bar((mag.G_from+mag.G_to)/2,mag.stars.clip(lower=.5),width=.44,color=BLUE,bottom=0); a.set_yscale('log'); a.set_ylim(.7,2e5); a.set_xlim(3.8,17.2); a.set_xticks(range(4,18,2)); a.set_yticks([1,10,100,1000,10000,100000]); a.set_yticklabels(['1','10','100','1,000','10,000','100,000'])
a.set_xlabel('brightness of the star, Gaia G (naked eye to about 6)'); a.set_ylabel('entries per half magnitude'); a.set_title('How bright they are',loc='left',fontsize=13); a.annotate('jump at G 16',(16.05,30000),xytext=(12.2,45000),fontsize=11,color=SEC,va='center',arrowprops=dict(arrowstyle='-',color=SEC,lw=1))
b=fig.add_subplot(g[1,1]); b.bar((dif.difference_from+dif.difference_to)/2,dif.entries/1000,width=.21,color=BLUE); b.set_xlim(-1.2,6.2); b.set_xlabel('magnitudes by which the preferred record is fainter'); b.set_ylabel('entries, thousands'); b.set_title('Preferred record: usually about 3 mag fainter',loc='left',fontsize=13)
for q in(a,b): q.spines[['top','right']].set_visible(False); q.grid(axis='y',color=GRID,lw=.8); q.set_axisbelow(True); q.minorticks_off()
o=io.BytesIO(); fig.savefig(o,dpi=110,bbox_inches='tight',facecolor='white'); Image.open(o).convert('RGB').save(sys.argv[1] if len(sys.argv)>1 else 'figure.webp',quality=84,method=6)
