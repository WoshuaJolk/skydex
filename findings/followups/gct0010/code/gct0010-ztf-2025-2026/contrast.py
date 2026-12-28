"""Visualization of filtered ZTF science images and the original annual control comparisons."""
from pathlib import Path
import numpy as np,pandas as pd,matplotlib as mpl,matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from PIL import Image
bg='#07131f';paper='#f3f6fa';sub='#b4c5d6';aqua='#5fe7ca';orange='#ffbf6b'
mpl.rcParams.update({'font.family':'DejaVu Sans','text.color':paper,'axes.labelcolor':sub,'axes.edgecolor':'#365169','xtick.color':sub,'ytick.color':sub,'axes.facecolor':bg,'figure.facecolor':bg,'savefig.facecolor':bg})
p=np.load('science-stacks.npz')
years=p['year'];stamps=p['tiles']
pal=LinearSegmentedColormap.from_list('sky',['#020814','#0c1a31','#1b4462','#3a8a9f','#a3e1dc','#fffdef'])
def field(ax,year):
 s=stamps[years==year]
 b=np.nanmean(np.clip(s,-3.5,3.5),axis=0)
 ax.imshow(b,origin='lower',cmap=pal,interpolation='bicubic',extent=(-13,13,-13,13),vmin=-.48,vmax=1.8)
 for dx,dy in [[1,0],[-1,0],[0,-1],[0,1]]:
  ax.plot(dx*np.array([2.6,4.4]),dy*np.array([2.6,4.4]),c=orange,lw=1.5)
 ax.text(.05,.917,str(year),transform=ax.transAxes,fontsize=13,weight='bold')
 ax.text(.94,.917,str(len(s))+' dates',transform=ax.transAxes,fontsize=11,ha='right')
 ax.axis('off')
f=plt.figure(figsize=(12,7.3),dpi=142)
f.text(.05,.909,'GCT0010 at the predicted position in two later seasons',fontsize=22,weight='bold')
f.text(.05,.845,'ZTF r band    /    Filtered science images aligned on a DECam orbit    /    26″ fields, north up and east left',fontsize=12,color=sub)
for j,y in enumerate([2025,2026]):
 ax=f.add_axes([.05+.294*j,.289,.271,.45]);field(ax,y)
a=f.add_axes([.688,.32,.253,.40]);a.spines[['top','right']].set_visible(False)
a.axvline(0,c='#49607c',lw=.7)
t=[3,2,1,0];values=[];ctrl=[]
for h in ['science-summary.csv','summary.csv']:
 g=pd.read_csv(h).set_index('group')
 for y in ['2025','2026']:
  values.append(g.loc[y,'score']);ctrl.append(g.loc[y,'max_abs'])
a.hlines(t,0,ctrl,color='#48647b',lw=8,label='Largest absolute control')
a.scatter(values,t,c=[aqua,aqua,aqua,orange],zorder=5,s=66)
a.set_ylim(-.45,3.55);a.set_xlim(0,15.5);a.set_yticks(t,['2025','2026','2025','2026']);a.set_xticks([0,4,8,12])
a.set_xlabel('Track score');a.text(0,1.045,'Science images',transform=a.transAxes,fontsize=12,weight='bold')
a.text(.38,.459,'Difference images',transform=a.transAxes,fontsize=11,weight='bold')
for x,y in zip(values,t):a.text(x+.53,y+.02,f'{x:.1f}',fontsize=10,va='center',bbox=dict(facecolor=bg,edgecolor='none',pad=0.8))
f.text(.05,.18,'Dots show the object track. Each bar reaches the largest absolute score among 436 shifted tracks.',fontsize=12)
f.text(.05,.117,'The 2026 difference images failed this comparison. Both science stacks passed using the same exposures.',color=sub,fontsize=11.2)
f.text(.05,.059,'Zwicky Transient Facility   •   Caltech/IPAC IRSA   •   Stacks measure light along a path, not individual positions.',color=aqua,fontsize=10)
f.savefig('science.png');plt.close(f)
frames=[]
for y in (2025,2026):
 fig=plt.figure(figsize=(5,5),dpi=110)
 ax=fig.add_axes([0,0,1,1]);field(ax,y)
 ax.plot([-11.7,-6.7],[-11.,-11.],color=paper,lw=1.6)
 ax.text(-9.2,-10.35,'5″',ha='center',fontsize=10)
 ax.text(.94,.06,'ZTF  /  r',ha='right',transform=ax.transAxes,fontsize=12)
 fig.canvas.draw();frames.append(Image.fromarray(np.asarray(fig.canvas.buffer_rgba())[:,:,:3].copy()));plt.close(fig)
frames[0].save('science.gif',save_all=True,append_images=frames[1:],duration=1400,loop=0)
im=Image.open('science.png');im.thumbnail((740,450));im.save('tiny.png')
