"""Display-only ZTF sky-aligned stacks and actual control scores."""
import numpy as np,pandas as pd,matplotlib as mpl,matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from scipy.ndimage import gaussian_filter
from PIL import Image
from pathlib import Path
bg='#06121f';paper='#eff5fb';sub='#aabdd1';aqua='#54e0ce';orange='#ffba68'
mpl.rcParams.update({'font.family':'DejaVu Sans','text.color':paper,'axes.labelcolor':sub,'axes.edgecolor':'#365169','xtick.color':sub,'ytick.color':sub,'axes.facecolor':bg,'figure.facecolor':bg,'savefig.facecolor':bg})
pal=LinearSegmentedColormap.from_list('blue',['#030711','#0b192d','#153b55','#39849a','#9ed2d4','#fdfbee'])
years=pd.read_csv('points.csv').date.str[:4].astype(int).to_numpy()
tiles=np.load('stamps.npz')['images']
d=pd.read_csv('summary.csv').set_index('group')
def field(ax,mask,quick=False):
 v=gaussian_filter(tiles[mask].mean(0),.78)
 v=v/(np.median(abs(v-np.median(v)))*1.4826)
 ax.imshow(v,cmap=pal,interpolation='bicubic',extent=(-13,13,-13,13),origin='lower',vmin=-2.8,vmax=6.6)
 for u,w in [[1,0],[-1,0],[0,-1],[0,1]]:
  ax.plot(np.array([2.6,4.3])*u,np.array([2.6,4.3])*w,color=orange,lw=1.5)
 ax.axis('off')
def chart():
 fig=plt.figure(figsize=(12,7.6),dpi=139)
 fig.text(.046,.913,'GCT0010 in an independent camera',fontsize=24,weight='bold')
 fig.text(.046,.857,'ZTF r band   /   Difference images aligned on the DECam orbit   /   26″ fields, north up and east left',fontsize=12.7,color=sub)
 for j,(mask,lab) in enumerate([(years<=2024,'2018–2024'),(years==2025,'2025'),(years==2026,'2026')]):
  if not mask.any():continue
  ax=fig.add_axes([.046+j*.305,.435,.287,.395]);field(ax,mask)
  ax.text(0,-.09,lab,transform=ax.transAxes,weight='bold',fontsize=13)
  ax.text(1,-.09,str(mask.sum())+' dates',transform=ax.transAxes,ha='right',fontsize=11.6,color=sub)
 ax=fig.add_axes([.084,.116,.855,.213]);ax.spines[['top','right']].set_visible(False)
 t=d.loc[[str(x) for x in range(2018,2027) if str(x) in d.index]]
 ax.axhline(0,lw=.8,c='#7691a9')
 ax.vlines(t.index,-t.max_abs,t.max_abs,lw=9,color='#41617a',label='Range to largest absolute control')
 ax.scatter(t.index,t.score,s=58,color=aqua,label='Predicted track',zorder=5)
 ax.axvline(6.5,color=orange,lw=1,ls='--')
 ax.set_ylabel('Track score',fontsize=10)
 ax.legend(ncol=2,fontsize=9,loc='lower center',bbox_to_anchor=(.48,-.51),frameon=False)
 fig.savefig('gct0010.png');plt.close(fig)
def animation():
 frames=[]
 for year in [2025,2026]:
  mask=years==year
  if not mask.any():continue
  fig=plt.figure(figsize=(5.4,5.4),dpi=110)
  ax=fig.add_axes([0,0,1,1]);field(ax,mask)
  ax.text(.048,.915,str(year)+'   /   ZTF  r',fontsize=15,weight='bold',transform=ax.transAxes)
  ax.text(.95,.06,str(mask.sum())+' dates',color=paper,ha='right',fontsize=11,transform=ax.transAxes)
  ax.plot([-11.5,-6.5],[-10.9,-10.9],c=paper,lw=1.2);ax.text(-9,-10.2,'5″',ha='center',fontsize=10)
  fig.canvas.draw();frames.append(Image.fromarray(np.asarray(fig.canvas.buffer_rgba())[:,:,:3].copy()));plt.close(fig)
 if len(frames)>1:frames[0].save('gct0010.gif',save_all=True,append_images=frames[1:],duration=1300,loop=0)
chart();animation()
