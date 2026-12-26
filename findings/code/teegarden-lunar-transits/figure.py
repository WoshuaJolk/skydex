"""Plot separately minimized Sun-limb offsets, with true body sizes."""
from pathlib import Path
from transits import RM,RE,OUT
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.patches import Circle
from matplotlib.colors import LinearSegmentedColormap

d=pd.read_csv(OUT/'pairs.csv.gz',dtype={'source_id':str})
d=d.loc[d.source_id=='35226776302030976'].set_index('season')
bg='#081728'
moon='#edeff3'
earth='#39ceb6'
ink='#fff9ee'
sub='#a9c6d9'
fig=plt.figure(figsize=(10.4,7.4),facecolor=bg)
def text(x,y,label,size=12,c=ink,weight='normal',ha='left'):
    return fig.text(x,y,label,color=c,ha=ha,va='center',fontsize=size,fontweight=weight)
text(.057,.935,'TEEGARDEN’S STAR    /    3.84 PC',12,earth,'bold')
text(.055,.855,'The Moon crossed the Sun first',29,ink,'bold')
text(.058,.793,'Modelled view from the star   ·   Light arrival in May of each year shown',14,sub)
# Equal physical scale for disks and vertical distances.
ax=fig.add_axes([.055,.27,.89,.435])
ax.set_xlim(0,230)
ax.set_ylim(-33,47)
ax.set_aspect('equal')
ax.axis('off')
ax.imshow(np.linspace(0,1,128)[:,None],origin='lower',extent=[0,230,-33,0],
          aspect='equal',cmap=LinearSegmentedColormap.from_list('sun',['#e98c43','#ffcd70','#ffecb4']))
ax.axhline(0,color='#fff1ca',linewidth=1.3)
for x in (46,92,138,184):
    ax.plot([x,x],[0,47],color='#324155',lw=.75)
    ax.plot([x,x],[-33,0],color='#b16b3e',lw=.8,alpha=.53)
for i,(season,label) in enumerate(zip([2006,2011,2013,2014,2019],
        ['Moon grazes','Moon inside','Moon inside','Earth grazes','Earth inside'])):
    x=i*46+23
    row=d.loc[season]
    for xx,yy,r,col in [(x-5,(row.earth_miss+RE)/1000,RE/1000,earth),
                         (x+8,(-row.moon_inside-RM)/1000,RM/1000,moon)]:
        ax.add_patch(Circle((xx,yy),r,facecolor=col,edgecolor=bg,lw=1.15))
    fx=.055+.89*(i+.5)/5
    text(fx,.73,str(season+13),16,ink,'bold','center')
    text(fx,.238,label,12,ink,'bold','center')
    text(fx,.198,'Nov '+str(season),10.5,sub,'normal','center')
ax.text(3,4,'Solar limb',fontsize=9.5,va='bottom',ha='left',color=ink)
fig.add_artist(plt.Line2D((.055,.945),(.154,.154),color='#395063',lw=.8))
text(.056,.111,'●  Earth',13,earth,'bold')
text(.192,.111,'●  Moon',13,moon,'bold')
text(.340,.111,'Each disk is shown at its own closest approach.',12.3,ink)
text(.057,.056,'Sizes and vertical offsets to scale. Dates below the panels refer to the Solar System.',11.4,sub)
fig.savefig(OUT/'teegarden.png',dpi=150)
