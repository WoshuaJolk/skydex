"""Plot actual normalized response maps. No shifts other than the predicted motion."""
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt,numpy as np,pandas as pd
from matplotlib.colors import LinearSegmentedColormap
from pathlib import Path
r=Path('.')
def stack(a,t):
 g=pd.DataFrame(a,index=t).clip(-4,4).groupby(level=0).mean()
 return g.mean().where(g.count()>=.9*len(g)).values
ptf=pd.read_csv(r/'ptf_scores.csv')
j=ptf.date.str.startswith('2009')
p=np.loadtxt('palomar_stack.csv',delimiter=',')[12:53,12:53]
s=stack(np.loadtxt('ptf_grid.csv',delimiter=',')[j],ptf.date[j])
d=pd.read_csv(r/'scores.csv').query('status=="usable"')
def ps1(k):return pd.read_csv(r/(k+'.csv')).set_index('file').loc[d.shortname].values
a=stack(pd.concat([pd.read_csv('map%d.csv'%k) for k in [0,1]]).set_index('file').loc[d.shortname].values,d.date).reshape(41,41)
b=stack(np.column_stack([d.on.values,ps1('spatial')]),d.date)
z=np.loadtxt('ztf_stack.csv',delimiter=',')[::-1,::-1][12:53,12:53]
x=pd.concat([pd.read_csv('ztf%d.csv'%k) for k in range(4)]).query('status=="used"').set_index('date').filter(regex=r'^t[0-9]+$')
c=stack(x.values,x.index)
bg='#08131f';fg='#f5f5ed';body='#b6cad3';accent='#65e6d8';gold='#ffbe66'
cm=LinearSegmentedColormap.from_list('night',['#030913','#102238','#24466a','#317c90','#61cfc2','#f7ffdc'])
fig=plt.figure(figsize=(14,7.3),facecolor=bg)
def text(x,y,s,size=12,col=fg,w='normal'):
 fig.text(x,y,s,fontsize=size,color=col,weight=w,va='center')
text(.04,.94,'TRANS-NEPTUNIAN OBJECT     /     MOTION-ALIGNED STACKS',12,accent,'bold')
text(.04,.873,'Three surveys test the path of 2025 NE552',25,fg,'bold')
for i,(a,v,title,dt) in enumerate([(p,s,'Palomar / PTF','2009    ·    22 nights'),(a,b,'Pan-STARRS1','2009–2014    ·    23 nights'),(z,c,'Palomar / ZTF','2018–2025    ·    %d nights'%len(x))]):
 l=.04+i*.311
 text(l,.785,title,16,fg,'bold')
 text(l,.74,dt,12,body)
 ax=fig.add_axes([l,.147,.297,.297*14/7.3])
 ax.set_axis_off();ax.imshow(a,cmap=cm,interpolation='bilinear',vmin=-.4*a[20,20],vmax=1.06*a[20,20],extent=[-5.125,5.125,-5.125,5.125])
 for t in [-1,1]:
  ax.plot([t*1.5,t*2.05],[0,0],lw=1.5,c=gold)
  ax.plot([0,0],[t*1.5,t*2.05],lw=1.5,c=gold)
 ax.plot([-4.54,-2.54],[-4.42,-4.42],lw=1.6,c=fg)
 ax.text(-3.54,-4.15,'2″',ha='center',va='bottom',fontsize=10,color=fg)
 assert abs(v[0]-a[20,20])<1e-5
 q=v[1:];q=q[np.isfinite(q)]
 text(l,.11,'%d of %d shifted paths as bright'%(sum(q>=v[0]),len(q)),12,accent,'bold')
text(.04,.045,'Orange marks the forecast. Each panel shows the mean filtered response, scaled separately. North up, east left.',12,body)
fig.savefig('NE552.png',dpi=145,facecolor=bg)

from PIL import Image
Image.open('NE552.png').convert('RGB').save('surveys.webp',quality=90,method=6)
