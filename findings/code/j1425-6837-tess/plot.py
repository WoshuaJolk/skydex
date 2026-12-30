"""Render brightness profiles in a shared unit of detected flux."""
from check import *
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from PIL import Image
from io import BytesIO
period=joint()
fig,axes=plt.subplots(3,3,figsize=(12,7.9),sharex=True,sharey=True)
fig.subplots_adjust(left=.09,right=.985,top=.86,bottom=.115,hspace=.18,wspace=.055)
fig.text(.09,.939,'J1425−6837   /   The 18.54-hour signal across nine TESS visits',fontsize=19,weight='bold',color='#133049')
fig.text(.09,.898,'Same phase and flux scale in every panel. Dots show mean light in 20 bins. Lines show fitted sinusoids.',fontsize=12,color='#3c5768')
for ax,s in zip(axes.flat,SECTORS):
    t,y=curve(s)
    a,peak=measure(t,y,period)[:2]
    phase=((t-3000)*1440/period+0.35)%1
    edges=np.arange(21)/20
    avg=np.array([y[(phase>=l)&(phase<h)].mean() for l,h in zip(edges,edges[1:])])
    u=np.linspace(0,1,301)
    color='#a04c29' if s in (38,39) else '#006d79'
    ax.axhline(0,linewidth=.7,color='#919fa8')
    ax.plot(u,a*np.cos(2*np.pi*(u-peak-.35)),color=color,lw=2)
    ax.scatter(edges[:-1]+.025,avg-y.mean(),color=color,s=16,zorder=4)
    ax.text(.045,.86,'Sector '+str(s),transform=ax.transAxes,fontsize=12,color='#133049',weight='bold')
    ax.set(xlim=(0,1),ylim=(-3.6,3.8),xticks=[.1,.3,.5,.7,.9],yticks=[-2,0,2])
    ax.tick_params(length=2)
    for spine in ax.spines.values():spine.set_color('#cbd6db')
fig.text(.535,.042,'Phase at 1,112.534 minutes',ha='center',fontsize=13)
fig.text(.027,.48,'Change in aperture flux (electrons per second)',va='center',rotation=90,fontsize=13)
buf=BytesIO()
fig.savefig(buf,format='png',dpi=115)
Image.open(buf).convert('RGB').save(BASE.parents[1]/'assets'/BASE.name/'cycle.webp',quality=85)
